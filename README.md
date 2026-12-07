# Maria Meireles · Portfolio

Live at **https://mariameireles11.github.io**

## How to change something

Every change you save on GitHub publishes the site again automatically (about 1–2 minutes). Don’t edit the `.html` files directly: they are rebuilt from `_source/`.

| I want to change… | Edit this file |
| --- | --- |
| Home page text, Work Journey, contact links | `_source/data/site.yml` |
| A case study | `_source/content/work/<name>.md` |
| The Writing page | `_source/content/writing.md` |
| Colours, fonts, spacing | `assets/css/site.css` |
| The CV | replace `assets/Maria-Meireles-Product-Designer-CV.pdf` (same name) |

**To edit on github.com:** open the file → pencil icon (✏️) → change the text → **Commit changes**.

### Images
Case study images live in `images/<case-study>/` and are numbered in page order (`01.png`, `02.png`…). `cover.png` is the image on the cards and at the top of the case study.
To replace one, upload a new file with the **same name** (Add file → Upload files). Any format works: `.png`, `.jpg` or `.webp`.

### Writing in the case study files
- `## Heading`, `### Smaller heading`
- `**bold**`, `*italic*`, `[link text](https://…)`
- `- ` at the start of a line for a bullet list
- The block at the top between `---` lines holds the title, the "In short" box and the Outcome.

## Preview on your computer (optional)
```
pip install markdown jinja2 pyyaml
python _source/build.py
python -m http.server 8000
```
Then open http://localhost:8000

