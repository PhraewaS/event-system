"""Read-only reproduction record/source/reference audit. Python3.9+ and Git.
Does not install, execute product tests, connect to DB/cloud or restart processes.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
BASE = "3bc030a9cd0eba43edd031248ceec79746f90828"


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def text(path):
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8").replace("\r\n", "\n")


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def anchors(value):
    found, used = set(re.findall(r'<a id="([^"]+)"', value)), {}
    for heading in re.findall(r"^#{1,6} (.+)$", value, re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        n = used.get(slug, 0)
        found.add(slug if n == 0 else slug + "-" + str(n))
        used[slug] = n + 1
    return found


d = json.loads(text(HERE / "reproduction-results.json"))
require(d["testedProductCommit"] == BASE and d["issue"] == 114, "Wrong source/contract")
required_steps = {"freshInstall", "migrate", "seed", "build", "hostRuntime", "hostJourney", "repeatAndRestart", "application", "browser", "composeConfigBuildStart", "composeSmoke", "composeSeedAndRestart"}
steps = {step["id"]: step for step in d["steps"]}
require(set(steps) == required_steps and len(d["steps"]) == len(required_steps), "Missing/duplicate reproduction step")
require({s["criterion"] for s in steps.values()} == {f"REP-{i:02}" for i in range(1, 6)}, "Step criteria allocation")
for key, step in steps.items():
    require(step["command"] and step["actual"], "Unspecified command/result")
    require(step["result"] == ("NOT_VERIFIED" if key == "composeSeedAndRestart" else "PASS"), "Unsupported step result")
require(d["application"]["passed"] == 370 and d["application"]["files"] == 26 and d["application"]["failed"] == 0, "Application summary")
require(d["application"]["sourceCaseSetMatchesAcceptedCatalog"], "Unbound application cases")
require(d["browser"]["executions"] == 46 and d["browser"]["attemptsPerCase"] == 1 and d["browser"]["sourceCaseProjectSetMatchesAcceptedCatalog"], "Browser cases")
require(all(d["browser"]["stats"][k] == v for k, v in dict(expected=46, skipped=0, unexpected=0, flaky=0).items()), "Browser failure/skip/retry")
catalog = json.loads(text(ROOT / "docs/sprints/evidence/final-coverage/staging-results.json"))
for section, cases, fields in [
    ("application", "applicationCases", ("file", "title")),
    ("browser", "browserCases", ("file", "title", "project")),
]:
    identities = [tuple(case[field] for field in fields) for case in catalog[cases]]
    require(len(identities) == len(set(identities)), "Duplicate accepted case identity")
    expected = digest(json.dumps(sorted(identities), ensure_ascii=False))
    require(d[section]["fullCaseIdentitySha256"] == expected, "Case identity fingerprint differs: " + section)
require(d["sourceFileSha256"] == catalog["sourceFileSha256"], "Execution input inventory differs from accepted catalog")
require(text(ROOT / "docs/sprints/evidence/final-coverage/staging-results.json") == git("show", BASE + ":docs/sprints/evidence/final-coverage/staging-results.json"), "Accepted case catalog altered")
require(d["hostCapture"]["domainDigest"] == d["hostPersistence"]["domainDigest"], "Host persistence digest differs")
require(d["hostCapture"]["counts"] == d["hostPersistence"]["counts"] == dict(users=4, events=4, registrations=1, schema_migrations=4), "Host counts")
require(d["actualRestart"]["oldPid"] != d["actualRestart"]["newPid"], "No actual process replacement recorded")
require(d["hostPersistence"]["existingSessionAndRolesPreserved"] and d["hostPersistence"]["domainRowsLedgerPasswordHashesUnchanged"], "Persistence scope incomplete")
require(len(d["initialAttempts"]) == 3 and d["initialAttempts"][0]["result"] == "FAIL" and d["initialAttempts"][1]["result"] == "FAIL", "Initial failures hidden")
require(d["secureBootstrap"]["result"] == "PASS" and d["secureBootstrap"]["separateClusterStopped"], "Direct secure bootstrap unverified")
require(len(d["limits"]) >= 5 and "NOT VERIFIED" in " ".join(d["limits"]), "Missing limitation")
for name, sha in d["localLogSha256"].items():
    require("/" not in name and "\\" not in name and re.fullmatch("[a-f0-9]{64}", sha), "Invalid local log receipt")
require(len(d["sourceFileSha256"]) == 113, "Execution input inventory")
for path, expected in d["sourceFileSha256"].items():
    require((ROOT / path).is_file(), "Missing product input " + path)
    require(digest(text(ROOT / path)) == expected, "Changed product input " + path)
    require(digest(git("show", BASE + ":" + path)) == expected, "Incorrect immutable input hash " + path)
changed = git("diff", BASE, "--name-only").splitlines() + git("ls-files", "--others", "--exclude-standard").splitlines()
require(all(p == "README.md" or p.startswith("docs/") for p in changed), "Outside documentation scope")
for path in ["docs/sprint-1.md", "docs/sprints/sprint-2.md", "docs/sprints/sprint-3.md", "docs/features/F-05A-registration-lifecycle.md", "docs/features/F-05B-event-capacity.md", "docs/features/F-06-attendance.md", "docs/sprints/final-coverage-results.md", "docs/sprints/final-coverage-acceptance.md", "docs/sprints/final-coverage-cases.md"]:
    require(text(ROOT / path) == git("show", BASE + ":" + path), "Historical/accepted matrix altered " + path)
marker = "## Historical Sprint 1 / cloud records"
require(text(ROOT / "README.md").split(marker, 1)[1] == git("show", BASE + ":README.md").split(marker, 1)[1], "README history changed")
guide = ROOT / "docs/sprints/final-reproduction-guide.md"
review = ROOT / "docs/sprints/final-reproduction-review.md"
example_audit = json.loads(text(HERE / "guide-example-audit.json"))
require(example_audit == dict(
    result="PASS", environmentEntries=8, exactGuideExample=True,
    rejectsLiteralBackslashSeparator=True, exactComposeExample=True,
    rejectsMissingComposeNodeEnv=True, rejectsPasswordArgument=True,
    composeCallsMocked=1, realChildProcesses=0, realFilesWritten=0,
    guideSha256=digest(text(guide)),
    checkerSha256=digest(text(HERE / "check_guide_examples.mjs"))), "Guide example audit/source binding differs")
for i in range(1, 7):
    require(f"REP-{i:02}" in text(review), "Missing reviewer criterion")
for phrase in ["--env-file=.env", "node_modules/vitest/vitest.mjs", "node_modules/@playwright/test/cli.js", "--auth=scram-sha-256", "NOT VERIFIED", "TEST_DATABASE_URL", "without `-v`", "disabled_manually", "#9 remains open"]:
    require(phrase in text(guide), "Missing prerequisite/limit " + phrase)
references = 0
for path in [guide, review, ROOT / "README.md", ROOT / "docs/sprints/final-product-baseline.md"]:
    for target in re.findall(r"\]\(([^)]+)\)", text(path)):
        if re.match("[a-z]+://", target):
            continue
        filename, _, fragment = unquote(target).partition("#")
        resolved = (path.parent / filename).resolve() if filename else path
        require(resolved.is_relative_to(ROOT) and resolved.exists(), "Missing/foreign local reference " + target)
        if fragment and resolved.suffix == ".md":
            require(fragment in anchors(text(resolved)), "Missing anchor " + target)
        references += 1
subprocess.run(["git", "diff", BASE, "--check"], cwd=ROOT, check=True)
print(json.dumps(dict(result="PASS", testedProductCommit=BASE, criteria=6, steps=12,
                     executionInputHashes=113, applicationPassed=370, browserPassed=46,
                     caseIdentityFingerprintsVerified=2,
                     guideExamplesVerified=2,
                     localReferences=references, hostInstallRepeatRestart="PASS",
                     containerAuthenticatedRepeatRestart="NOT_VERIFIED",
                     historicalMatrixPreserved=True, finalAssessedVersionAcceptance="INCOMPLETE"), indent=2))
