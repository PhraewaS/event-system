"""Read-only candidate evidence audit; Python3.9+/Git. No DB/cloud/test execution.

Optional: --local-log-dir PATH --browser-report PATH reconcile retained originals.
--self-test exercises in-memory negative controls without editing evidence.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
BASE = '7a986794008beeebdc5759c2d3f52f1d38c7dd18'

def require(ok, message):
    if not ok:
        raise ValueError(message)

def text(path):
    return path.read_text(encoding='utf-8-sig').replace('\r\n', '\n')

def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

def identities(cases, fields):
    return [tuple(c[f] for f in fields) for c in cases]

def fingerprint(values):
    return digest(json.dumps(sorted(values), ensure_ascii=False))

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT).decode('utf-8').replace('\r\n', '\n')

def validate(d, catalog):
    require(d['issue'] == 116 and d['candidateCommit'] == BASE, 'Wrong candidate/contract')
    require(d['productInputSha256'] == catalog['sourceFileSha256'] and len(d['productInputSha256']) == 113, 'Changed input inventory')
    a, b = d['application'], d['browser']
    require((a['result'], a['exitCode'], a['files'], a['passed'], a['failed']) == ('PASS', 0, 26, 370, 0), 'Application process/counts')
    require((b['result'], b['exitCode'], b['passed'], b['attemptsPerCase']) == ('PASS', 0, 46, 1), 'Browser process/counts')
    require(all(b['stats'][k] == v for k, v in dict(expected=46, skipped=0, unexpected=0, flaky=0).items()), 'Browser skip/failure/retry')
    for section, cases, fields in [('application', 'applicationCases', ('file', 'title')), ('browser', 'browserCases', ('file', 'title', 'project'))]:
        source = identities(catalog[cases], fields)
        require(len(source) == len(set(source)), 'Duplicate accepted case identity')
        require(d[section]['identitySha256'] == fingerprint(source), 'Case identity mismatch: ' + section)
    require(d['passedCatalogKeys'] == sorted(c['key'] for c in catalog['applicationCases'] + catalog['browserCases']), 'Case key inventory')
    require(d['hostCapture']['result'] == d['hostPersistence']['result'] == 'PASS', 'Host journey status')
    require(d['hostCapture']['domainDigest'] == d['hostPersistence']['domainDigest'], 'Host persistence digest')
    require(d['hostCapture']['counts'] == d['hostPersistence']['counts'] == dict(users=4, events=4, registrations=1, schema_migrations=4), 'Host counts')
    require(d['hostPersistence']['domainRowsLedgerPasswordHashesUnchanged'] and d['hostPersistence']['existingSessionAndRolesPreserved'], 'Persistence scope')
    require(d['actualRestart']['candidate'] == BASE and d['actualRestart']['oldPid'] != d['actualRestart']['newPid'], 'No actual bound restart')
    require(d['shutdown']['hostStopped'] and d['shutdown']['ownClusterStopped'], 'Own local resources not stopped')
    uat = d['independentUat']
    require(uat['status'] == 'NOT_VERIFIED' and not uat['currentTestersConfirmed'] and uat['scheduledAt'] is None and uat['currentAcceptance'] is None, 'Unsupported independent acceptance')
    require([c['id'] for c in uat['cases']] == [f'CQA-UAT-{i:02}' for i in range(1, 22)], 'UAT case inventory')
    for c in uat['cases']:
        require(c['candidate'] == BASE and c['status'] == 'NOT_VERIFIED', 'Unsupported UAT case status')
        require(all(c[k] for k in ['origin', 'role', 'preconditions', 'steps', 'expected', 'changeImpact']), 'Incomplete UAT oracle')
        require(all(c[k] is None for k in ['actual', 'tester', 'team', 'executedAt', 'retestVersion']) and c['evidence'] == [] and c['defects'] == [], 'Invented current UAT execution')
    require([(h['issue'], h['commit'], h['passed'], h['failed']) for h in d['historicalUat']] == [(75, '7c3f5d82ea72fcdd752c2bb7c049ddaebb63e617', 9, 0), (76, '3b2b7c3cbfef18753c3494ad7e8e6e9566ea85e3', 16, 1), (76, 'da02edd0258aed2aaf6847f87577a717e8f533e9', 3, 0)], 'Historical UAT rebound')
    require([x['id'] for x in d['defects']] == ['CQA-D01', 'CQA-D02', 'CQA-D03', 'CQA-L01'], 'Defect/limitation inventory')
    require(d['defects'][2]['status'] == 'OPEN_KNOWN_LIMITATION' and d['defects'][3]['status'] == 'NOT_VERIFIED', 'Known limitation erased')
    require(len(d['dod']) == 8 and next(x for x in d['dod'] if x['area'] == 'independent_acceptance')['status'] == 'NOT_VERIFIED', 'DoD overclaim')
    require([x['status'] for x in d['dod']] == ['AUTOMATED_SUBSET_PASS', 'PASS', 'PENDING', 'NOT_VERIFIED', 'INCOMPLETE', 'NOT_VERIFIED', 'PARTIAL', 'PARTIAL'], 'Unsupported DoD completion')
    require(len(d['commands']) == 9 and all(x['result'] == 'PASS' and x['command'] and x['actual'] for x in d['commands']), 'Missing command outcomes')
    require(d['releaseDecision'] == 'BLOCKED_PENDING_INDEPENDENT_UAT_AND_FINAL_RELEASE_EVIDENCE' and d['finalAcceptance'] == 'INCOMPLETE', 'Unsupported release acceptance')
    require(len(d['selectedVisualReview']) == 4 and all(x['result'] == 'PASS_SELECTED_AUTHOR_OBSERVATION' for x in d['selectedVisualReview']), 'Visual observation inventory')
    require(len(d['failuresAndLimits']) >= 5, 'Missing limits/history')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--local-log-dir', type=Path)
    parser.add_argument('--browser-report', type=Path)
    args = parser.parse_args()
    require(bool(args.local_log_dir) == bool(args.browser_report), 'Supply both original-evidence paths')
    d = json.loads(text(HERE / 'candidate-results.json'))
    catalog_path = ROOT / 'docs/sprints/evidence/final-coverage/staging-results.json'
    catalog = json.loads(text(catalog_path))
    validate(d, catalog)
    require(text(catalog_path) == git('show', BASE + ':docs/sprints/evidence/final-coverage/staging-results.json'), 'Accepted source catalog altered')
    for path, expected in d['productInputSha256'].items():
        require(digest(text(ROOT / path)) == expected and digest(git('show', BASE + ':' + path)) == expected, 'Changed runtime input: ' + path)
    for path in ['docs/sprints/final-coverage-results.md', 'docs/sprints/final-coverage-acceptance.md', 'docs/sprints/final-coverage-cases.md', 'docs/sprints/evidence/final-reproduction/reproduction-results.json', 'docs/sprints/final-reproduction-guide.md']:
        require(text(ROOT / path) == git('show', BASE + ':' + path), 'Historical evidence changed: ' + path)
    changed = git('diff', BASE, '--name-only').splitlines() + git('ls-files', '--others', '--exclude-standard').splitlines()
    require(all(p == 'README.md' or p.startswith('docs/') for p in changed), 'Outside QA documentation scope')
    for item in d['selectedVisualReview']:
        require(hashlib.sha256((ROOT / item['path']).read_bytes()).hexdigest() == item['sha256'], 'Screenshot differs')
        require(item['candidate'] == BASE and item['viewportWidth'] in [390, 1440], 'Visual source/viewport')
    protocol = text(ROOT / 'docs/sprints/final-candidate-uat.md')
    report = text(ROOT / 'docs/sprints/final-candidate-qa.md')
    for row in d['dod']:
        require(f"| {row['id']} / {row['area']} | **{row['status']}** | {row['evidence']} |" in report, 'Rendered DoD differs')
    for defect in d['defects']:
        require(report.count('### ' + defect['id'] + '\n') == 1, 'Missing defect')
        section = report.split('### ' + defect['id'] + '\n', 1)[1].split('\n### ', 1)[0].split('\n## ', 1)[0]
        require(all(defect[k] in section for k in ['severity', 'behavior', 'affected', 'status', 'current', 'next']), 'Rendered defect differs')
    require(len(d['testExcerpts']) == 2, 'Missing domain/access excerpts')
    for excerpt in d['testExcerpts']:
        source = text(ROOT / excerpt['path'])
        require(source.splitlines()[excerpt['sourceStartLine'] - 1].startswith('test('), 'Incorrect excerpt line')
        require(excerpt['body'] in source and excerpt['body'] in report and digest(excerpt['body']) == excerpt['sha256'] and excerpt['candidate'] == BASE, 'Altered test excerpt')
    for c in d['independentUat']['cases']:
        require(protocol.count('### ' + c['id'] + '\n') == 1, 'Missing/duplicate rendered UAT case')
        section = protocol.split('### ' + c['id'] + '\n', 1)[1].split('\n### ', 1)[0].split('\n## ', 1)[0]
        for key in ['origin', 'role', 'preconditions', 'steps', 'expected', 'changeImpact', 'candidate']:
            require(c[key] in section, 'Rendered UAT mapping differs: ' + c['id'] + '/' + key)
        require('**NOT_VERIFIED**' in section and '**not recorded**' in section, 'Rendered UAT overclaim')
    references = 0
    for path in [ROOT / 'README.md', ROOT / 'docs/sprints/final-candidate-qa.md', ROOT / 'docs/sprints/final-candidate-uat.md']:
        for target in re.findall(r'\]\(([^)]+)\)', text(path)):
            if re.match('[a-z]+://', target):
                continue
            filename, _, fragment = unquote(target).partition('#')
            resolved = (path.parent / filename).resolve() if filename else path
            require(resolved.is_relative_to(ROOT) and resolved.is_file(), 'Broken/foreign reference: ' + target)
            if fragment and resolved.suffix == '.md':
                headings = re.findall(r'^#{1,6} (.+)$', text(resolved), re.M)
                anchors = {re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in headings}
                anchors.update(re.findall(r'<a id="([^"]+)"', text(resolved)))
                require(fragment in anchors, 'Broken anchor: ' + target)
            references += 1
    original = 'NOT_REQUESTED; derivative consistency only'
    if args.local_log_dir:
        for name, expected in d['localLogSha256'].items():
            require('/' not in name and '\\' not in name, 'Foreign log path')
            require(hashlib.sha256((args.local_log_dir / name).read_bytes()).hexdigest() == expected, 'Original log differs: ' + name)
        app = text(args.local_log_dir / 'pr4-application-tests.log')
        found = []
        for line in app.splitlines():
            match = re.search(r'✓\s+(tests/\S+\.test\.ts)\s+>\s+(.+?)\s+\d+(?:\.\d+)?(?:ms|s)\s*$', line)
            if match:
                found.append((match[1].replace('\\', '/'), match[2]))
        require(len(found) == len(set(found)) == 370 and fingerprint(found) == d['application']['identitySha256'], 'Original application identities')
        require(json.loads(text(args.local_log_dir / 'pr4-application-exit.json'))['exitCode'] == 0, 'Original app exit')
        require(json.loads(text(args.local_log_dir / 'pr4-browser-exit.json'))['exitCode'] == 0, 'Original browser exit')
        b = json.loads(text(args.browser_report)); found = []
        def walk(suites):
            for s in suites:
                for spec in s.get('specs', []):
                    for t in spec['tests']:
                        require(t['status'] == 'expected' and len(t['results']) == 1 and t['results'][0]['status'] == 'passed', 'Original browser failed/skip/retry')
                        found.append(('tests/e2e/' + Path(spec['file'].replace('\\', '/')).name, spec['title'], t['projectName']))
                walk(s.get('suites', []))
        walk(b['suites'])
        require(len(found) == len(set(found)) == 46 and fingerprint(found) == d['browser']['identitySha256'] and b['stats'] == d['browser']['stats'], 'Original browser identities/stats')
        original = 'PASS'
    controls = 0
    if args.self_test:
        for mutate in [lambda x: x['independentUat'].update(currentAcceptance='ACCEPTED'), lambda x: x['application'].update(identitySha256='0' * 64), lambda x: x.update(releaseDecision='READY')]:
            bad = copy.deepcopy(d); mutate(bad)
            try:
                validate(bad, catalog)
            except ValueError:
                controls += 1
            else:
                raise ValueError('Negative control accepted fabricated evidence')
    subprocess.run(['git', 'diff', BASE, '--check'], cwd=ROOT, check=True)
    print(json.dumps(dict(result='PASS', candidateCommit=BASE, criteria=7, runtimeInputHashes=113,
                         applicationCases=370, browserCases=46, catalogKeys=416, currentUatNotVerified=21,
                         historicalUatReports=3, defectsAndLimits=4, dodRows=8, selectedVisualObservations=4,
                         localReferences=references, negativeControlsRejected=controls,
                         originalEvidenceReconciliation=original, finalAcceptance='INCOMPLETE',
                         releaseDecision=d['releaseDecision']), indent=2))

if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit('FAIL: ' + str(error))
