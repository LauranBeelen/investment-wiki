"""Turn the Fedlex HTML of an act into a numbered text capture body.

Usage: python3 -I fedlex_build.py stg.html out-body.md
"""
import re
import sys
from bs4 import BeautifulSoup, NavigableString, Tag

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
html = open(sys.argv[1], encoding="utf-8").read()
soup = BeautifulSoup(html, "lxml")
root = soup.find(id="lawcontent")
out = []
n = 0
stats = {"articles": 0, "paragraphs": 0, "footnotes": 0, "headings": 0}


def inline(node, lead=False):
    """Text of a node, whitespace collapsed and trimmed."""
    return re.sub(r"\s+", " ", raw_inline(node, lead).replace("\xa0", " ")).strip()


def raw_inline(node, lead=False):
    """Footnote calls become {n}; a leading <sup> becomes superscript digits. Inner spaces are kept."""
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
        if ch.name in ("dl", "div"):
            continue  # handled by the caller
        if ch.name == "br":
            parts.append(" ")
            continue
        if ch.name == "span" and ch.get("data-message"):
            continue  # a layout placeholder of the web page ("[tab]")
        if ch.name == "sup":
            a = ch.find("a")
            if a and (a.get("href") or "").startswith("#fn"):
                parts.append("{" + a.get_text().strip() + "}")
            else:
                t = ch.get_text()
                if not t.strip():
                    parts.append(t)  # an empty or blank <sup>: keep its space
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
            lines.append("  " * depth + "- " + ((dt or "").strip() + " " + inline(ch)).strip())
            for sub in ch.find_all("dl", recursive=False):
                lines.extend(emit_dl(sub, depth + 1))
            dt = None
    return lines


def emit_footnotes(div):
    global n
    for p in div.find_all("p", recursive=False):
        a = p.find("sup")
        num = a.get_text().strip() if a else "?"
        if a:
            a.extract()
        n += 1
        stats["footnotes"] += 1
        out.append(f"[{n}] Fussnote {num}: " + inline(p))


def walk(node):
    global n
    for ch in node.children:
        if not isinstance(ch, Tag):
            continue
        cls = ch.get("class") or []
        if ch.name in ("h1", "h2", "h3", "h4", "h5") and "heading" in cls:
            level = {"h1": 2, "h2": 3, "h3": 4, "h4": 5, "h5": 5}[ch.name]
            out.append("#" * level + " " + inline(ch))
            stats["headings"] += 1
        elif ch.name in ("h1", "h2") and ("erlasstitel" in cls or "erlasskurztitel" in cls):
            n += 1
            stats["paragraphs"] += 1
            out.append(f"[{n}] " + inline(ch))
        elif ch.name == "h6" and "heading" in cls:
            out.append("###### " + inline(ch))
            stats["articles"] += 1
        elif ch.name == "p":
            text = inline(ch, lead=True)
            if not text:
                continue
            n += 1
            stats["paragraphs"] += 1
            block = [f"[{n}] " + text]
            sib = ch.find_next_sibling()
            while isinstance(sib, Tag) and sib.name == "dl":
                block.extend(emit_dl(sib))
                sib = sib.find_next_sibling()
            out.append("\n".join(block))
        elif ch.name == "dl":
            prev = ch.find_previous_sibling()
            if not (isinstance(prev, Tag) and prev.name in ("p", "dl")):
                n += 1
                stats["paragraphs"] += 1
                lines = emit_dl(ch)
                out.append(f"[{n}] [Capture note: a list with no sentence before it.]\n" + "\n".join(lines))
        elif ch.name == "div" and "footnotes" in cls:
            emit_footnotes(ch)
        else:
            walk(ch)


walk(root)
open(sys.argv[2], "w", encoding="utf-8").write("\n\n".join(out) + "\n")
print(stats, "numbered:", n)
