"""Turn the Fedlex HTML of an act into a numbered text capture body (third version: headings set as div elements;
tables, formula images, lists that continue after an image).

Usage: python3 -I fedlex_build2.py act.html out-body.md
"""
import re
import sys
from bs4 import BeautifulSoup, NavigableString, Tag

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
html = open(sys.argv[1], encoding="utf-8").read()
soup = BeautifulSoup(html, "lxml")
root = soup.find(id="lawcontent")
out = []          # list of blocks; a block is a list of lines
n = 0
stats = {"articles": 0, "paragraphs": 0, "footnotes": 0, "headings": 0, "tables": 0, "images": 0}
cur = None        # the block of the last numbered paragraph inside the current article


def inline(node, lead=False):
    return re.sub(r"\s+", " ", raw_inline(node, lead).replace("\xa0", " ")).strip()


def raw_inline(node, lead=False):
    parts = []
    first = True
    for ch in node.children:
        if isinstance(ch, NavigableString):
            t = str(ch)
            if t.strip():
                first = False
            parts.append(t)
            continue
        if not isinstance(ch, Tag):
            continue
        if ch.name in ("dl", "div", "table"):
            continue  # handled by the caller
        if ch.name == "br":
            parts.append(" ")
            continue
        if ch.name == "img":
            continue
        if ch.name == "span" and ch.get("data-message"):
            continue
        if ch.name == "sup":
            a = ch.find("a")
            if a and (a.get("href") or "").startswith("#fn"):
                parts.append("{" + a.get_text().strip() + "}")
            else:
                t = ch.get_text()
                if not t.strip():
                    parts.append(t)
                    continue
                if lead and first and re.fullmatch(r"\d+", t.strip()):
                    parts.append(t.strip().translate(SUP))
                else:
                    parts.append(t)
                first = False
            continue
        parts.append(raw_inline(ch))
        if ch.get_text().strip():
            first = False
    return "".join(parts)


def emit_dl(dl, depth=0):
    lines = []
    dt = None
    for ch in dl.children:
        if not isinstance(ch, Tag):
            continue
        if ch.name == "dt":
            dt = inline(ch)
        elif ch.name == "dd":
            text = ((dt or "").strip() + " " + inline(ch)).strip()
            subs = ch.find_all("dl", recursive=False)
            if text:
                lines.append("  " * depth + "- " + text)
                for sub in subs:
                    lines.extend(emit_dl(sub, depth + 1))
            else:  # an empty wrapper that only carries a nested list: keep its depth
                for sub in subs:
                    lines.extend(emit_dl(sub, depth + 1))
            dt = None
    return lines


def emit_table(table):
    rows = []
    for tr in table.find_all("tr"):
        cells = [inline(c) for c in tr.find_all(["th", "td"], recursive=False)]
        if any(cells):
            rows.append("| " + " | ".join(cells) + " |")
    return rows


def new_block(text):
    global n, cur
    n += 1
    stats["paragraphs"] += 1
    cur = [f"[{n}] " + text]
    out.append(cur)


def attach(lines, note):
    """Add lines to the last numbered paragraph, or open one if there is none."""
    global cur
    if cur is None:
        new_block(note)
    cur.extend(lines)


def emit_footnotes(div):
    global n
    for p in div.find_all("p", recursive=False):
        a = p.find("sup")
        num = a.get_text().strip() if a else "?"
        if a:
            a.extract()
        n += 1
        stats["footnotes"] += 1
        out.append([f"[{n}] Fussnote {num}: " + inline(p)])


def walk(node):
    global n, cur
    for ch in node.children:
        if not isinstance(ch, Tag):
            continue
        cls = ch.get("class") or []
        if ch.name in ("h1", "h2", "h3", "h4", "h5") and "heading" in cls:
            level = {"h1": 2, "h2": 3, "h3": 4, "h4": 5, "h5": 5}[ch.name]
            out.append(["#" * level + " " + inline(ch)])
            stats["headings"] += 1
            cur = None
        elif ch.name == "div" and "heading" in cls and ch.get("role") == "heading":
            lvl = int(ch.get("aria-level") or 2)
            out.append(["#" * min(lvl + 1, 5) + " " + inline(ch)])
            stats["headings"] += 1
            cur = None
        elif ch.name in ("h1", "h2") and ("erlasstitel" in cls or "erlasskurztitel" in cls):
            new_block(inline(ch))
            cur = None
        elif ch.name == "h6" and "heading" in cls:
            out.append(["###### " + inline(ch)])
            stats["articles"] += 1
            cur = None
        elif ch.name == "p" and "bild" in cls:
            stats["images"] += 1
            attach(["[Capture note: here the original prints a formula as an image. It is not captured; see the PDF.]"],
                   "[Capture note: an image with no sentence before it.]")
        elif ch.name == "p":
            text = inline(ch, lead=True)
            if text:
                new_block(text)
            walk_inner_blocks(ch)
        elif ch.name == "dl":
            attach(emit_dl(ch), "[Capture note: a list with no sentence before it.]")
        elif ch.name == "table":
            stats["tables"] += 1
            attach(emit_table(ch), "[Capture note: a table with no sentence before it.]")
        elif ch.name == "div" and "footnotes" in cls:
            emit_footnotes(ch)
            cur = None
        else:
            walk(ch)


def walk_inner_blocks(p):
    """A <p> can wrap a table in this markup."""
    for t in p.find_all("table"):
        stats["tables"] += 1
        attach(emit_table(t), "[Capture note: a table with no sentence before it.]")


walk(root)
open(sys.argv[2], "w", encoding="utf-8").write("\n\n".join("\n".join(b) for b in out) + "\n")
print(stats, "numbered:", n)
