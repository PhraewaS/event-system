# Rebuild the current review report

The unchanged211-page baseline is extracted from the ZIP at immutable Git commit62917bfe2dc5ec143c5932818e576ced505d7eb6, then the11changed/new pages are replaced/appended. No private/local original attachment is required. recipe.json records the exact baseline member/hash. The original specification/UAT bodies remain unchanged and dated.

Default rebuild uses the checked changed-pages.pdf; changed-pages.html is the editable source for those11pages. The report's original complete engineering sources remain in docs/final-delivery and the pinned baseline. No product/network/DB/Cloud execution occurs. Full Git history is required.

Python packages: pypdf,reportlab,pdfplumber,pypdfium2,Pillow (the preparer's exact versions are recorded in dependencies.json). With the PDF tools available:

```powershell
python docs/final-demo/finalization-20261216/report-source/rebuild_report.py --output tmp/r8-rebuild
```

To intentionally edit the changed pages, edit changed-pages.html, render with a Node24/Playwright tool installation and installedChromium, then rebuild using the individually rendered pages:

```powershell
node docs/final-demo/finalization-20261216/report-source/render_changed_pages.cjs C:/path/to/tool/node_modules tmp/r8-changed
python docs/final-demo/finalization-20261216/report-source/rebuild_report.py --output tmp/r8-rebuild --rendered-dir tmp/r8-changed
```

Inspect the rendered pages before recording a new target PDF hash. PDF metadata/binary hash may vary by library/runtime; content/page count/version boundaries/link targets must match. Rebuilding a PDF does not create a new human sign-off or test execution. Rebuilt outputs stay in the chosen temporary folder and do not replace the reviewed target silently.
