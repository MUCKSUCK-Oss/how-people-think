"""Render paper/journal/paper.md as a journal-style two-column article (HTML, then PDF via Chrome).
Run: <venv with markdown>/bin/python paper/journal/build_journal.py
PDF: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless \
     --print-to-pdf=paper/journal/paper.pdf --no-pdf-header-footer paper/journal/paper.html
"""
import pathlib
import re

import markdown

HERE = pathlib.Path(__file__).parent
src = (HERE / "paper.md").read_text()

_, fm, body = src.split("---\n", 2)
meta = dict(re.findall(r'^(\w+): "(.*)"$', fm, flags=re.M))

statement = ""
ms = re.search(r"::: statement\n(.*?)\n:::\n", body, flags=re.S)
if ms:
    statement = '<div class="statement">' + markdown.markdown(ms.group(1)) + "</div>"
    body = body[: ms.start()] + "STATEMENT_HERE" + body[ms.end():]

abstract = ""
m = re.search(r"::: abstract\n(.*?)\n:::\n", body, flags=re.S)
if m:
    abstract = markdown.markdown(m.group(1))
    body = body[: m.start()] + body[m.end():]

md = lambda t: markdown.markdown(t, extensions=["tables", "sane_lists", "footnotes", "md_in_html"])
main = md(body).replace("<p>STATEMENT_HERE</p>", statement)
# keep each table caption on the same page and column as its table
main = re.sub(r'(<p class="caption">.*?</p>)\s*(<table>.*?</table>)', r'<div class="tbl">\1\2</div>', main, flags=re.S)

css = """
@page { size: A4; margin: 20mm 17mm 18mm;
  @top-center { content: "%(running)s"; font: italic 8.5pt Georgia, serif; color: #444; }
  @bottom-center { content: counter(page); font: 9pt Georgia, serif; } }
@page :first { @top-center { content: none; } }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 10pt; line-height: 1.42; color: #111; margin: 0; }
.title { text-align: center; font-size: 15pt; font-weight: bold; letter-spacing: .3pt; margin: 4mm 0 3mm; }
.author { text-align: center; font-size: 10.5pt; font-variant: small-caps; margin-bottom: 1.5mm; }
.affil { text-align: center; font-size: 8.5pt; font-style: italic; margin-bottom: 5mm; }
.abstract { font-size: 9pt; line-height: 1.38; border-top: .6pt solid #000; border-bottom: .6pt solid #000;
  padding: 2.5mm 0; margin-bottom: 5mm; text-align: justify; }
.abstract p { margin: 0 0 1.5mm; }
.main { column-count: 2; column-gap: 7mm; text-align: justify; hyphens: auto; }
.main p { margin: 0; text-indent: 4mm; }
.main h2 + p, .main h3 + p, .main table + p { text-indent: 0; }
.main h2 { font-size: 10.5pt; font-weight: bold; margin: 4mm 0 1.5mm; break-after: avoid; }
.main h3 { font-size: 10pt; font-style: italic; font-weight: normal; margin: 3mm 0 1mm; break-after: avoid; }
.main table { width: 100%%; border-collapse: collapse; font-size: 7.8pt; margin: 2mm 0 3mm; text-align: left; break-inside: avoid; }
.main th, .main td { border-top: .4pt solid #666; padding: 1mm 1.2mm; vertical-align: top; }
.main thead th { border-bottom: .6pt solid #000; }
.main .caption { text-indent: 0; font-size: 8.5pt; margin-top: 2mm; }
.tbl { break-inside: avoid; }
.wide { column-span: all; margin: 2mm 0 4mm; }
.wide table { font-size: 8pt; }
.statement { border-top: .4pt solid #666; margin-top: 4mm; padding-top: 2mm; font-size: 8.5pt; }
.statement p { text-indent: 0; margin-bottom: 1.5mm; }
.refs p { text-indent: -4mm; padding-left: 4mm; font-size: 8.5pt; margin-bottom: 1mm; text-align: left; }
""" % meta

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>{meta['running']}</title><style>{css}</style></head><body>
<div class="title">{meta['title']}</div>
<div class="author">{meta['author']}</div>
{'<div class="affil">'+meta['affiliation']+'</div>' if meta.get('affiliation') else ''}
<div class="abstract">{abstract}</div>
<div class="main">{main}</div>
</body></html>"""
(HERE / "paper.html").write_text(html)
print("words:", len(re.sub(r"<[^>]+>", " ", abstract + main).split()))
