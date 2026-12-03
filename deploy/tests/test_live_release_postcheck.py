"""Regression for the live Service/Revision container representation mismatch.

Synthetic transport only. Never authenticates, changes Cloud Run, or locks SQL.
"""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from live_release_client import GoogleLiveReleaseClient
from test_credential_proof import fixture


class MonitoringContinues(BaseException):
    pass


def scenario(explicit_name=False):
    target = fixture()[0]['request']
    root = target['service']
    template = {
        'revision': 'old', 'serviceAccount': target['runtime_service_account'],
        'volumes': [{'name': 'sql', 'cloudSqlInstance': {'instances': [target['instance_connection_name']]}}],
        'containers': [{'image': 'approved@sha256:' + 'a' * 64,
                        'env': [{'name': 'REGISTRATION_LIFECYCLE_WRITES_ENABLED', 'value': 'false'},
                                {'name': 'DATABASE_URL', 'valueSource': {'secretKeyRef': {'secret': 'runtime', 'version': '2'}}}],
                        'resources': {'limits': {'cpu': '1', 'memory': '512Mi'}},
                        'ports': [{'containerPort': 8080}],
                        'startupProbe': {'tcpSocket': {'port': 8080}},
                        'volumeMounts': [{'name': 'sql', 'mountPath': '/cloudsql'}]}],
    }
    if explicit_name:
        template['containers'][0]['name'] = 'explicit-app'
    old = {'name': root, 'uid': 'uid', 'etag': 'etag', 'template': copy.deepcopy(template),
           'latestReadyRevision': root + '/revisions/old', 'latestCreatedRevision': root + '/revisions/old',
           'generation': '1', 'observedGeneration': '1', 'terminalCondition': {'state': 'CONDITION_SUCCEEDED'},
           'trafficStatuses': [{'revision': 'old', 'percent': 100}]}
    serving = {k: copy.deepcopy(template[k]) for k in ('containers', 'volumes', 'serviceAccount')}
    serving['containers'][0].setdefault('name', 'gather-1')
    serving.update(name=root + '/revisions/old', conditions=[{'type': 'Ready', 'state': 'CONDITION_SUCCEEDED'}])
    current = copy.deepcopy(old)
    current['template']['revision'] = 'new'
    current['template']['containers'][0]['env'][0]['value'] = 'true'
    current.update(latestReadyRevision=root + '/revisions/new', latestCreatedRevision=root + '/revisions/new',
                   generation='2', observedGeneration='2', trafficStatuses=[{'revision': 'new', 'percent': 100}])
    actual = copy.deepcopy(serving)
    actual['name'] = root + '/revisions/new'
    actual['containers'][0]['env'][0]['value'] = 'true'
    observation = {'observed': {'serviceEtag': 'etag', 'serviceUid': 'uid', 'servingRevision': root + '/revisions/old'}}
    return target, old, serving, current, actual, observation


def transport(client, target, old, serving, current, actual):
    sent = []
    def request(url, **kwargs):
        if kwargs.get('method') == 'PATCH':
            sent.append(copy.deepcopy(kwargs))
            return {'name': target['service'].split('/services/')[0] + '/operations/activation',
                    'done': True, 'response': {'name': target['service']}}
        if url.endswith('/revisions/old'):
            return copy.deepcopy(serving)
        if url.endswith('/revisions/new'):
            return copy.deepcopy(actual)
        return copy.deepcopy(current if sent else old)
    client.request = Mock(side_effect=request)
    return sent


