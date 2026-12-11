# Final delivery report / PR7

Refs #125; target sprint3-staging. Editable PartsA-E, complete source appendices, user-confirmed Thai roster and selected original UAT images are compiled into final-delivery-report.pdf. The PDF is a **review draft; submission readiness INCOMPLETE**. PartE remains PENDING_PR8; current GCP/restart/Compose/official-theme/final human-signoff limitations are disclosed. #9/#118 stay OPEN.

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
& $reportPython docs/final-delivery/check_report.py --self-test
```

This offline check verifies source hashes, complete document inventory, actual416case titles/23requirements/66ACs in PDF,113 unchanged runtime/test inputs, source test excerpts, roster/figure hashes, internal page markers/map, PDF bookmarks/links, limitations and8negative controls. Saved build receipts bind current source inputs/PDF/HTML. For an intentional rebuild, use --record only after visual page review and source/audit success; it records the newly verified bytes, not a new execution of historical tests.

The PDF's creation timestamp/byte hash may differ across browser/platform rebuilds; source manifests and substantive content must match. This is not bit-for-bit binary reproducibility. Reviewer should inspect front matter, all source/traceability content, original/attributed evidence boundaries, PartE pending status, page navigation and current CI separately.

## Acceptance boundary

PR7 compiles a self-contained review report; it does not accept missing final deployed behavior, publish a video, make a course submission, or authorize main merge/deploy. User-supplied roster is included for the required team identity; confirm official assigned-theme wording and final contribution statements with both students. The independent human review/teammate integration/post-merge gate in #125 remains pending. Keep #9/#118 open; no automatic-closing keyword.
