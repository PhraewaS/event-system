"""Bounded PRE reads only. Importing this module performs no Cloud request.

No rollout, Secret access, credential retrieval or retry is implemented here.
The sole allowed POST is the read-only project getIamPolicy API.
"""
import hashlib
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

SERVICE = 'https://asia-southeast1-run.googleapis.com/apis/serving.knative.dev/v1/namespaces/297614851283/services/gather'
SERVICE_IAM = 'https://run.googleapis.com/v1/projects/cpe334-omega-3/locations/asia-southeast1/services/gather:getIamPolicy'
PROJECT_IAM = 'https://cloudresourcemanager.googleapis.com/v1/projects/cpe334-omega-3:getIamPolicy'
PROJECT_IAM_OPTIONS = {'options': {'requestedPolicyVersion': 3}}
SESSION = 'https://secretmanager.googleapis.com/v1/projects/297614851283/secrets/gather-session-secret'
DB_VERSION = 'https://secretmanager.googleapis.com/v1/projects/297614851283/secrets/gather-runtime-database-url-v2/versions/2'
REVISIONS = SERVICE.rsplit('/services/', 1)[0] + '/revisions'


class PreReadStopped(RuntimeError):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def validate_read(request, data):
    parsed = urlparse(request.full_url)
    endpoint = parsed._replace(query='', fragment='').geturl()
    query = parse_qs(parsed.query, keep_blank_values=True)
    method = request.get_method()  # Request.method can be absent for inferred GET.
    if parsed.fragment:
        raise PreReadStopped('Fragments are outside the read scope')
    if method == 'POST' and endpoint == PROJECT_IAM and not query and data == PROJECT_IAM_OPTIONS:
        return
    if method != 'GET' or data is not None:
        raise PreReadStopped('Only explicitly allowlisted metadata reads are permitted')
    if endpoint in (SERVICE, SERVICE_IAM, SESSION, DB_VERSION) and not query:
        return
    if endpoint == SESSION + '/versions' and set(query) <= {'pageSize', 'pageToken'}:
        return
    if endpoint == REVISIONS and set(query) <= {'limit', 'continue'}:
        return
    raise PreReadStopped('Endpoint is outside the bounded read scope')


class ReadClient:
    def __init__(self, output, token, opener=None):
        self.output = Path(output)
        self.output.mkdir(exist_ok=False)
        self._token = token
        self._open = opener or build_opener(NoRedirect()).open
        self.stopped = False
        self.attempts = 0
        self.calls = []

    def _write(self, name, raw):
        path = self.output / name
        with path.open('xb') as file:
            file.write(raw)
        try:
            path.chmod(0o600)
        except OSError:
            pass

    def _record_call(self, record):
        self.calls.append(record)

    def get(self, stage, url, data=None):
        if self.stopped:
            raise PreReadStopped('This PRE client is stopped; no request was sent')
        request = None
        try:
            if not stage or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in stage):
                raise PreReadStopped('Invalid evidence filename')
            request = Request(url, data=None if data is None else json.dumps(data).encode(),
                              headers={'Authorization': 'Bearer ' + self._token, 'Content-Type': 'application/json'})
            validate_read(request, data)
            self.attempts += 1
            with self._open(request, timeout=45) as response:
                raw = response.read()
                status = response.getcode()
            self._write(stage + '.private.json', raw)  # Preserve before parsing/logging.
            value = json.loads(raw)
            self._record_call({'stage': stage, 'method': request.get_method(), 'url': url,
                               'httpStatus': status, 'privateSha256': hashlib.sha256(raw).hexdigest()})
            return value
        except Exception as error:
            self.stopped = True
            record = {'status': 'STOP_PRE_READ', 'stage': stage, 'errorType': type(error).__name__,
                      'method': request.get_method() if request is not None else None,
                      'httpRequestAttempts': self.attempts, 'cloudUpdateRequests': 0, 'retry': False}
            if isinstance(error, HTTPError):
                record['httpStatus'] = error.code
                self._write(stage + '-error.private.txt', error.read())
            self._write('stop-public.json', (json.dumps(record, indent=2) + '\n').encode())
            raise PreReadStopped('PRE read stopped; inspect the saved evidence. No retry was made.') from None
