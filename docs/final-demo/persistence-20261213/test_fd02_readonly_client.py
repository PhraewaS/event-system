"""Offline synthetic regression checks. Never use a live network or credentials."""
import io
import json
from pathlib import Path
import tempfile
import unittest
from urllib.error import HTTPError
from unittest.mock import Mock, patch
from fd02_readonly_client import (DB_VERSION, PROJECT_IAM, SERVICE, SERVICE_IAM, SESSION,
                                 NoRedirect, PreReadStopped, ReadClient, PROJECT_IAM_OPTIONS)


class Response(io.BytesIO):
    def getcode(self):
        return 200


class ReadRegression(unittest.TestCase):
    def setUp(self):
        self.test_root = Path(__file__).resolve().parent
        self.temp = tempfile.TemporaryDirectory(dir=self.test_root, prefix='fd02-synthetic-')
        assert Path(self.temp.name).resolve().is_relative_to(self.test_root)
        self.output = Path(self.temp.name) / 'round'
        self.opener = Mock(return_value=Response(b'{"synthetic":true}'))
        self.client = ReadClient(self.output, 'SYNTHETIC_TOKEN_ONLY', self.opener)

    def tearDown(self):
        assert Path(self.temp.name).resolve().is_relative_to(self.test_root)
        self.temp.cleanup()

    def test_inferred_get_logs_without_request_method_attribute(self):
        self.assertEqual(self.client.get('service', SERVICE), {'synthetic': True})
        request = self.opener.call_args.args[0]
        self.assertFalse(hasattr(request, 'method'))
        self.assertEqual(self.client.calls[0]['method'], 'GET')
        self.assertEqual(self.client.attempts, 1)

    def test_corrected_iam_route_uses_documented_resource(self):
        self.client.get('service-iam', SERVICE_IAM)
        self.assertEqual(self.opener.call_args.args[0].full_url, SERVICE_IAM)

    def test_wrong_old_iam_route_stops_before_network(self):
        with self.assertRaises(PreReadStopped):
            self.client.get('service-iam', SERVICE + ':getIamPolicy')
        self.opener.assert_not_called()

    def test_project_iam_post_is_only_read_action(self):
        self.client.get('project-iam', PROJECT_IAM, PROJECT_IAM_OPTIONS)
        request = self.opener.call_args.args[0]
        self.assertEqual(request.get_method(), 'POST')
        self.assertEqual(json.loads(request.data), PROJECT_IAM_OPTIONS)

    def test_project_iam_without_conditions_version_is_blocked(self):
        with self.assertRaises(PreReadStopped):
            self.client.get('project-iam', PROJECT_IAM, {})
        self.opener.assert_not_called()

    def test_business_or_service_post_blocked_before_network(self):
        with self.assertRaises(PreReadStopped):
            self.client.get('bad', SERVICE, {'spec': {}})
        self.opener.assert_not_called()

    def test_secret_payload_read_blocked_before_network(self):
        with self.assertRaises(PreReadStopped):
            self.client.get('bad', SESSION + '/versions/1:access')
        self.opener.assert_not_called()

    def test_http_failure_preserved_and_client_cannot_retry(self):
        body = b'{"error":{"code":404,"message":"PRIVATE_SYNTHETIC_DETAIL"}}'
        self.opener.side_effect = HTTPError(SERVICE_IAM, 404, 'Not Found', {}, io.BytesIO(body))
        with self.assertRaises(PreReadStopped):
            self.client.get('iam', SERVICE_IAM)
        with self.assertRaises(PreReadStopped):
            self.client.get('db', DB_VERSION)
        self.assertEqual(self.opener.call_count, 1)
        self.assertEqual((self.output/'iam-error.private.txt').read_bytes(), body)
        public = (self.output/'stop-public.json').read_text()
        self.assertNotIn('SYNTHETIC_TOKEN_ONLY', public)
        self.assertNotIn('PRIVATE_SYNTHETIC_DETAIL', public)
        self.assertEqual(json.loads(public)['httpStatus'], 404)

    def test_response_saved_before_parse_failure(self):
        self.opener.return_value = Response(b'not-json')
        with self.assertRaises(PreReadStopped):
            self.client.get('service', SERVICE)
        self.assertEqual((self.output/'service.private.json').read_bytes(), b'not-json')
        self.assertTrue(self.client.stopped)

    def test_response_saved_before_logging_failure(self):
        with patch.object(self.client, '_record_call', side_effect=AttributeError('synthetic log fault')):
            with self.assertRaises(PreReadStopped):
                self.client.get('service', SERVICE)
        self.assertTrue((self.output/'service.private.json').exists())
        with self.assertRaises(PreReadStopped):
            self.client.get('iam', SERVICE_IAM)
        self.assertEqual(self.opener.call_count, 1)

    def test_no_redirect_and_no_import_time_requests(self):
        self.assertIsNone(NoRedirect().redirect_request(None, None, 302, '', {}, 'https://example.invalid'))
        self.opener.assert_not_called()


if __name__ == '__main__':
    unittest.main(verbosity=2)
