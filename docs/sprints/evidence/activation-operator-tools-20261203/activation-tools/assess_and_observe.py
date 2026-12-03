"""Scoped delta disposition and final read-only observation. Unknowns stop."""
from operations import *
def main():
    window();audit=load('current-audit-delta.json');inventory=load('writer-channels-live.json')
    require(all(g['http']==200 and g['paginationComplete'] for g in audit['groups']),'Incomplete audit delta')
    previous=json.loads((BASE/'actual-window-2145-20261203/ingress-restored.json').read_text())
    entry=load('ingress-enter.json')
    observed_times=[datetime.datetime.fromisoformat(previous['observedAt']),datetime.datetime.fromisoformat(entry['observedAt'])]
    def expected_ingress_time(value):
        t=datetime.datetime.fromisoformat(value.replace('Z','+00:00'))
        return any(-180<=(t-x).total_seconds()<=60 for x in observed_times)
    rows=[];unknown=[]
    for group in audit['groups']:
        for e in group['entries']:
            method=e.get('methodName') or '';resource=e.get('resourceName') or '';actor=e.get('principalEmail');reason=None
            if e['statusCode']==0:
                if method=='google.cloud.run.v2.Services.UpdateService' and resource==SERVICE and actor=='natthawadee.phukhamao@gmail.com' and expected_ingress_time(e['timestamp']):reason='Bound prior restoration/current ingress entry; actual operation records and unchanged full configuration attached.'
                elif method=='/Services.UpdateService' and resource=='namespaces/cpe334-omega-3/services/gather' and expected_ingress_time(e['timestamp']):reason='System completion associated with bound ingress operations.'
                elif method=='iam.serviceAccounts.actAs' and resource.endswith('/'+TARGET['runtime_service_account']) and actor=='natthawadee.phukhamao@gmail.com' and expected_ingress_time(e['timestamp']):reason='actAs authorization associated with bound ingress change; not an IAM binding mutation.'
                elif method=='cloudsql.instances.connect' and resource=='projects/cpe334-omega-3/instances/gather-pg' and actor in ('natthawadee.phukhamao@gmail.com',TARGET['runtime_service_account'],TARGET['migrator_service_account']):reason='Connection metadata for a named operator/replacement identity; not a statement-level SQL audit or elimination of privileged paths.'
            if reason is None:unknown.append(e)
            rows.append(dict(e,assessment=reason or 'OPERATOR_DISPOSITION_REQUIRED'))
    assessment={'state':'ASSESSED_WITHIN_ACCEPTED_NAMED_SCOPE' if not unknown else 'STOP_UNRESOLVED_RELEVANT_DELTA','assessedAt':NOW().isoformat(),'auditDeltaHash':canonical_hash(audit),'inventoryHash':canonical_hash(inventory),'entryAssessments':rows,'unresolvedRelevantChanges':unknown,'scope':'Only already accepted named exceptions plus bound operation/connection metadata. Unknown actions do not become pass automatically. Raw log times/limitations remain unchanged.'}
    save('DELTA-ASSESSMENT.json',assessment);require(not unknown,'Relevant delta requires explicit disposition; no activation')
    m.clean_source();s=get_service();m.verify(s,load('service-before.json')['signature']);require(s['ingress']=='INGRESS_TRAFFIC_INTERNAL_ONLY','Maintenance lost')
    save('terminal-service-observation.json',m.project(s))
    with m.ReadOnlyClient() as client:observation=client.external_maintenance(TARGET,load('maintenance-policy.json'))
    save('terminal-maintenance-observation.json',observation)
    print(json.dumps({'deltaEntries':len(rows),'terminalObservedAt':observation['observedAt'],'unresolved':0,'activationExecuted':False}))
if __name__=='__main__':main()
