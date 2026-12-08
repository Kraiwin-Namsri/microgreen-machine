"""Zet een proposal-hoofdstuk in Markdown om naar Word, met figuren, tabellen en gemarkeerde open punten."""

import os
import re
import sys

from docx import Document
from docx.enum.text import WD_COLOR_INDEX
from docx.shared import Cm, Pt

INLINE = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)")
IMAGE = re.compile(r"^!\[[^\]]*\]\(([^)]+)\)$")


def add_runs(par, s):
    for part in INLINE.split(s):
        if not part:
            continue
        if part.startswith("**"):
            run = par.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("`"):
            run = par.add_run(part[1:-1])
            run.font.name = "Courier New"
        elif part.startswith("*"):
            run = par.add_run(part[1:-1])
            run.italic = True
        else:
            run = par.add_run(part)
        if "[OPEN" in part:
            run.font.highlight_color = WD_COLOR_INDEX.YELLOW


def blocks(lines):
    """Groepeert regels tot blokken: (soort, inhoud)."""
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            yield "heading", (level, line[level:].strip())
            i += 1
        elif IMAGE.match(line):
            yield "image", IMAGE.match(line).group(1)
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells):
                    rows.append(cells)
                i += 1
            yield "table", rows
        elif line.startswith("- ") or re.match(r"^\d+\. ", line):
            numbered = not line.startswith("- ")
            items = []
            while i < len(lines) and lines[i].strip():
                cur = lines[i].rstrip()
                if cur.startswith("- ") or re.match(r"^\d+\. ", cur):
                    items.append(re.sub(r"^(- |\d+\. )", "", cur))
                else:
                    items[-1] += " " + cur.strip()
                i += 1
            yield "list", (numbered, items)
        else:
            quote = line.startswith(">")
            text = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "- ", "![")):
                text.append(lines[i].strip().lstrip("> ").strip())
                i += 1
            yield ("quote" if quote else "para"), " ".join(text)


def build(md_path, out_path):
    base = os.path.dirname(os.path.abspath(md_path))
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(2.5)
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(10.5)
    with open(md_path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for kind, content in blocks(lines):
        if kind == "heading":
            level, text = content
            add_runs(doc.add_heading(level=level), text)
        elif kind == "image":
            doc.add_picture(os.path.join(base, content), width=Cm(16))
        elif kind == "table":
            table = doc.add_table(rows=len(content), cols=len(content[0]))
            table.style = "Table Grid"
            for r, row in enumerate(content):
                for c, cell in enumerate(row):
                    par = table.cell(r, c).paragraphs[0]
                    add_runs(par, f"**{cell}**" if r == 0 and not cell.startswith("**") else cell)
            doc.add_paragraph()
        elif kind == "list":
            numbered, items = content
            for item in items:
                add_runs(doc.add_paragraph(style="List Number" if numbered else "List Bullet"), item)
        elif kind == "quote":
            add_runs(doc.add_paragraph(style="Intense Quote"), content)
        elif content.startswith("**Figure "):
            add_runs(doc.add_paragraph(style="Caption"), content)
        else:
            add_runs(doc.add_paragraph(), content)
    doc.save(out_path)
    print(out_path)


if __name__ == "__main__":
    md = sys.argv[1]
    build(md, os.path.splitext(md)[0] + ".docx")
