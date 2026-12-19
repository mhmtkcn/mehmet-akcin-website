# Homepage sections

The homepage is built from the files in this folder. `build.py` joins the
`.html` files in name order into one static page, then makes the Turkish,
Spanish and Portuguese pages from the matching `.py` translation files.

| File | What it holds |
|---|---|
| 01-head | `<head>`: meta tags, structured data |
| 02-style | page CSS (no translations) |
| 03-header | top bar, navigation, language switcher |
| 04-hero | name, headline and key facts |
| 04-story | Why I built EdgeUno and how I lead |
| 04-tools | Live tools, packet guide and latest writing |
| 04-visit | Speaking and teaching invitations |
| 05-projects | Patent records and homepage summary |
| 05-upstream | Merged contributions to other projects, linked to the original pull requests |
| 06-work | AIB advisory work |
| 07-path | career |
| 08-about | bio, education, life |
| 09-contact | contact cards and links |
| 10-footer | footer and quick-navigation box |
| 11-script | page JavaScript |

To change a section, edit its `.html` file. If you add or change English text,
add or update the row in that section's `.py` file:

    ('English text exactly as in the .html',
     'Türkçe',
     'Español (Colombia)',
     'Português (Brasil)'),

Translations should read naturally in each language, not word for word.
The build stops if a row's English text is not in its section.

`%%WRITING%%` (latest posts) and the other `%%...%%` markers are filled in by `build.py`.

## Tools

The tools section is generated. Every tool lives in `content/projects.json`
(name, tagline, the meaning of its name, description, post-quantum status,
install command and links, each in all four languages), with its dates in
`content/project-dates.json`. One entry produces the card on
`/tools/` and the tool's own page at `/tools/<slug>/` in every language. The three interactive features are in `04-tools.html`. Other tools appear in the expandable guide.

## Community contributions

Review [merged pull requests outside my account](https://github.com/search?q=is%3Apr+is%3Amerged+author%3Amhmtkcn+-user%3Amhmtkcn&type=pullrequests). Confirm each merge in the public upstream repository before adding it to the relevant project in `05-upstream.html`. Translate the summary in `05-upstream.py` and rebuild. The homepage list is curated and makes no live GitHub requests.
