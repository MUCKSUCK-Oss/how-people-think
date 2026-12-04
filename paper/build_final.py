"""Build the clean, shareable version of the paper from draft_v3.md.

draft_v3.md stays the working draft (with [CHECK] marks, file paths and the to-do list).
This script writes paper/final/paper.md and paper/final/paper.html; print the HTML to PDF
with headless Chrome (see the bottom of this file).
Run: <venv with markdown>/bin/python paper/build_final.py
"""
import re
import pathlib

import markdown

ROOT = pathlib.Path(__file__).parent
src = (ROOT / "draft_v3.md").read_text()

# 1. Front matter: drop the working notes between the title and the first rule.
title, rest = src.split("\n", 1)
rest = rest[rest.index("\n---\n") + 5:]
front = f"""{title}

**Maulik** · Independent research project · December 2026

**How this paper was made.** I chose the question and the topics, decided which topics to drop, set the rule that every topic is researched before it is simulated, came up with the idea of simulating people who make their own choices, and chose many of the sources. An AI assistant (Claude) searched and summarised sources, wrote and ran the simulation code under my direction, and drafted much of the text. The paragraphs marked "My view" are my own opinions. Several cited studies were checked through their abstracts or reliable summaries rather than the full papers.

---
"""
text = front + rest

# 2. Cut the to-do list at the end.
text = text[: text.index("## Your to-do list")].rstrip().rstrip("-").rstrip() + "\n"

# 3. Remove working notes that point at project files.
drop_prefixes = ("*Sources: `", "*Code: `", "*Code and data: `", "*(Added 6 Nov", "*Mark each one as you read")
lines = [l for l in text.split("\n") if not l.startswith(drop_prefixes)]
text = "\n".join(lines)
text = text.replace(
    "*(From `sources/topic_notes/past_rulers_manipulation_notes.md`, 11 cases researched on 16 Nov 2026. ",
    "*(11 cases. ",
)
text = text.replace("## References (to complete and check)", "## References")
text = text.replace(
    "(✔ above), not the full papers. Items still marked [CHECK] were not confirmed.",
    "not the full papers.",
)
text = text.replace("cited in each topic's `RESEARCH.md`", "documented in the project's research notes")
text = re.sub(r"listed with links in `[^`]+`", "listed with links in the project's research notes (available on request)", text)
text = re.sub(
    r"\*\*Podcast and video sources:\*\*.*",
    "**Podcast and video sources:** timestamped links are listed in the project's case reports (available on request).",
    text,
)

# 4. Remove citation-check marks (they stay in draft_v3.md).
text = re.sub(r"\s*\*\*\[CHECK[^\]]*\]\*\*", "", text)
text = re.sub(r"\s*\[CHECK[^\]]*\]", "", text)
text = re.sub(r"\s*✔(\s*\((read|via summary)[^)]*\))?", "", text)

# 5. Open questions become visible placeholders.
text = re.sub(
    r"\*\*\[TO WRITE\]\*\* You are inside India's exam system now\..*",
    "*Does India's exam system feel like a fair race?*\n\n*[Personal reflection to be added.]*",
    text,
)
text = re.sub(
    r"\*\*\[TO WRITE\]\*\* Which \"then vs now\" pair surprised you most\?.*",
    "*Which \"then vs now\" pair surprised me most?*\n\n*[Personal reflection to be added.]*",
    text,
)
text = re.sub(
    r"\*\*\[TO WRITE\]\*\* Write this yourself.*?(?=\n---)",
    "*[Conclusion to be added.]*\n",
    text,
    flags=re.S,
)
assert "[TO WRITE]" not in text, re.findall(r".{60}\[TO WRITE\].{60}", text)
leftover = re.findall(r"`[^`]*/[^`]*`", text)
assert not leftover, leftover

# 4b. No emoji ticks or warning signs in the clean copy: plain words instead.
text = re.sub(r"\| ✅ \|", "| Yes |", text)
text = re.sub(r"\| ✅ \|", "| Yes |", text)  # second pass for adjacent cells
text = text.replace("| ❌ much smaller |", "| No, much smaller |").replace("| 🟡 similar |", "| Partly, similar |")
text = re.sub(r"\| ✅ ", "| Yes: ", text)
text = re.sub(r"⚠\uFE0F?\s*", "", text)
bad = re.findall(r"[✔✓✅❌✗🟡⚠]", text)
assert not bad, bad

(ROOT / "final").mkdir(exist_ok=True)
(ROOT / "final" / "paper.md").write_text(text)

# 6. Markdown -> HTML. python-markdown needs 4-space nesting and a blank line before lists/tables.
out = []
for line in text.split("\n"):
    m = re.match(r"^( +)([-*]|\d+\.) ", line)
    if m:
        line = " " * ((len(m.group(1)) + 2) // 3 * 4) + line.lstrip(" ")  # 1-3 spaces = level 1, 4-6 = level 2
    starts_block = re.match(r"^([-*]|\d+\.) ", line) or line.startswith("|")
    if starts_block and out and out[-1].strip() and not re.match(r"^\s*([-*]|\d+\.) |^\|", out[-1]):
        out.append("")
    out.append(line)
body = markdown.markdown("\n".join(out), extensions=["tables", "sane_lists"])

css = """
@page { size: A4; margin: 22mm 20mm; }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 10.5pt; line-height: 1.5; color: #111; max-width: 170mm; margin: auto; }
h1 { font-size: 20pt; line-height: 1.2; margin: 0 0 6pt; }
h1:not(:first-of-type) { page-break-before: always; font-size: 16pt; border-bottom: 1px solid #999; padding-bottom: 4pt; }
h2 { font-size: 13.5pt; margin-top: 18pt; }
h3 { font-size: 11.5pt; margin-top: 14pt; }
h2, h3 { page-break-after: avoid; }
p, li { text-align: left; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 8pt 0; page-break-inside: auto; }
th, td { border: 1px solid #bbb; padding: 3pt 5pt; vertical-align: top; }
th { background: #eee; }
tr { page-break-inside: avoid; }
hr { border: 0; border-top: 1px solid #ccc; margin: 14pt 0; }
code { font-size: 9pt; }
"""
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>How Choices Are Made For Us</title><style>{css}</style></head><body>{body}</body></html>"""
(ROOT / "final" / "paper.html").write_text(html)
print("words:", len(re.sub(r"[#*|`>-]", " ", text).split()))

# PDF: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless \
#   --print-to-pdf=paper/final/paper.pdf --no-pdf-header-footer paper/final/paper.html
