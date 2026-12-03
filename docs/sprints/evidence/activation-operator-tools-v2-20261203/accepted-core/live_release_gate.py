"""Operator-only CP release coordinator. Imports never authenticate or mutate.

Live observations are collected through an in-process client, never loaded from
a supplied 'passed' receipt. Default execution is check-only. The offline proof
parser retains its original scope and is not promoted into a cloud verifier.
"""
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from verify_credential_fence import METHOD, instant, load_json, require, verify_bundle
from release_proof_v2 import SCHEMA, verify_execution_approval


def evaluate_live_release(bundle, trust, client, *, execute=False, clock=None):
    require(type(execute) is bool, 'Invalid execution mode.')
    clock = clock or (lambda: datetime.now(timezone.utc))
    proof_trust = {k: trust[k] for k in ('approved_hash','accepted_implementation','reviewers','activation_approved')}
    v2=isinstance(bundle,dict) and bundle.get('schemaVersion')==SCHEMA
    if v2:
        proof_trust.update({k:trust.get(k) for k in ('approved_historical_hashes','approved_config_hash','accepted_gate_sha')})
    accepted_gate = trust.get('accepted_gate_sha','')
    config_hash = trust.get('approved_config_hash','')
    require(re.fullmatch(r'[0-9a-f]{40}', accepted_gate or ''), 'Accepted gate source required.')
    require(re.fullmatch(r'sha256:[0-9a-f]{64}', config_hash or ''), 'Independent full-configuration approval required.')
    verify_bundle(bundle, **proof_trust, now=clock())
    target = bundle['request']
    historical_proof=bundle['historicalEvidence']['fence']['body']['proof'] if v2 else bundle['proof']

    def maintenance():
        if not v2:return
        policy=bundle['currentProof']['maintenancePolicy']
        report=client.external_maintenance(target,policy)
        require(isinstance(report,dict) and set(report)=={'observedAt','service','serviceUid','requiredIngress','observedIngress','coveredRoutes'},
                'Authoritative maintenance observation required.')
        require(report['service']==target['service'] and report['serviceUid']==policy['serviceUid']
                and report['requiredIngress']==report['observedIngress']==policy['requiredIngress']
                and isinstance(report['coveredRoutes'],list) and sorted(report['coveredRoutes'])==sorted(policy['coveredRoutes']),
                'External maintenance lost or unknown; locks are insufficient.')
        observed=instant(report['observedAt']);now=clock()
        require(instant(bundle['review']['reviewedAt'])<=observed<=now and (now-observed).total_seconds()<=60,
                'External maintenance observation stale/unknown.')

    def execution_approval():
        if not v2 or not execute:return
        authorization,operator=client.execution_authorization()
        verify_execution_approval(bundle,trust,authorization,source=client.execution_source(),operator=operator,now=clock())

    def validate_source():
        source=client.execution_source()
        require(source == {'sha':accepted_gate,'clean':True}, 'Dirty or unaccepted execution source.')

    def cloud_fresh(cloud,now=None):
        observed=instant(cloud.get('observedAt'));now=clock() if now is None else now
        require(instant(bundle['review']['reviewedAt']) <= observed <= now and
                (now-observed).total_seconds() <= 60, 'Live cloud observation stale or precedes review.')

    def persistence():
        if not v2:return
        ids=sorted(bundle['historicalEvidence']['workflow']['body']['registrationIdsAfter'])
        report=client.registration_persistence(target,ids)
        require(isinstance(report,dict) and set(report)=={'instance','database','expectedIds','presentIds','totalCount'},
                'Current persistence observation required.')
        require(report['instance']==target['instance_connection_name'] and report['database']==target['database']
                and report['expectedIds']==ids and report['presentIds']==ids
                and type(report['totalCount']) is int and report['totalCount']>=len(ids),
                'Historical registration IDs missing or persistence observation mismatched.')

    def observe():
        verify_bundle(bundle, **proof_trust, now=clock())
        validate_source()
        cloud=client.cloud_configuration(target)
        require(cloud.get('cloudFieldsMatch') is True and cloud.get('readOnly') is True and
                cloud.get('releaseActivationAllowed') is False, 'Authoritative cloud observation failed.')
        require(cloud.get('configReviewHash') == config_hash, 'Full cloud configuration differs from approved content.')
        cloud_fresh(cloud)
        facts=cloud.get('observed',{})
        require(all(isinstance(facts.get(k),str) and facts[k] for k in
                    ('serviceEtag','serviceUid','jobEtag','jobUid','servingRevision')), 'Cloud identity/concurrency facts missing.')
        require(client.image_digest(target) == target['image_digest'], 'SHA tag/digest mapping changed.')
        sql=client.sql_configuration(target)
        require(sql.get('instance') == target['instance_connection_name'] and sql.get('database') == target['database']
                and sql.get('roles') == target['roles'], 'Live SQL instance/database/role OID binding differs.')
        require(sql.get('replacementProfilesVerified') is True, 'Replacement SQL authority/isolation unverified.')
        require(type(sql.get('oldSessionCount')) is int and sql['oldSessionCount'] == 0, 'Old SQL sessions remain or are unknown.')
        require(sql.get('oldRoleAttributes') == historical_proof['oldRoleAttributes'] and
                sql.get('oldMemberships') == historical_proof['oldMemberships'], 'Old SQL attributes/memberships changed.')
        profile=historical_proof['migrationProfile']
        require(all(sql.get('migrationProfile',{}).get(k) == profile[k] for k in ('ownerRole','set','admin','inherit')),
                'Controlled migration profile changed.')
        persistence()
        validate_source()
        verify_bundle(bundle, **proof_trust, now=clock())
        maintenance()
        execution_approval()
        if v2:cloud_fresh(cloud)
        return cloud

    execution_approval()
    maintenance()
    initial=observe()
    def authorize_send():
        validate_source()
        verify_bundle(bundle, **proof_trust, now=clock())
        client.assert_write_barrier()
        execution_approval()
        maintenance()
        # Maintenance/authorization reads may take time; repeat clock/source and
        # same-backend locks immediately before returning to PATCH transport.
        validate_source()
        verify_bundle(bundle, **proof_trust, now=clock())
        if v2:
            client.assert_write_barrier()
            # No further I/O after this final shared time decision. Even the
            # lock inspection can outlive the approved window/proof age.
            send_now=clock()
            verify_bundle(bundle, **proof_trust, now=send_now)
            cloud_fresh(final,now=send_now)
    result={'decision':'live_preflight_verified','method':METHOD,'proofHash':trust['approved_hash'],
            'liveConfigurationVerified':True,'activationExecuted':False,'checkOnly':not execute,
            'acceptedGateSha':accepted_gate,'approvedConfigurationHash':config_hash,
            'scope':'LIVE_RELEASE_PREFLIGHT_WITH_REVIEWED_HISTORICAL_ATTESTATIONS'}
    if v2:result.update(schemaVersion=SCHEMA,externalMaintenanceVerified=True)
    if not execute:
        return result
    # Unlike a saved preflight receipt, this observation cannot be replayed into
    # release.sh. The approved execution holds the DB write barrier and re-reads.
    with client.write_freeze(target) as enforced:
        require(enforced is True, 'Enforceable database write barrier required.')
        final=observe()
        require(final['observed'] == initial['observed'] and final['configReviewHash'] == initial['configReviewHash'],
                'Configuration changed between preflight and execution.')
        try:
            token_binding={} if not v2 else {'token_operator':bundle['currentProof']['operator']}
            outcome=client.activate(target,final,authorize_now=authorize_send,**token_binding)
            require(outcome.get('verified') is True and isinstance(outcome.get('revision'),str)
                    and outcome['revision'].startswith(target['service']+'/revisions/'), 'Activation result unknown or mismatched.')
            client.assert_write_barrier()
            maintenance()
            if v2:client.assert_write_barrier()
        except (Exception, KeyboardInterrupt):
            # Never automatically release our data barrier merely because a
            # PATCH timed out or a postcheck failed. The real client waits under
            # the held locks for the exact operation to settle AND independently
            # observable compatible gate=false. Old state alone is insufficient.
            # It retries reads only; a manual recovery remains the operator's job.
            if getattr(client,'mutation_may_have_started',False):
                while True:
                    try:
                        client.wait_until_disabled(target)
                        if v2:
                            # A known disabled state alone is not enough to
                            # release a barrier while external isolation is lost.
                            maintenance_ok=False
                            try:
                                maintenance()
                                maintenance_ok=True
                            except Exception:
                                pass
                            # The final metadata read can outlive the SQL backend.
                            # Missing locks are a critical outcome, never success.
                            client.assert_write_barrier()
                            if not maintenance_ok:
                                time.sleep(2)
                                continue
                        break
                    except KeyboardInterrupt:
                        continue
            raise
    return {**result,'decision':'activation_verified','activationExecuted':True,'revision':outcome['revision']}


