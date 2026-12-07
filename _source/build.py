"""Build Maria Meireles' portfolio into _site/.

Run:  python3 _source/build.py   (from the repository root)
Needs: pip install markdown jinja2 pyyaml

Content lives in _source/:
  data/site.yml          home page and Work Journey text
  content/work/*.md      one file per case study (front matter + Markdown)
  content/writing.md     the Writing page
Images live in images/, the CV and styles in assets/ (repository root).
The built pages (index.html, work/, writing.html, 404.html) are written to the root.
"""
import re
import shutil
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

SRC = Path(__file__).parent          # _source: templates, content, data
ROOT = SRC.parent                    # repository root: images, assets, and the built pages
OUT = ROOT
IMG_EXTS = [".png", ".jpg", ".jpeg", ".webp", ".gif"]

env = Environment(
    loader=FileSystemLoader(SRC / "templates"),
    autoescape=select_autoescape(["html"]),
)


def md(text):
    return markdown.markdown(
        text or "", extensions=["md_in_html", "attr_list", "toc", "sane_lists"]
    )


def inline(text):
    """Markdown for one short line, without the wrapping <p>."""
    html = md(text)
    return re.sub(r"^<p>(.*)</p>$", r"\1", html.strip(), flags=re.S)


def find_image(path):
    """Return the real file for an image path, trying other extensions.

    Lets content say images/rules-engine/03.png even if the file is .jpg.
    Returns None when no file exists, so templates can skip the image.
    """
    if not path:
        return None
    path = path.lstrip("/")
    p = ROOT / path
    if p.exists():
        return path
    for ext in IMG_EXTS:
        alt = p.with_suffix(ext)
        if alt.exists():
            return str(alt.relative_to(ROOT))
    return None


def fix_images(html):
    """Point <img> tags at real files and drop images that don't exist yet."""

    def repl(m):
        tag, src = m.group(0), m.group(1)
        real = find_image(src)
        if real is None:
            return ""  # not added yet: hide it rather than show a broken icon
        return tag.replace(src, "/" + real)

    html = re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', repl, html)
    # Remove figures and galleries left empty after dropping images.
    html = re.sub(r"<figure>\s*(<figcaption>.*?</figcaption>)?\s*</figure>", "", html, flags=re.S)
    html = re.sub(r'<div class="gallery[^"]*">\s*</div>', "", html)
    return html


def read_page(path):
    raw = path.read_text(encoding="utf-8")
    _, front, body = raw.split("---", 2)
    meta = yaml.safe_load(front)
    meta["body"] = fix_images(md(body))
    meta["slug"] = path.stem
    return meta


def render(template, out_path, **ctx):
    out = OUT / out_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(env.get_template(template).render(**ctx), encoding="utf-8")


def main():
    # Pages are written straight into the repository root, which GitHub Pages serves.
    if (OUT / "work").exists():
        shutil.rmtree(OUT / "work")

    site = yaml.safe_load((SRC / "data/site.yml").read_text(encoding="utf-8"))
    env.globals.update(site=site, inline=inline, md=md, img=find_image)

    cases = sorted(
        (read_page(p) for p in (SRC / "content/work").glob("*.md")),
        key=lambda c: c["order"],
    )
    by_slug = {c["slug"]: c for c in cases}
    for c in cases:
        c["next_case"] = by_slug.get(c.get("next"))
        render("case.html", f"work/{c['slug']}.html", page=c, title=c["title"], nav="work")

    render("home.html", "index.html", cases=by_slug, title=None)
    render("journey.html", "work/index.html", cases=by_slug, title="Work Journey", nav="work")

    writing = read_page(SRC / "content/writing.md")
    render("page.html", "writing.html", page=writing, title=writing["title"], nav="writing")
    render("404.html", "404.html", title="Page not found")
    print(f"Built {len(cases)} case studies into {OUT}")


if __name__ == "__main__":
    main()