class RevisionPostcheck(unittest.TestCase):
    def test_activation_accepts_server_generated_container_name_without_dropping_fields(self):
        t, old, serving, current, actual, observation = scenario()
        client = GoogleLiveReleaseClient()
        sent = transport(client, t, old, serving, current, actual)
        result = client.activate(t, observation, authorize_now=lambda: None)
        self.assertTrue(result['verified'])
        self.assertEqual(len(sent), 1)
        self.assertNotIn('name', sent[0]['body']['template']['containers'][0])
        self.assertEqual(serving['containers'][0]['name'], 'gather-1')
        self.assertEqual(serving['containers'][0]['env'][0]['value'], 'false')

    def test_explicit_container_name_remains_exact(self):
        t, old, serving, current, actual, observation = scenario(True)
        client = GoogleLiveReleaseClient(); transport(client, t, old, serving, current, actual)
        self.assertTrue(client.activate(t, observation, authorize_now=lambda: None)['verified'])

    def test_revision_configuration_drift_cannot_pass(self):
        edits = {
            'name': lambda r: r['containers'][0].update(name='unexpected'),
            'missing-name': lambda r: r['containers'][0].pop('name'),
            'image': lambda r: r['containers'][0].update(image='different'),
            'secret-version': lambda r: r['containers'][0]['env'][1]['valueSource']['secretKeyRef'].update(version='latest'),
            'resources': lambda r: r['containers'][0]['resources']['limits'].update(memory='1Gi'),
            'port': lambda r: r['containers'][0]['ports'][0].update(containerPort=9090),
            'probe': lambda r: r['containers'][0]['startupProbe']['tcpSocket'].update(port=9090),
            'mount': lambda r: r['containers'][0]['volumeMounts'][0].update(mountPath='/other'),
            'identity': lambda r: r.update(serviceAccount='different'),
            'volume': lambda r: r.update(volumes=[]),
            'extra-container': lambda r: r['containers'].append(copy.deepcopy(r['containers'][0])),
        }
        for label, edit in edits.items():
            with self.subTest(label=label):
                t, old, serving, current, actual, observation = scenario()
                edit(actual); client = GoogleLiveReleaseClient()
                sent = transport(client, t, old, serving, current, actual)
                self.assertFalse(client.activate(t, observation, authorize_now=lambda: None)['verified'])
                self.assertEqual(len(sent), 1)

    def test_service_template_drift_cannot_pass_even_if_revision_matches(self):
        t, old, serving, current, actual, observation = scenario()
        current['template']['containers'][0]['resources']['limits']['memory'] = '1Gi'
        client = GoogleLiveReleaseClient(); transport(client, t, old, serving, current, actual)
        self.assertFalse(client.activate(t, observation, authorize_now=lambda: None)['verified'])

    def test_unreviewed_or_unready_baseline_cannot_send_patch(self):
        for kind in ('wrong-observed-revision', 'wrong-resource', 'not-ready', 'enabled-baseline', 'missing-observed-revision'):
            with self.subTest(kind=kind):
                t, old, serving, current, actual, observation = scenario()
                if kind == 'wrong-observed-revision': observation['observed']['servingRevision'] = t['service'] + '/revisions/other'
                elif kind == 'missing-observed-revision': observation['observed'].pop('servingRevision')
                elif kind == 'wrong-resource': serving['name'] = t['service'] + '/revisions/other'
                elif kind == 'not-ready': serving['conditions'][0]['state'] = 'CONDITION_FAILED'
                else: serving['containers'][0]['env'][0]['value'] = 'true'
                client = GoogleLiveReleaseClient(); sent = transport(client, t, old, serving, current, actual)
                with self.assertRaises(ValueError): client.activate(t, observation, authorize_now=lambda: None)
                self.assertEqual(sent, [])

    def test_disabled_recovery_uses_immutable_revision_baseline_and_gets_only(self):
        t, old, serving, _, _, _ = scenario()
        client = GoogleLiveReleaseClient(); client.baseline_service = old
        client.baseline_serving = {k: copy.deepcopy(serving[k]) for k in ('containers', 'volumes', 'serviceAccount')}
        client.freeze_cursor = Mock(); client.freeze_cursor.fetchone.return_value = (6,)
        client.activation_operation_settled = True
        client.request = Mock(side_effect=lambda url, **kw: copy.deepcopy(serving if '/revisions/' in url else old))
        with patch('live_release_client.time.sleep', side_effect=MonitoringContinues):
            client.wait_until_disabled(t)
        self.assertTrue(all(call.kwargs.get('method', 'GET') == 'GET' for call in client.request.call_args_list))
        self.assertEqual(client.freeze_cursor.execute.call_count, 2)

    def test_disabled_recovery_rejects_changed_container_name_without_releasing_barrier(self):
        t, old, serving, _, _, _ = scenario()
        client = GoogleLiveReleaseClient(); client.baseline_service = old
        client.baseline_serving = {k: copy.deepcopy(serving[k]) for k in ('containers', 'volumes', 'serviceAccount')}
        client.freeze_cursor = Mock(); client.freeze_cursor.fetchone.return_value = (6,)
        client.activation_operation_settled = True
        serving['containers'][0]['name'] = 'drift'
        client.request = Mock(side_effect=lambda url, **kw: serving if '/revisions/' in url else old)
        with patch('live_release_client.time.sleep', side_effect=MonitoringContinues):
            with self.assertRaises(MonitoringContinues): client.wait_until_disabled(t)


if __name__ == '__main__': unittest.main(verbosity=2)