def configuration_from_environment(env):
    require(env.get('LIFECYCLE_DB_FENCE_METHOD') == METHOD, 'Explicit CP method required; no legacy fallback.')
    require(env.get('ROLLBACK') == 'true' and env.get('ACTIVATE_LIFECYCLE') == 'true',
            'CP supports only explicit reuse of an already reviewed state-aware candidate.')
    check=env.get('CP_CHECK_ONLY','true')
    execute=env.get('CP_EXECUTE_APPROVED_ACTIVATION','false')
    require(check in ('true','false') and execute in ('true','false'), 'Invalid CP execution flags.')
    require((check,execute) in (('true','false'),('false','true')), 'Choose check-only or separately approved execution.')
    bundle=load_json(env['CP_FENCE_BUNDLE_PATH'])
    trust={'approved_hash':env['CP_APPROVED_PROOF_SHA256'],
           'accepted_implementation':env['CP_ACCEPTED_IMPLEMENTATION_SHA'],
           'reviewers':[env['CP_APPROVED_REVIEWER']],
           'activation_approved':env.get('CP_ACTIVATION_APPROVED') == 'true',
           'accepted_gate_sha':env['CP_ACCEPTED_RELEASE_GATE_SHA'],
           'approved_config_hash':env['CP_APPROVED_CONFIG_SHA256']}
    v2=isinstance(bundle,dict) and bundle.get('schemaVersion')==SCHEMA
    if v2:
        # Private operator context, not a new hosted workflow input or GitHub variable.
        # Pins must come from actual independent review, never copied from bundle.
        from pathlib import Path
        pin_path=Path(env['CP_V2_TRUST_PATH']).resolve()
        require(not pin_path.is_relative_to(Path(__file__).resolve().parents[1]), 'Trusted context must be outside checkout.')
        pins=load_json(pin_path)
        require(isinstance(pins,dict) and set(pins)=={'historicalHashes','executionApprovers'}, 'Invalid trusted V2 context.')
        trust['approved_historical_hashes']=pins['historicalHashes']
        require(isinstance(pins['executionApprovers'],list) and pins['executionApprovers']
                and all(isinstance(v,str) and v for v in pins['executionApprovers']), 'Authorized approver identities required.')
        trust['execution_approvers']=pins['executionApprovers']
        if execute=='true':
            trust['approved_execution_hash']=env['CP_EXECUTION_APPROVAL_SHA256']
    proof_keys=('approved_hash','accepted_implementation','reviewers','activation_approved')
    if v2:proof_keys+=('approved_historical_hashes','accepted_gate_sha','approved_config_hash')
    verify_bundle(bundle, **{k:trust[k] for k in proof_keys})
    t=bundle['request']
    region=t['instance_connection_name'].split(':')[1]
    require(env.get('PROJECT_ID') == t['project'] and env.get('REGION') == region and
            env.get('SERVICE_NAME','gather') == t['service'].split('/')[-1] and
            env.get('MIGRATE_JOB_NAME','gather-migrate') == t['job'].split('/')[-1] and
            env.get('IMAGE_TAG') == t['image_sha'] and env.get('EXPECTED_IMAGE_DIGEST') == t['image_digest'],
            'Release environment differs from approved request.')
    return bundle,trust,execute == 'true'


def main():
    # Validate proof/mode/request before constructing any authenticated client.
    bundle,trust,execute=configuration_from_environment(os.environ)
    from live_release_client import GoogleLiveReleaseClient
    kwargs={}
    if bundle.get('schemaVersion')==SCHEMA and execute:
        path=os.path.realpath(os.environ['CP_EXECUTION_APPROVAL_PATH'])
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        require(not Path(path).is_relative_to(root), 'Private authorization must be outside checkout.')
        digest=os.environ['CP_EXECUTION_APPROVAL_SHA256'];operator=os.environ['CP_OPERATOR_IDENTITY']
        require(re.fullmatch(r'sha256:[0-9a-f]{64}',digest), 'Trusted execution approval hash required.')
        kwargs={'approval_path':path,'approval_hash':digest,'operator':operator}
    with GoogleLiveReleaseClient(**kwargs) as client:
        result=evaluate_live_release(bundle,trust,client,execute=execute)
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':
    try:main()
    except Exception:
        # No raw HTTP, SQL, subprocess or private payload exceptions in CI logs.
        print('CP live release blocked or outcome unverified; inspect the private operator context. No automatic retry.',file=sys.stderr)
        sys.exit(1)
