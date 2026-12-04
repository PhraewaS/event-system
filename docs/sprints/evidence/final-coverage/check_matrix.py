"""Read-only PR2 evidence/traceability audit. Python3.9+ and Git, no network/DB.

Optional original evidence reconciliation:
  --ci-log /path/to/gh-run-log --artifact-dir /path/to/lab5-ci-evidence
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
BASE = "fe014650a26a615640b6798aa3505b093e7e5ad8"
MATRIX = ROOT / "docs/sprints/final-coverage-results.md"
CATALOG = ROOT / "docs/sprints/final-coverage-cases.md"


def require(ok, message):
    if not ok:
        raise SystemExit("FAIL: " + message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def normalized(path):
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def anchors(text):
    used, result = {}, set(re.findall(r'<a id="([^"]+)"', text))
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        n = used.get(slug, 0)
        result.add(slug if n == 0 else slug + "-" + str(n))
        used[slug] = n + 1
    return result


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--ci-log", type=Path)
parser.add_argument("--artifact-dir", type=Path)
parser.add_argument("--snapshot", type=Path, default=HERE / "staging-results.json",
                    help="Audit a supplied derivative snapshot against the same immutable source")
args = parser.parse_args()
require(bool(args.ci_log) == bool(args.artifact_dir), "Supply both original-evidence paths")
data = json.loads(normalized(args.snapshot))
require(data["testedCommit"] == BASE, "Recorded tested source changed")
require(data["testedTree"] == git("rev-parse", BASE + "^{tree}").strip(), "Tested tree mismatch")
require(data["event"] == "push" and data["branch"] == "sprint3-staging", "Wrong CI event/base")
require(data["runId"] == 47316993379 and data["runAttempt"] == 1, "Wrong recorded run/attempt")
require(data["runUrl"] == "https://github.com/PhraewaS/event-system/actions/runs/47316993379", "Run URL mismatch")
require(data["artifactUrl"] == data["runUrl"] + "/artifacts/15831477639", "Artifact URL mismatch")
run = json.loads(normalized(HERE / "staging-run.json"))
require(run == dict(id=data["runId"], run_attempt=data["runAttempt"], event=data["event"],
                    head_sha=BASE, head_branch=data["branch"], status="completed",
                    conclusion="success", html_url=data["runUrl"]), "Original run identity mismatch")
require(data["checks"] == {"test-and-docker": "SUCCESS", "build-and-test": "SUCCESS"}, "Failed checks")
require(data["counts"] == dict(python=130, application=370, applicationFiles=26, browser=46), "Counts mismatch")
require(sum(data["pythonUnittestGroups"]) == 130, "Python groups mismatch")
app, browser = data["applicationCases"], data["browserCases"]
require(len(app) == 370 and len(browser) == 46, "Case counts mismatch")
require(len({c["file"] for c in app}) == 26, "Application file count")
require(len({(c["file"], c["title"]) for c in app}) == 370, "Duplicate application identity")
require(len({(c["file"], c["title"], c["project"]) for c in browser}) == 46, "Duplicate browser identity")
require(collections.Counter(c["project"] for c in browser) == dict(desktop=23, mobile=23), "Projects not 23+23")
for case in browser:
    require(case["attempts"] == 1, "Unexpected browser retry")
    require(case["sourceLine"] > 0, "Missing source line")
    source = normalized(ROOT / case["file"]).splitlines()
    line = source[case["sourceLine"] - 1]
    template = re.search(r"test\(`([^`]+)`", line)
    # Parameter-expanded names are reconciled exactly against original JSON
    # below; here compare their literal template segments at the recorded line.
    template_match = template and re.fullmatch(".*?".join(re.escape(part) for part in re.split(r"\$\{[^}]+\}", template[1])), case["title"])
    require(case["title"] in line or template_match, "Browser identity differs from source: " + case["key"])
for key, expected in dict(expected=46, skipped=0, unexpected=0, flaky=0).items():
    require(data["browserStats"][key] == expected, "Browser stats " + key)
cases = app + browser
by_key = {c["key"]: c for c in cases}
require(len(by_key) == 416, "Duplicate catalog keys")
require([c["key"] for c in app] == [f"APP-{i:03}" for i in range(1, 371)], "Application key order")
require([c["key"] for c in browser] == [f"UI-{i:03}" for i in range(1, 47)], "Browser key order")
expected_ids = {f"{p}-{i:02}" for p, n in [("FR", 7), ("BR", 11), ("NFR", 5)] for i in range(1, n + 1)}
requirements = data["requirements"]
require(len(requirements) == 23 and {r["id"] for r in requirements} == expected_ids, "Requirement completeness")
gaps = {g["id"] for g in data["gaps"]}
require(gaps == {f"G{i:02}" for i in range(1, 8)}, "Gap register")
for gap in data["gaps"]:
    require(gap["status"] in ["INCOMPLETE", "NOT_VERIFIED"], "Unsupported gap PASS")
    require(all(gap[k] for k in ["missing", "proposedOwner", "nextAction"]), "Unspecified gap action")
mapping_count = 0
for row in requirements:
    require(row["automatedResult"] == "PASS_FOR_LISTED_CASES" and row["finalAssessment"] == "INCOMPLETE", "Final acceptance overclaim")
    require(row["cases"] and len(row["cases"]) == len(set(row["cases"])), "Empty/duplicate row cases")
    require(all(k in by_key for k in row["cases"]), "Unresolved case")
    require(row["remainingGaps"] and set(row["remainingGaps"]) <= gaps, "Unresolved gap")
    require(all(row[k] for k in ["statement", "preconditions", "expected", "acceptanceCriteria", "contracts"]), "Missing row field")
    texts = []
    for path in row["contracts"]:
        require((ROOT / path).is_file(), "Missing contract " + path)
        texts.append(normalized(ROOT / path))
    for ac in row["acceptanceCriteria"]:
        require(any(re.search(r"(?<![\w-])" + re.escape(ac) + r"(?![\w-])", text) for text in texts), row["id"] + " missing exact AC " + ac)
    mapping_count += len(row["cases"])
for case in cases:
    require(case["result"] == "PASS" and case["actual"] and case["expectedBasis"], "Unverified case")
    require(case["file"] in data["sourceFileSha256"], "Missing case source hash")
    require(case["requirements"] == [r["id"] for r in requirements if case["key"] in r["cases"]], "Reverse mapping mismatch")
    require(case["requirements"], "Unallocated automated support case")

bridge = data["acceptanceMappings"]
declared_acs = {ac for row in requirements for ac in row["acceptanceCriteria"]}
require(len(bridge) == 66 and {ac["id"] for ac in bridge} == declared_acs, "AC bridge completeness")
for ac in bridge:
    require(ac["requirements"] == [row["id"] for row in requirements if ac["id"] in row["acceptanceCriteria"]], "AC requirement mismatch")
    require(ac["contracts"] and ac["expected"] and ac["actual"] and set(ac["gaps"]) <= gaps, "AC detail incomplete")
    for path in ac["contracts"]:
        require(re.search(r"(?<![\w-])" + re.escape(ac["id"]) + r"(?![\w-])", normalized(ROOT / path)), "AC contract identity mismatch")
    require(len(ac["cases"]) == len(set(ac["cases"])) and set(ac["cases"]) <= by_key.keys(), "AC unresolved case")
    if ac["id"] == "AC-L7-Q14":
        require(ac["status"] == "PROCESS_EVIDENCE_PENDING" and not ac["cases"] and "G07" in ac["gaps"], "Process AC mislabeled as automated PASS")
    else:
        require(ac["status"] == "AUTOMATED_SUBSET_PASS" and ac["cases"], "AC automated subset absent")
by_ac = {ac["id"]: ac for ac in bridge}
# Reviewer-found omissions: these exact source-bound cases directly support
# the named UI/bootstrap outcomes. Do not allow a selector rewrite to drop them.
required_support = {
    "AC-VER-02": {"APP-017", "APP-021", "UI-023", "UI-025"},
    "AC-VER-03": {"UI-024", "UI-026"},
    "AC-12-08": {"APP-249", "APP-250", "UI-037", "UI-038", "UI-043", "UI-044"},
    "AC-12-06": {"APP-251", "APP-252", "APP-253"},
    "AC-12-07": {"UI-023", "UI-024", "UI-025", "UI-026"},
    "AC-L7-Q12": {"APP-254", "APP-255", "APP-256", "APP-257"},
    "AC-08": {"UI-023", "UI-025"},
    "AC-L7-Q04": {"APP-357", "APP-358"},
    "AC-L7-Q07": {"APP-359"},
    "S2-A-04": {"APP-368"},
    "S2-B-01": {"APP-366"},
    "S2-B-05": {"APP-367"},
}
for ac, keys in required_support.items():
    require(keys <= set(by_ac[ac]["cases"]), "Direct AC outcome support missing: " + ac)
for case in cases:
    require(case["acceptanceCriteria"] == [ac["id"] for ac in bridge if case["key"] in ac["cases"]], "Reverse AC mapping mismatch")

# Check every recorded execution input both against immutable Git and current
# checkout. A runtime change must get new evidence rather than inherit old PASS.
for path, expected_hash in data["sourceFileSha256"].items():
    require(digest(git("show", BASE + ":" + path).replace("\r\n", "\n")) == expected_hash, "Recorded hash mismatch " + path)
    require((ROOT / path).is_file(), "Missing input " + path)
    require(digest(normalized(ROOT / path)) == expected_hash, "Execution input changed " + path)
changed = git("diff", BASE, "--name-only").splitlines() + git("ls-files", "--others", "--exclude-standard").splitlines()
require(all(p == "README.md" or p.startswith("docs/") for p in changed), "Change outside docs scope")
historical = ["docs/sprint-1.md", "docs/sprints/sprint-2.md", "docs/sprints/sprint-3.md", "docs/labs/lab-07/README.md",
              "docs/features/F-05A-registration-lifecycle.md", "docs/features/F-05B-event-capacity.md", "docs/features/F-06-attendance.md"]
for path in historical:
    require(normalized(ROOT / path) == git("show", BASE + ":" + path).replace("\r\n", "\n"), "Historical document changed " + path)
marker = "## Historical Sprint 1 / cloud records"
require(normalized(ROOT / "README.md").split(marker, 1)[1] == git("show", BASE + ":README.md").split(marker, 1)[1].replace("\r\n", "\n"), "README historical tail changed")
matrix_text, catalog_text = normalized(MATRIX), normalized(CATALOG)
require(set(re.findall(r"^### ((?:FR|BR|NFR)-\d{2})$", matrix_text, re.M)) == expected_ids, "Rendered matrix incomplete")


def section(text, heading, marker):
    require(text.count(marker + heading + "\n") == 1, "Duplicate/missing section " + heading)
    return text.split(marker + heading + "\n", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]


def case_links(text):
    pairs = re.findall(r"\[((?:APP|UI)-\d{3})\]\(final-coverage-cases.md#((?:app|ui)-\d{3})\)", text)
    require(all(key.lower() == anchor for key, anchor in pairs), "Case link label/anchor mismatch")
    return [key for key, _ in pairs]


for row in requirements:
    rendered = section(matrix_text, row["id"], "### ")
    require(row["statement"] in rendered and "- Preconditions / actor: " + row["preconditions"] in rendered, "Rendered requirement meaning/actor differs")
    require("- Expected: " + row["expected"] in rendered, "Rendered expected result differs")
    require("- AC: " + ", ".join(row["acceptanceCriteria"]) + "\n" in rendered, "Rendered AC list differs")
    require(all("](../../" + path + ")" in rendered for path in row["contracts"]), "Rendered requirement contract differs")
    require(case_links(rendered) == row["cases"], "Rendered requirement case mapping differs")
    require(re.findall(r"\[(G\d{2})\]\(#g\d{2}\)", rendered) == row["remainingGaps"], "Rendered gaps differ")
    require(f"**PASS_FOR_LISTED_CASES**, {len(row['cases'])} recorded cases" in rendered and "**Final: INCOMPLETE.**" in rendered, "Rendered result/count differs")
for case in cases:
    require(f'<a id="{case["key"].lower()}"></a>' in catalog_text, "Rendered catalog key")
    rendered = catalog_text.split(f'<a id="{case["key"].lower()}"></a>', 1)[1].split('<a id="', 1)[0]
    header = f"**{case['key']} — PASS** · "
    if "project" in case:
        header += f"project `{case['project']}` · attempts1 · "
    require(header + ", ".join(case["requirements"]) + "\n" in rendered, "Rendered catalog mapping/result differs")
    ac_support = ", ".join(case["acceptanceCriteria"]) or "No direct AC assertion allocation; cross-cutting requirement support only."
    require("- AC support: " + ac_support + "\n" in rendered, "Rendered reverse AC mapping differs")
    require(case["title"].replace("|", "\\|") in rendered, "Rendered catalog title")
    require(f"/blob/{BASE}/{case['file']}" in rendered, "Rendered catalog source differs")
    if "sourceLine" in case:
        require(f"#L{case['sourceLine']})" in rendered, "Rendered browser source line differs")
ac_text = normalized(ROOT / "docs/sprints/final-coverage-acceptance.md")
require(set(re.findall(r"^### (\S+)$", ac_text, re.M)) == declared_acs, "Rendered AC bridge incomplete")
for ac in bridge:
    rendered = section(ac_text, ac["id"], "### ")
    require("- Requirements: " + ", ".join(ac["requirements"]) + "\n" in rendered, "Rendered AC requirements differ")
    require("- Expected: " + ac["expected"] + "\n" in rendered and ac["actual"] in rendered, "Rendered AC expected/actual differs")
    require("**" + ac["status"] + "**" in rendered and case_links(rendered) == ac["cases"], "Rendered AC status/cases differ")
    require("- Remaining: " + ", ".join(ac["gaps"]) + "\n" in rendered, "Rendered AC gaps differ")
    require(all("](../../" + path + ")" in rendered for path in ac["contracts"]), "Rendered AC contract differs")
links = 0
for path in [MATRIX, CATALOG, ROOT / "docs/sprints/final-coverage-acceptance.md", ROOT / "README.md", ROOT / "docs/sprints/final-product-baseline.md", ROOT / "docs/sprints/final-coverage-review.md"]:
    for target in re.findall(r"\]\(([^)]+)\)", normalized(path)):
        if re.match(r"[a-z]+://", target):
            continue
        filename, _, fragment = unquote(target).partition("#")
        resolved = (path.parent / filename).resolve() if filename else path
        require(resolved.is_relative_to(ROOT), "Reference escapes repository")
        require(resolved.exists(), "Missing local link " + target)
        if fragment and resolved.suffix == ".md":
            require(fragment in anchors(normalized(resolved)), "Missing anchor " + target)
        links += 1
subprocess.run(["git", "diff", BASE, "--check"], cwd=ROOT, check=True)
original = "NOT_REQUESTED; derivative consistency only"
if args.ci_log:
    log = normalized(args.ci_log)
    log = re.sub(r"\x1b\[[0-9;]*m|\^\[\[[0-9;]*m", "", log)
    require(re.findall(r"Source evidence recorded; commit ([0-9a-f]{40})\.", log) == [BASE], "Original log belongs to another tested source")
    require(re.search(r"Test Files\s+26 passed\s+\(26\)", log) and re.search(r"Tests\s+370 passed\s+\(370\)", log), "Original application summary mismatch")
    require(re.search(r"46 passed \(", log), "Original browser summary mismatch")
    reported = []
    for line in log.splitlines():
        # gh may render step labels as UNKNOWN STEP. Bind to the actual job,
        # then parse only verbose Vitest case records; exact ordered identities,
        # summaries, source marker and original manifest remain mandatory.
        fields = line.split("\t", 2)
        if len(fields) != 3 or fields[0] != "test-and-docker":
            continue
        match = re.search(r"✓\s+(tests/\S+\.test\.ts)\s+>\s+(.+?)\s+\d+(?:\.\d+)?(?:ms|s)\s*$", fields[2])
        if match:
            reported.append((match[1], match[2]))
    require(reported == [(c["file"], c["title"]) for c in app], "Original verbose case mismatch")
    require([int(n) for n in re.findall(r"Ran (\d+) tests in", log)] == data["pythonUnittestGroups"], "Original Python counts mismatch")
    source = json.loads(normalized(args.artifact_dir / "source-manifest.json"))
    require(source["commit"] == BASE, "Original manifest commit")
    require(all(source["sources"][p] == h for p, h in data["sourceFileSha256"].items()), "Original manifest hash mismatch")
    report = json.loads(normalized(args.artifact_dir / "e2e-results.json"))
    require(report["stats"] == data["browserStats"], "Original browser totals mismatch")
    original_cases = []

    def walk(suites):
        for suite in suites:
            for spec in suite.get("specs", []):
                for test in spec["tests"]:
                    require(test["status"] == "expected" and len(test["results"]) == 1 and test["results"][0]["status"] == "passed", "Original browser failure/retry")
                    original_cases.append(("tests/e2e/" + spec["file"].split("/")[-1], spec["title"], test["projectName"], spec["line"]))
            walk(suite.get("suites", []))

    walk(report["suites"])
    require(original_cases == [(c["file"], c["title"], c["project"], c["sourceLine"]) for c in browser], "Original browser identity mismatch")
    original = "PASS: verbose log + original source manifest + browser JSON reconciled"
print(json.dumps(dict(result="PASS", requirements=23, applicationCases=370, applicationFiles=26, browserCases=46,
                     pythonChecks=130, inputHashes=len(data["sourceFileSha256"]), requirementCaseReferences=mapping_count,
                     localLinksAndAnchors=links, preservedHistoricalBodies=8, finalAcceptance="INCOMPLETE",
                     gaps=7, acceptanceCriteria=66, processCriteriaWithoutAutomatedPass=1,
                     acceptanceCaseReferences=sum(len(ac["cases"]) for ac in bridge),
                     casesWithDirectAcSupport=sum(bool(case["acceptanceCriteria"]) for case in cases),
                     renderedMappingConsistency="PASS", runIdentity="PASS",
                     originalEvidenceReconciliation=original), indent=2))
