# DEHA source

Readable source for the DEHA game at https://mehmet.akcin.net/games/deha/.
Edit deha.src.html here; never edit games/deha/index.html by hand.

Copyright (c) 2026 Mehmet Akcin. All rights reserved.

## Build and test

    npm install                     # once
    npm run build                   # writes games/deha/index.html
    npm test                        # plays all 20 missions headless (needs python playwright)

The build minifies, encodes the mission data (answers are not readable in
view-source) and pins a Content-Security-Policy to the exact script hash,
so any edit must go through the build or the page will not run.
