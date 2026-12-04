"""Read-only, standard-library audit of PR #111 documentation.

Run from any directory:
  python docs/sprints/evidence/final-baseline-audit/check_baseline.py

This checks documentation structure and local paths, not runtime behavior,
external websites, independent UAT or final product acceptance.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[4]
BASE = "a34e2a0a5b50c9ade7e6b8ed86e6eb66a7b3a181"
OVERLAYS = [
    "docs/sprint-1.md", "docs/sprints/sprint-2.md",
    "docs/sprints/sprint-3.md", "docs/labs/lab-07/README.md",
    "docs/features/F-05A-registration-lifecycle.md",
    "docs/features/F-05B-event-capacity.md", "docs/features/F-06-attendance.md",
]
BASELINE = "docs/sprints/final-product-baseline.md"
REVIEW = "docs/sprints/final-baseline-review.md"


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def git(*args):
    return subprocess.check_output(
        ["git", *args], cwd=ROOT, stderr=subprocess.PIPE
    ).decode("utf-8").replace("\r\n", "\n")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").replace("\r\n", "\n")


def anchors(text):
    found, used = set(), {}
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = used.get(slug, 0)
        used[slug] = count + 1
        found.add(slug if count == 0 else slug + "-" + str(count))
    return found


baseline = read(BASELINE)
for prefix, maximum in [("FR", 7), ("BR", 11), ("NFR", 5)]:
    for number in range(1, maximum + 1):
        key = prefix + "-" + str(number).zfill(2)
        require(re.search(r"\b" + key + r"\b", baseline), "Missing " + key)
for feature in ["F-01", "F-02", "F-03", "F-04", "F-05A", "F-05B", "F-06"]:
    require(feature in baseline, "Missing feature " + feature)

sources = [(BASELINE, baseline), (REVIEW, read(REVIEW))]
for path in OVERLAYS:
    original = git("show", BASE + ":" + path)
    current = read(path)
    old_title, old_body = original.split("\n", 1)
    new_title, new_body = current.split("\n", 1)
    require(old_title == new_title, "Changed historical title: " + path)
    require(new_body.startswith("\n> **Current"), "Missing status overlay: " + path)
    require(new_body.split("\n", 2)[2] == old_body,
            "Changed historical body: " + path)
    sources.append((path, new_body.split("\n", 2)[1]))

marker = "## Historical Sprint 1 / cloud records"
old_readme = git("show", BASE + ":README.md")
current_readme = read("README.md")
require(current_readme.count(marker) == 1, "README historical marker")
old_tail = old_readme.split(marker, 1)[1].lstrip()
new_tail = current_readme.split(marker, 1)[1].lstrip().split("\n\n", 1)[1]
require(old_tail == new_tail, "Changed README historical body")
sources.append(("README.md", current_readme.split(marker, 1)[0]))

link_count = 0
for path, text in sources:
    source = ROOT / path
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if re.match(r"[a-z]+://", target):
            continue  # External evidence requires the separate source review.
        filename, _, fragment = unquote(target).partition("#")
        resolved = (source.parent / filename).resolve() if filename else source
        require(resolved.is_relative_to(ROOT), "Reference escapes repo: " + target)
        require(resolved.exists(), path + ": missing " + target)
        if fragment and resolved.suffix == ".md":
            require(fragment in anchors(resolved.read_text(encoding="utf-8")),
                    path + ": missing anchor " + target)
        link_count += 1

changed = (git("diff", BASE, "--name-only").splitlines()
           + git("ls-files", "--others", "--exclude-standard").splitlines())
require(all(path == "README.md" or path.startswith("docs/") for path in changed),
        "Change outside documentation scope")
subprocess.run(["git", "diff", BASE, "--check"], cwd=ROOT, check=True)
hashes = {path: hashlib.sha256(read(path).encode("utf-8")).hexdigest()
          for path in sorted({path for path, _ in sources})}
print(json.dumps({
    "result": "PASS", "baseSha": BASE,
    "method": "static documentation/path/history inspection",
    "stableRequirementIdsPresent": 23, "historicalBodiesPreserved": 8,
    "relativeLinksAndAnchorsChecked": link_count,
    "documentationScopeOnly": True,
    "hashNormalization": "UTF-8 text with LF newlines",
    "sourceFileSha256": hashes,
    "limits": ["External URLs and source assertions need human/source review",
               "No runtime tests, independent UAT or final acceptance inferred"],
}, indent=2))
