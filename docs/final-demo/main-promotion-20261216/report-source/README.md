# Current promotion report source / offline rebuild

The baseline is the immutable reviewed212-pagePDF from actualstaging4bd6b63; recipe.json binds its exactGitpath/hash. Twelvechanged/new pages are replaced/appended, leaving201otherpage texts unchanged. Changed-pages.html is editable; changed-pages.pdf stores the checked renders with embeddedThai fonts. Source/fullspec/UAT bodies retain their original dates.

Use fullGit history and the PDF packages/versions in dependencies.json. No product/network/Cloud/DB execution occurs. From the repo root:

```powershell
python docs/final-demo/main-promotion-20261216/report-source/rebuild_report.py --output tmp/promotion-report-rebuild
```

To intentionally edit pages, use the HTML source and an installedPlaywright/Chromium toolchain (Node24) plus the originalWindowsTahoma/Thai-capable fonts, inspect the results, and supply the individually renderedpages:

```powershell
node docs/final-demo/main-promotion-20261216/report-source/render_changed_pages.cjs C:/path/to/tool/node_modules tmp/promotion-changed
python docs/final-demo/main-promotion-20261216/report-source/rebuild_report.py --output tmp/promotion-report-rebuild --rendered-dir tmp/promotion-changed
```

Do not silently replace the reviewed PDF or relabel a rebuild as newhuman/testexecution. Metadata/library/runtime/font differences may affect binarybytes; verify content/pagecount/links and inspect changed pages before recording a newtargethash. Mainpromotion/actualmainCI remain separatefuturegates until they occur.
