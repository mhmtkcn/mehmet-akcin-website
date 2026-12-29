# Mehmet Akcin — personal website

Static HTML, CSS and JavaScript generated from the source templates and
articles in this repository. English, Turkish, Spanish and Portuguese
share the same generator. The published files are committed for GitHub
Pages; edit the sources rather than generated pages.

> **Before production use.** Use the software in this repository at your own
> risk. We recommend testing each release in a staging environment that
> mirrors production. In particular, validate the build and review what data
> each tool sends to external services. See the [Bekchi
> license](bekchi/License.txt) for terms specific to Bekchi.

## Build

Use Python 3.12 and install the image-generation dependency:

```sh
python3 -m pip install -r requirements-build.txt
python3 build.py
```

Homepage source: [src/home](src/home/README.md). Article source:
`content/posts/<id>/meta.json` and the four language files. The @kcin
favicon set, web manifest and default share card live in `src/brand` and
are copied to the site root on build; the header wordmark is in
`assets/brand`. Privacy pages
are retained as published unless the site owner supplies
`SITE_CONTACT_EMAIL` at build time.

For repeatable builds from the same checkout, set the standard build epoch:

```sh
SOURCE_DATE_EPOCH="$(git show -s --format=%ct HEAD)" python3 build.py
```

Use the same Python/Pillow versions, Git history and font installation
for identical output; the Open Graph image generator prefers Inter
fonts at `/usr/share/fonts/opentype/inter/` and has a fallback.
Without the epoch, the generator retains the current UTC build time.

## Project dates

`content/project-dates.json` stores reviewed dates for each homepage project.
Use the actual announcement date when known; otherwise use GitHub's repository
creation date, labeled as such (not an inferred public release date).
The update date is the latest reviewed substantive source or release change,
not the site's build time. Dates use UTC. Update this file when publishing a
project or shipping a meaningful change, then rebuild the four homepages.
Article publication and revision dates continue to come from each post's
metadata. The build deliberately does not call external APIs.

## Public upstream contributions

`content/upstream.json` is a public-only snapshot of open and merged pull requests in repositories outside `mhmtkcn`. The site is built offline from this data. The scheduled refresh runs at 13:15 UTC daily, fetches the complete public search results, rebuilds and tests only when the snapshot changes, then commits the generated pages and requests a GitHub Pages build. A manually dispatched run requests a build even if the contribution data has not changed. For a manual refresh, run `python scripts/refresh_upstream.py` and `python build.py`. Reviewed descriptions stay localized; newly merged changes use their actual public PR titles until a translated description is added. Open proposals, including drafts, are never counted as accepted fixes.

## Audience measurement

The homepage and blog load `assets/analytics.js` on mehmet.akcin.net only.
It sends page views to GoatCounter's public `/count` endpoint as an image
request from first-party code (no third-party script, no cookies), does not run
at all when the browser sends Do Not Track or Global Privacy Control, and does
not collect game visits.
No credentials belong in this repo.

## Security and machine-readable copies

GitHub Pages cannot send response headers, so `build.py` writes a per-page
Content-Security-Policy `<meta>` tag at the end of every build. Inline scripts
are allowed only by their exact SHA-256 hash, so a page that changes gets a new
policy automatically. To add a new third-party host, add it to `csp_for()`.
The Chrome check in CI loads every page and fails on any policy violation.

Every blog post is also published as Markdown at `<post URL>index.md` and linked
from the page with `rel="alternate" type="text/markdown"`, for AI assistants and
readers who prefer plain text. Each language also has its own `llms.txt`
and `llms-full.txt` under the language prefix (English at the root).
Project descriptions, limitations, dates, FAQs and links in these files
are generated from `content/projects.json` and `content/project-dates.json`,
not a parallel manually maintained list.

The five localized technical topic hubs and their directory live under
`/topics/` (or the language prefix) and draw from the articles and
tools already maintained on the site. Edit `content/topics.py` to curate
them. Search titles and descriptions have editorial limits of 65 and 160
characters respectively; authors should write complete descriptions
instead of relying on automated truncation. These are editorial limits,
not guaranteed search-result display lengths.

Bekchi is retired. Its old public installer and signed update manifest
are no longer published from the current branch. The historical route
redirects to DeviceHawk’s private-preview information. This does not
rewrite repository history or revoke copies that were downloaded earlier.

## Verification

```sh
python3 -m unittest discover -s tests -v
```

Tests rebuild the website in an isolated temporary directory, using a
synthetic privacy contact. They verify canonical URLs, reciprocal
language links, RSS and sitemap XML, and deterministic output with a
fixed build epoch. CI also checks the repository's full static build.
No deployment occurs as part of this validation workflow.

## Standards context

| Area | Reference |
|---|---|
| Canonical and alternate URL syntax | [RFC 3986](https://www.rfc-editor.org/info/rfc3986) |
| Language tags | [RFC 5646](https://www.rfc-editor.org/info/rfc5646) (BCP 47) |
| Robots exclusion | [RFC 9309](https://www.rfc-editor.org/info/rfc9309) |
| RSS self-link extension | [RFC 4287](https://www.rfc-editor.org/info/rfc4287) (Atom link element) |

The site uses RSS 2.0 rather than an Atom feed. These references describe
specific formats and conventions, not certification of the site.

## Blog editorial guidelines

Publish every article in English, Turkish, Colombian Spanish and Brazilian Portuguese. Translate the idea, not individual words: preserve the context, voice, technical meaning, facts, units, caveats and sources while making each language read naturally. Prefer clear, conversational language. Use relevant diagrams, comparisons, timelines or accessible interactive controls where they help the reader. Keep figures and labels available as ordinary HTML text so they can be understood without JavaScript. Never present third-party benchmarks as personal measurements.

Add localized visuals in `content/post_visuals.json`, then rebuild and run the offline tests. Preserve the original publication date; change `updated` when an article is substantively revised.
