# Homepage sections

The homepage is built from the files in this folder. `build.py` joins the
`.html` files in name order into one static page, then makes the Turkish,
Spanish and Portuguese pages from the matching `.py` translation files.

| File | What it holds |
|---|---|
| 01-head | `<head>`: meta tags, structured data |
| 02-style | page CSS (no translations) |
| 03-header | top bar, navigation, language switcher |
| 04-hero | name, headline, the two try-it forms, route strip |
| 05-projects | PQ Ready, Menzil, Derbent, DEHA, the anycast kit, patents, Infrapedia |
| 06-work | EdgeUno, AIB, how I lead |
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
