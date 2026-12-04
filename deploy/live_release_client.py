"""Fixed-endpoint operator adapter for live_release_gate; no actions at import.

Explicit execution capability: conditional lifecycle-only Cloud Run PATCH.
There is no SQL mutation beyond transaction-scoped SHARE locks/SET LOCAL ROLE,
and no password/user/session/IAM/job/traffic-fallback/build/seed capability.
"""
import base64
import copy
import hashlib
import json
import logging
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager
from pathlib import Path
from verify_credential_fence import validate_target, load_json, canonical_hash, require

ROOT=Path(__file__).resolve().parents[1]
TABLES=('events','login_rate_limits','registrations','schema_migrations','session','users')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):raise ValueError('Redirect rejected.')


class GoogleLiveReleaseClient:
    def __init__(self, *, approval_path=None, approval_hash=None, operator=None):
        self.connector=None
        self.target=None
        self.mutation_may_have_started=False
        self.freeze_cursor=None
        self.baseline_service=None
        self.baseline_serving=None
        self.activation_operation=None
        self.activation_operation_settled=False
        self.opener=urllib.request.build_opener(NoRedirect())
        self.approval_path=approval_path
        self.approval_hash=approval_hash
        self.operator=operator

    def execution_authorization(self):
        # A separate operator-selected, hash-pinned local authorization artifact.
        # Re-read at every boundary: replacement/revocation cannot replay a receipt.
        if not self.approval_path:raise ValueError('Trusted operator execution approval required.')
        document=load_json(self.approval_path)
        require(canonical_hash(document)==self.approval_hash, 'Execution authorization changed/revoked.')
        executable='gcloud.cmd' if os.name=='nt' else 'gcloud'
        active=self.command([executable,'config','get-value','account','--quiet','--verbosity=error'])
        require(active==self.operator, 'Actual operator account differs from approval.')
        return document,active

    def external_maintenance(self,target,policy):
        """Authoritative fixed-endpoint GET; never sets ingress or trusts active=true."""
        from release_proof_v2 import validate_maintenance_policy
        validate_maintenance_policy(policy,target);self.bind_target(target)
        service=self.request('https://run.googleapis.com/v2/'+target['service'])
        require(service.get('name')==target['service'] and service.get('uid')==policy['serviceUid']
                and service.get('ingress')==policy['requiredIngress'], 'Maintenance identity/ingress lost or unknown.')
        require(service.get('reconciling',False) is False and service.get('generation')==service.get('observedGeneration')
                and isinstance(service.get('generation'),str) and bool(service['generation']) and bool(service.get('etag'))
                and service.get('terminalCondition',{}).get('state')=='CONDITION_SUCCEEDED', 'Maintenance service not stable.')
        # This initial policy supports only the authoritative service URLs. A
        # custom/extra route requires a separately reviewed maintenance adapter.
        routes=service.get('urls',[service.get('uri')])
        require(isinstance(routes,list) and routes and all(isinstance(v,str) and v for v in routes)
                and service.get('uri') in routes and set(routes)==set(policy['coveredRoutes']), 'Maintenance route coverage unknown.')
        for field in ('traffic','trafficStatuses'):
            traffic=service.get(field)
            require(isinstance(traffic,list) and len(traffic)==1 and traffic[0].get('percent')==100
                    and not traffic[0].get('tag'), 'Maintenance route/tag coverage changed.')
        return {'observedAt':datetime.now(timezone.utc).isoformat(),'service':target['service'],
                'serviceUid':service['uid'],'requiredIngress':policy['requiredIngress'],
                'observedIngress':service['ingress'],'coveredRoutes':sorted(routes)}

    def bind_target(self,target):
        validate_target(target)
        if self.target is not None and self.target!=target:raise ValueError('Operator client cannot switch targets.')
        self.target=copy.deepcopy(target)

    def __enter__(self):return self
    def __exit__(self,*args):
        if self.connector:self.connector.close()

    def command(self,args,*,stdin=None,timeout=30):
        result=subprocess.run(args,cwd=ROOT,input=stdin,capture_output=True,text=True,
                              timeout=timeout,check=False,encoding='utf-8')
        if result.returncode:raise ValueError('Operator command unavailable.')
        return result.stdout.strip()

    def token(self):
        executable='gcloud.cmd' if os.name=='nt' else 'gcloud'
        token=self.command([executable,'auth','print-access-token','--quiet','--verbosity=error'])
        if not token:raise ValueError('Operator login required.')
        return token

    def verify_patch_token_operator(self,access_token,operator):
        """Inspect the exact PATCH bearer via Google's fixed UserInfo endpoint.

        Never infer bearer identity from gcloud's selected account or a different
        ID token. Missing email scope/verified identity fails closed. No token in
        URLs, argv, logs or the returned report; this is not a token refresh.
        """
        require(isinstance(operator,str) and bool(operator), 'Approved token operator identity required.')
        req=urllib.request.Request('https://openidconnect.googleapis.com/v1/userinfo',
            method='GET',headers={'Authorization':'Bearer '+access_token})
        try:
            with self.opener.open(req,timeout=10) as response:
                raw=response.read(16385)
            require(len(raw)<=16384, 'Token identity response oversized.')
            identity=json.loads(raw)
            require(isinstance(identity,dict) and identity.get('email')==operator
                    and identity.get('email_verified') is True and isinstance(identity.get('sub'),str)
                    and bool(identity['sub']), 'Patch token identity differs from approved operator or is unverified.')
        except Exception:
            raise ValueError('Patch token identity unavailable, unverified or mismatched.') from None

    def execution_source(self):
        sha=self.command(['git','rev-parse','HEAD'])
        # Include staged, unstaged and untracked non-ignored files. Private proof
        # belongs outside the checkout; ignored installed dependencies are allowed.
        dirty=self.command(['git','status','--porcelain','--untracked-files=all'])
        return {'sha':sha,'clean':not dirty}

    def request(self,url,*,body=None,method='GET',secret_resource=None,pre_send=None,token_operator=None):
        if self.target is None:raise ValueError('Fixed target required before authentication.')
        t=self.target;region=t['instance_connection_name'].split(':')[1]
        run='https://run.googleapis.com/v2/'
        operation_prefix=f"projects/{t['project']}/locations/{region}"
        allowed=method=='GET' and (url==run+t['service'] or
            re.fullmatch(re.escape(run+t['service'])+r'/revisions/[a-z][a-z0-9-]*',url) or
            re.fullmatch(re.escape(run+operation_prefix)+r'/operations/[A-Za-z0-9_-]+',url) or
            url==f"https://sqladmin.googleapis.com/v1/projects/{t['project']}/instances/{t['instance_connection_name'].split(':')[2]}")
        if method=='PATCH':
            allowed=(url==run+t['service']+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic' and
                isinstance(body,dict) and set(body)=={'name','etag','template','traffic'} and body['name']==t['service'] and
                isinstance(body['etag'],str) and bool(body['etag']) and set(body['template'])=={'containers','revision'} and
                body['template']['revision']=='' and body['traffic']==[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}])
        if secret_resource:
            allowed=(secret_resource in (t['runtime_secret_version'],t['migrator_secret_version']) and method=='GET' and
                     '/secrets/gather-database-url/' not in secret_resource and
                     url=='https://secretmanager.googleapis.com/v1/'+secret_resource+':access')
        if not allowed:raise ValueError('Endpoint not allowed.')
        require(token_operator is None or (method=='PATCH' and isinstance(token_operator,str) and bool(token_operator)),
                'Token identity binding is scoped to PATCH.')
        if method=='PATCH':require(callable(pre_send), 'Fresh pre-send authorization required.')
        access_token=self.token()
        if method=='PATCH':
            expected=token_operator if token_operator is not None else self.operator
            if expected is not None:
                if self.operator is not None:require(self.operator==expected, 'Configured operator differs from approval.')
                self.verify_patch_token_operator(access_token,expected)
        req=urllib.request.Request(url,data=None if body is None else json.dumps(body).encode('utf-8'),
            method=method,headers={'Authorization':'Bearer '+access_token,'Content-Type':'application/json'})
        if method=='PATCH':
            if not callable(pre_send):raise ValueError('Fresh pre-send authorization required.')
            pre_send()  # after token retrieval/metadata latency, immediately before sending
            self.mutation_may_have_started=True
        try:
            with self.opener.open(req,timeout=25) as response:return json.load(response)
        except urllib.error.HTTPError as error:raise ValueError('Google operation rejected: HTTP '+str(error.code)) from None

    def registration_persistence(self,target,expected_ids):
        """Read historical journey IDs in one snapshot; extra normal rows are allowed."""
        self.bind_target(target)
        require(isinstance(expected_ids,list) and expected_ids and all(isinstance(v,str) and v for v in expected_ids)
                and len(set(expected_ids))==len(expected_ids), 'Historical registration IDs required.')
        with self.connection(target,'runtime') as cur:
            cur.execute('BEGIN READ ONLY')
            cur.execute("SELECT count(*),COALESCE(array_agg(id::text) FILTER (WHERE id::text = ANY(%s)),ARRAY[]::text[]) FROM public.registrations",
                        (expected_ids,))
            count,present=cur.fetchone()
            cur.execute('ROLLBACK')
        return {'instance':target['instance_connection_name'],'database':target['database'],
                'expectedIds':sorted(expected_ids),'presentIds':sorted(present),'totalCount':count}

    def cloud_configuration(self,target):
        self.bind_target(target)
        private=json.dumps({'expected':target,'accessToken':self.token()})
        result=self.command(['node',str(ROOT/'deploy/read-cloud-for-release.mjs')],stdin=private,timeout=80)
        if len(result)>262144:raise ValueError('Oversized metadata result.')
        return json.loads(result)

    def image_digest(self,target):
        region=target['instance_connection_name'].split(':')[1]
        image=f"{region}-docker.pkg.dev/{target['project']}/gather/gather:{target['image_sha']}"
        executable='gcloud.cmd' if os.name=='nt' else 'gcloud'
        full=self.command([executable,'artifacts','docker','images','describe',image,
            '--project='+target['project'],'--format=value(image_summary.fully_qualified_digest)'])
        expected=f"{region}-docker.pkg.dev/{target['project']}/gather/gather@{target['image_digest']}"
        if full!=expected:raise ValueError('Approved tag/digest mapping mismatch.')
        return target['image_digest']

    def _password(self,target,kind):
        resource=target[kind+'_secret_version']
        # validate_target has already required the same project, distinct secrets
        # and full numeric versions. Nothing can fetch the legacy shared secret.
        if not re.fullmatch(re.escape('projects/'+target['project']+'/secrets/')+r'[A-Za-z0-9_-]+/versions/[1-9][0-9]*',resource):
            raise ValueError('Pinned secret required.')
        value=self.request('https://secretmanager.googleapis.com/v1/'+resource+':access',secret_resource=resource)
        private=base64.b64decode(value['payload']['data'],validate=True).decode('utf-8')
        url=urllib.parse.urlsplit(private)
        if (url.scheme!='postgresql' or url.username!=target['roles'][kind]['name'] or url.hostname!='localhost' or url.port is not None or url.fragment or
            url.path!='/'+target['database'] or not url.password or
            urllib.parse.parse_qs(url.query,keep_blank_values=True)!={'host':['/cloudsql/'+target['instance_connection_name']]}):
            raise ValueError('Private SQL profile binding mismatch.')
        return urllib.parse.unquote(url.password)

    @contextmanager
    def connection(self,target,kind):
        # Optional operator dependency, never part of the application runtime.
        from google.cloud.sql.connector import Connector
        from google.oauth2.credentials import Credentials
        if self.connector is None:
            logging.getLogger('google.cloud.sql.connector').setLevel(logging.CRITICAL)
            self.connector=Connector(credentials=Credentials(token=self.token()),refresh_strategy='LAZY',timeout=30)
        password=self._password(target,kind)
        conn=self.connector.connect(target['instance_connection_name'],'pg8000',
            user=target['roles'][kind]['name'],password=password,db=target['database'],timeout=20)
        del password
        conn.autocommit=True
        try:
            cur=conn.cursor();cur.execute("SET statement_timeout='10s'");cur.execute("SET lock_timeout='3s'")
            cur.execute('SELECT current_database(),session_user,current_user')
            if tuple(cur.fetchone())!=(target['database'],target['roles'][kind]['name'],target['roles'][kind]['name']):
                raise ValueError('SQL connection identity mismatch.')
            yield cur
        finally:
            try:conn.rollback()
            finally:conn.close()

    def sql_configuration(self,target):
        self.bind_target(target)
        instance=self.request(f"https://sqladmin.googleapis.com/v1/projects/{target['project']}/instances/{target['instance_connection_name'].split(':')[2]}")
        if instance.get('connectionName')!=target['instance_connection_name'] or instance.get('databaseVersion')!='POSTGRES_17':
            raise ValueError('SQL Admin instance binding mismatch.')
        old=target['roles']['old']['name'];runtime=target['roles']['runtime']['name'];migrator=target['roles']['migrator']['name']
        with self.connection(target,'runtime') as cur:
            cur.execute('BEGIN READ ONLY')
            cur.execute('SELECT rolname,oid,rolcanlogin,rolsuper,rolcreatedb,rolcreaterole,rolreplication,rolbypassrls FROM pg_roles WHERE rolname IN (%s,%s,%s)',(old,runtime,migrator))
            flags={r[0]:r for r in cur.fetchall()}
            if set(flags)!={old,runtime,migrator}:raise ValueError('Missing SQL roles.')
            cur.execute('SELECT p.rolname,c.rolname,m.admin_option,m.inherit_option,m.set_option FROM pg_auth_members m JOIN pg_roles p ON p.oid=m.roleid JOIN pg_roles c ON c.oid=m.member')
            edges=cur.fetchall()
            def reachable(name,stop=None):
                found={name}
                while True:
                    before=len(found)
                    for parent,child,*_ in edges:
                        if child!=stop and child in found:found.add(parent)
                    if len(found)==before:return found
            parent=[e for e in edges if e[0]==old and e[1]==migrator]
            profile=parent[0] if len(parent)==1 else None
            indirect_admin=any(e[0]==old and e[2] and e[1] in reachable(migrator) for e in edges)
            cur.execute("SELECT has_schema_privilege(%s,'public','CREATE')",(runtime,));runtime_create=cur.fetchone()[0]
            rights={'users':('SELECT',),'schema_migrations':('SELECT',),
                'events':('SELECT','INSERT','UPDATE'),'registrations':('SELECT','INSERT','UPDATE'),
                'session':('SELECT','INSERT','UPDATE','DELETE'),'login_rate_limits':('SELECT','INSERT','UPDATE','DELETE')}
            acl=["has_schema_privilege(current_user,'public','USAGE')"]
            for table,grants in rights.items():
                for privilege in ('SELECT','INSERT','UPDATE','DELETE'):
                    acl.append(('' if privilege in grants else 'NOT ')+f"has_table_privilege(current_user,'public.{table}','{privilege}')")
            acl.append("has_column_privilege(current_user,'public.users','id','UPDATE')")
            for column in ('email','name','role','password_hash'):
                acl.append(f"NOT has_column_privilege(current_user,'public.users','{column}','UPDATE')")
            cur.execute('SELECT '+ ' AND '.join(acl));runtime_acl=cur.fetchone()[0]
            cur.execute("SELECT c.relname,c.relowner FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='public' AND c.relkind='r' ORDER BY c.relname")
            owners=cur.fetchall()
            owners_ok=(set(r[0] for r in owners)==set(TABLES) and all(r[1]==target['roles']['old']['oid'] for r in owners))
            cur.execute('SELECT count(*) FROM pg_stat_activity WHERE usesysid=%s',(target['roles']['old']['oid'],));sessions=cur.fetchone()[0]
            require_flags=all(flags[n][2] and not any(flags[n][3:]) for n in (runtime,migrator))
            verified=(require_flags and flags[old][3] is False and flags[old][6] is False and runtime_acl is True and owners_ok
                and old not in reachable(runtime) and 'cloudsqlsuperuser' not in reachable(runtime)
                and 'cloudsqlsuperuser' not in reachable(migrator,old) and not runtime_create and profile is not None
                and profile[2] is False and profile[4] is True and not indirect_admin)
            old_flags={'login':flags[old][2],'createrole':flags[old][5],'createdb':flags[old][4]}
            roles={kind:{'name':v['name'],'oid':flags[v['name']][1]} for kind,v in target['roles'].items()}
            old_parents=sorted(e[0] for e in edges if e[1]==old)
            cur.execute('ROLLBACK')
        # Verify the pinned migrator secret authenticates and its owner profile is
        # usable, rather than inferring that from a role grant alone.
        with self.connection(target,'migrator') as cur:
            cur.execute('BEGIN READ ONLY');cur.execute('SET LOCAL ROLE "'+old+'"')
            cur.execute("SELECT current_user,has_schema_privilege(current_user,'public','USAGE'),has_schema_privilege(current_user,'public','CREATE')")
            owner=cur.fetchone();verified=verified and tuple(owner)==(old,True,True)
            cur.execute('SELECT name,checksum FROM public.schema_migrations ORDER BY name');ledger=cur.fetchall()
            expected_ledger=[(p.name,hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted((ROOT/'server/migrations').glob('*.sql'))]
            verified=verified and [tuple(r) for r in ledger]==expected_ledger
            cur.execute('ROLLBACK')
        return {'instance':target['instance_connection_name'],'database':target['database'],'roles':roles,
            'replacementProfilesVerified':bool(verified),'oldSessionCount':sessions,'oldRoleAttributes':old_flags,
            'oldMemberships':old_parents,'migrationProfile':{'ownerRole':old,'admin':profile[2] if profile else None,
                'inherit':profile[3] if profile else None,'set':profile[4] if profile else None}}

    @contextmanager
    def write_freeze(self,target):
        with self.connection(target,'migrator') as cur:
            cur.execute('BEGIN');cur.execute('SET LOCAL ROLE "'+target['roles']['old']['name']+'"')
            cur.execute("SET LOCAL idle_in_transaction_session_timeout='0'")
            # Fixed existing objects only, no caller-controlled SQL identifiers.
            cur.execute('LOCK TABLE '+','.join('public.'+t for t in TABLES)+' IN SHARE MODE')
            self.freeze_cursor=cur
            try:yield True
            finally:
                self.freeze_cursor=None
                cur.execute('ROLLBACK')

    def assert_write_barrier(self):
        """Inspect this same backend's granted locks, not a saved boolean."""
        try:
            if self.freeze_cursor is None:raise ValueError('No transaction.')
            self.freeze_cursor.execute("SELECT count(DISTINCT c.relname) FROM pg_locks l JOIN pg_class c ON c.oid=l.relation JOIN pg_namespace n ON n.oid=c.relnamespace WHERE l.pid=pg_backend_pid() AND l.mode='ShareLock' AND l.granted AND n.nspname='public' AND c.relname IN ('events','login_rate_limits','registrations','schema_migrations','session','users')")
            if self.freeze_cursor.fetchone()[0]!=len(TABLES):raise ValueError('Missing locks.')
        except Exception:
            print('CRITICAL: database write barrier lost. Outcome is unknown; preserve external maintenance and do not reopen writes.',file=sys.stderr)
            raise ValueError('Database barrier lost; outcome unknown, retain external maintenance.') from None

    def record_activation_operation(self,target,op):
        """Only the exact operation receipt can establish request settlement."""
        name=op.get('name','')
        if not re.fullmatch(re.escape(target['service'].split('/services/')[0])+r'/operations/[A-Za-z0-9_-]+',name):
            raise ValueError('Service operation receipt missing or invalid; outcome unknown.')
        if self.activation_operation is not None and name!=self.activation_operation:
            raise ValueError('Service operation receipt changed; outcome unknown.')
        self.activation_operation=name
        if op.get('done') is True:
            # Terminal Operation has exactly one result. Malformed, missing or
            # wrong-target results must not be treated as authoritative success.
            error=op.get('error');response=op.get('response')
            failed=isinstance(error,dict) and type(error.get('code')) is int and error['code']!=0 and response is None
            succeeded=isinstance(response,dict) and response.get('name')==target['service'] and error is None
            if not (failed or succeeded):raise ValueError('Service operation terminal result unverified.')
            self.activation_operation_settled=True

    def wait_until_disabled(self,target):
        """Keep our barrier on an uncertain mutation; no automatic cloud writes.

        Returns only after the submitted operation is terminal AND compatible
        false serving/template state is verified. Missing receipt stays unknown.
        External maintenance MUST survive process/SQL failure. A lost SQL barrier
        is a critical unknown outcome, not evidence of disabled lifecycle writes.
        """
        if self.freeze_cursor is None or self.baseline_service is None:
            raise ValueError('Recovery barrier context missing; retain external maintenance.')
        print('Activation outcome unverified. Holding the database write barrier; retain external maintenance and restore verified compatible lifecycle-disabled service. Read retries only; do not terminate this operator process.',file=sys.stderr)
        baseline=copy.deepcopy(self.baseline_service['template']);baseline.pop('revision',None)
        url='https://run.googleapis.com/v2/'+target['service']
        while True:
            self.assert_write_barrier()
            try:
                if not self.activation_operation_settled:
                    if self.activation_operation is not None:
                        op=self.request('https://run.googleapis.com/v2/'+self.activation_operation)
                        self.record_activation_operation(target,op)
                    # A lost PATCH response gives no operation to reconcile.
                    # Do not infer settlement from old false state or timeout.
                    if not self.activation_operation_settled:
                        time.sleep(2)
                        continue
                current=self.request(url)
                template=copy.deepcopy(current.get('template',{}));template.pop('revision',None)
                traffic=current.get('trafficStatuses',[])
                canonical=lambda v:v if isinstance(v,str) and '/' in v else target['service']+'/revisions/'+str(v)
                revision=canonical(current.get('latestReadyRevision'))
                if (template==baseline and current.get('uid')==self.baseline_service.get('uid') and current.get('reconciling') is not True and
                    isinstance(current.get('generation'),str) and bool(current['generation']) and
                    current.get('generation')==current.get('observedGeneration') and
                    current.get('terminalCondition',{}).get('state')=='CONDITION_SUCCEEDED' and
                    canonical(current.get('latestCreatedRevision'))==revision and len(traffic)==1 and
                    traffic[0].get('percent')==100 and not traffic[0].get('tag') and canonical(traffic[0].get('revision'))==revision):
                    serving=self.request('https://run.googleapis.com/v2/'+revision)
                    if (self.baseline_serving is not None and
                        self.revision_configuration(serving)==self.baseline_serving and serving.get('reconciling') is not True and
                        any(c.get('type')=='Ready' and c.get('state')=='CONDITION_SUCCEEDED' for c in serving.get('conditions',[]))):
                        self.assert_write_barrier()
                        return
            except KeyboardInterrupt:
                # A normal interrupt must not silently remove a still-needed barrier.
                continue
            except Exception:
                pass
            try:time.sleep(2)
            except KeyboardInterrupt:continue

    @staticmethod
    def revision_configuration(revision):
        # Compare the same REST resource representation. In particular, retain
        # every container field, including the server-generated container name.
        return copy.deepcopy({k:revision.get(k) for k in ('containers','volumes','serviceAccount')})

    def activate(self,target,observation,*,authorize_now,token_operator=None):
        if not callable(authorize_now):raise ValueError('Fresh execution authorization required.')
        if self.baseline_service is not None or self.activation_operation is not None or self.mutation_may_have_started:
            raise ValueError('One activation attempt per operator client; no automatic retry.')
        self.bind_target(target)
        url='https://run.googleapis.com/v2/'+target['service']
        service=self.request(url)
        if service.get('etag')!=observation['observed']['serviceEtag'] or service.get('uid')!=observation['observed']['serviceUid']:
            raise ValueError('Service changed before conditional update.')
        # The approved full-config hash already covers this immutable serving
        # Revision. Bind its exact resource name to the reviewed observation;
        # never use Service.template as a substitute for a Revision baseline.
        baseline_revision=service.get('latestReadyRevision')
        require(isinstance(baseline_revision,str) and
                re.fullmatch(re.escape(target['service'])+r'/revisions/[a-z][a-z0-9-]*',baseline_revision) and
                baseline_revision==observation['observed'].get('servingRevision'),
                'Reviewed serving revision baseline missing or changed.')
        serving=self.request('https://run.googleapis.com/v2/'+baseline_revision)
        require(serving.get('name')==baseline_revision and serving.get('reconciling') is not True and
                any(c.get('type')=='Ready' and c.get('state')=='CONDITION_SUCCEEDED' for c in serving.get('conditions',[])),
                'Serving revision baseline unavailable or not ready.')
        baseline_serving=self.revision_configuration(serving)
        require(isinstance(baseline_serving['containers'],list) and bool(baseline_serving['containers']),
                'Serving revision containers missing.')
        serving_flags=[e for e in baseline_serving['containers'][0].get('env',[]) if e.get('name')=='REGISTRATION_LIFECYCLE_WRITES_ENABLED']
        require(len(serving_flags)==1 and serving_flags[0].get('value')=='false' and 'valueSource' not in serving_flags[0],
                'Serving revision lifecycle baseline changed.')
        containers=copy.deepcopy(service['template']['containers'])
        flags=[e for e in containers[0]['env'] if e.get('name')=='REGISTRATION_LIFECYCLE_WRITES_ENABLED']
        if len(flags)!=1 or flags[0].get('value')!='false' or 'valueSource' in flags[0]:raise ValueError('Lifecycle baseline changed.')
        flags[0]['value']='true'
        body={'name':target['service'],'etag':service['etag'],'template':{'containers':containers,'revision':''},
              'traffic':[{'type':'TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST','percent':100}]}
        self.baseline_service=copy.deepcopy(service)
        self.baseline_serving=baseline_serving
        token_binding={} if token_operator is None else {'token_operator':token_operator}
        op=self.request(url+'?updateMask=template.containers%2Ctemplate.revision%2Ctraffic',method='PATCH',body=body,pre_send=authorize_now,**token_binding)
        self.record_activation_operation(target,op)
        deadline=time.monotonic()+180
        while not self.activation_operation_settled:
            if time.monotonic()>deadline:
                raise ValueError('Service operation outcome unknown; do not retry automatically.')
            time.sleep(1);op=self.request('https://run.googleapis.com/v2/'+self.activation_operation)
            self.record_activation_operation(target,op)
        if op.get('error'):raise ValueError('Conditional service operation failed.')
        current=self.request(url)
        def revision_name(value):
            if not isinstance(value,str) or not value:return ''
            return value if '/' in value else target['service']+'/revisions/'+value
        revision=revision_name(current.get('latestReadyRevision'))
        expected_template=copy.deepcopy(service['template']);expected_template['containers']=containers
        # Server-managed revision name is expected to change; no other template
        # setting may be silently replaced by the release operation.
        new_template=copy.deepcopy(current.get('template',{}));expected_template.pop('revision',None);new_template.pop('revision',None)
        traffic=current.get('trafficStatuses',[])
        verified=(new_template==expected_template and current.get('uid')==service.get('uid') and revision_name(current.get('latestCreatedRevision'))==revision
            and revision!=revision_name(service.get('latestReadyRevision')) and current.get('reconciling') is not True
            and isinstance(current.get('generation'),str) and bool(current['generation'])
            and current.get('generation')==current.get('observedGeneration')
            and current.get('terminalCondition',{}).get('state')=='CONDITION_SUCCEEDED'
            and len(traffic)==1 and traffic[0].get('percent')==100 and revision_name(traffic[0].get('revision'))==revision and not traffic[0].get('tag'))
        if verified:
            actual=self.request('https://run.googleapis.com/v2/'+revision)
            expected_serving=copy.deepcopy(self.baseline_serving)
            next(e for e in expected_serving['containers'][0]['env'] if e.get('name')=='REGISTRATION_LIFECYCLE_WRITES_ENABLED')['value']='true'
            verified=(self.revision_configuration(actual)==expected_serving and actual.get('reconciling') is not True
                and any(c.get('type')=='Ready' and c.get('state')=='CONDITION_SUCCEEDED' for c in actual.get('conditions',[])))
        return {'revision':revision,'verified':verified}
