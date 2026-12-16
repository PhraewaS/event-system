# Final delivery report / PR7

Refs #125; target sprint3-staging. Editable PartsA-E, complete source appendices, user-confirmed Thai roster and selected original UAT images are compiled into final-delivery-report.pdf. The PDF is a **review draft; submission readiness INCOMPLETE**. PartE remains PENDING_PR8; current GCP/restart/Compose/final human-signoff limitations are disclosed. #9/#118 stay OPEN.

## Read

Open [PDF](final-delivery-report.pdf), [editable HTML](final-delivery-report.html) or report.md/part-a.md through part-e.md. page-map.json records actual rendered PDF pages. report-packet.json binds22 complete required engineering documents to immutable staging d5d153b, the assessed tag/main d3911aa, original selected figure hashes and the supplied roster. Exact Thai names are retained in the original roster image; IDs/accounts are also readable text. No names were guessed from an uncertain transcription.

Complete appendices are embedded, including all requirements/design/feature contracts/AC/STS, approved quota change, full results/AC bridge/416-case catalog, setup/QA/UAT/release sources, original independent report/acceptance, selected actual reviews from2sprints and authentic CI stdout/test excerpts. Historical statuses keep their original capture/version; the report's current synopsis distinguishes them from final results.

## Rebuild without running the product

Use Node24, Python3.11+ with pypdf6.21.4 (or the bundled runtime), external marked17.0.5 and playwright1.62.1 tool packages, and an installed Chromium. Tool packages belong in a temporary folder, not the application dependencies. No Docker/DB/GCP/private .env/login journey is needed. The renderer creates a separate headless context with JavaScript disabled and **all network requests aborted**; figures are embedded from checked local bytes.

Install only report tools if absent (example PowerShell; do not commit the tools folder):

```powershell
$reportTools = Join-Path $env:TEMP 'gather-report-tools'
npm install --prefix $reportTools --no-package-lock marked@17.0.5 playwright@1.62.1
$reportPyDir = Join-Path $env:TEMP 'gather-report-python'
py -3 -m venv $reportPyDir
$reportPython = Join-Path $reportPyDir 'Scripts/python.exe'
& $reportPython -m pip install pypdf==6.21.4
# Install the Playwright Chromium version if no suitable existing executable is available.
npx --prefix $reportTools playwright install chromium
$env:REPORT_ROOT = (Get-Location).Path
# Optional: set REPORT_CHROMIUM to an existing Chromium executable; otherwise Playwright uses its installed browser.
node docs/final-delivery/render_report.mjs --tool-modules (Join-Path $reportTools 'node_modules') --page-map
```

For pagination after content changes: run the renderer once, run `index_pages.py --record`, render again with --page-map, then run `index_pages.py` without --record to require stability. Repeat until stable. Do not guess page numbers. The published map corresponds to the checked PDF; a failed audit must be resolved, not bypassed. Rendering and page extraction commands can use the bundled tools instead of installing anything.

```powershell
& $reportPython docs/final-delivery/index_pages.py --record
node docs/final-delivery/render_report.mjs --tool-modules (Join-Path $reportTools 'node_modules') --page-map
& $reportPython docs/final-delivery/index_pages.py
# Inspect the rendered pages before recording the intentional rebuild's verified bytes.
& $reportPython docs/final-delivery/check_report.py --self-test --record
```

To verify the unchanged packaged report, do not render or rewrite receipts; run:

```powershell
& $reportPython docs/final-delivery/check_report.py --self-test
```

This offline check verifies source hashes, complete document inventory, actual416case titles/23requirements/66ACs in PDF,113 unchanged runtime/test inputs, source test excerpts, roster/figure hashes, internal page markers/map, PDF bookmarks/links, limitations and17negative controls (including theme source/title and C2 representative/row binding). Saved build receipts bind current source inputs/PDF/HTML. For an intentional rebuild, use --record only after visual page review and source/audit success; it records the newly verified bytes, not a new execution of historical tests.

The PDF's creation timestamp/byte hash may differ across browser/platform rebuilds; source manifests and substantive content must match. This is not bit-for-bit binary reproducibility. Reviewer should inspect front matter, all source/traceability content, original/attributed evidence boundaries, PartE pending status, page navigation and current CI separately.

## Acceptance boundary

PR7 compiles a self-contained review report; it does not accept missing final deployed behavior, publish a video, make a course submission, or authorize main merge/deploy. User-supplied roster is included for the required team identity; the standard theme title is Event Registration and Attendance System, sourced to Group Work Specifications v1 p.5 item3 (theme-source.json records original PDF/archive hashes). No separate team-allocation confirmation is inferred. Confirm final contribution statements with both students. The independent human review/teammate integration/post-merge gate in #125 remains pending. Keep #9/#118 open; no automatic-closing keyword.

## Author re-review: rendered PDF checks

The re-review reproduced three false passes in memory: a wrong displayed TOC page, a false COMPLETE video label and a false COMPLETE submission label while the JSON retained pending limits. The checker now binds each of31 TOC rows to its actual page, verifies all37 named PDF destinations against the page map and existing internal links, and checks pending/incomplete status in the actual cover/PartE PDF sections. Four additional controls (including a wrong named destination) bring the total to12. The original PDF content/hash, historical source and product results remain unchanged. Rebuild instructions now explicitly record the intentionally rebuilt PDF after semantic/visual checks; ordinary verification checks the unchanged package without re-rendering. This prevents an expected creation-metadata/hash difference from being mistaken for a failed unchanged-artifact verification.

## Response to content review6311530087

The cover uses the standard theme title from Group Work Specifications v1 p.5 item3, with original PDF/archive hashes in theme-source.json; no team-allocation confirmation is inferred. Part C2 now contains23 requirement rows with inclusive AC ranges, representative actual passing case IDs/files and a shared main/staging result/version key. Full23requirements/66AC/416cases and all22source documents remain embedded unchanged in APP-14/15/16 and the other appendices. The checker rejects a wrong theme/source page, missing summary row, unmapped representative and missing rendered C2 row. The original12 controls remain; the current total is17. A scoped F-06 acceptance link updates the current synopsis only; report acceptance/final operations/video/contribution sign-off remain separate.
