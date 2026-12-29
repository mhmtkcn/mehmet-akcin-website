# DEHA source

Readable source for the classic DEHA game at https://mehmet.akcin.net/games/deha/classic/.
Edit deha.src.html here to change the classic edition. The separate current playable page at games/deha/index.html is a standalone checked-in HTML file; this legacy build must not overwrite it.

Copyright (c) 2026 Mehmet Akcin. All rights reserved.

## Build and test

    npm install                     # once
    npm run build                   # writes games/deha/classic/index.html
    npm test                        # plays all 20 missions headless (needs python playwright)

The build minifies, encodes the mission data (answers are not readable in
view-source) and pins a Content-Security-Policy to the exact script hash,
so any edit must go through the build or the page will not run.
