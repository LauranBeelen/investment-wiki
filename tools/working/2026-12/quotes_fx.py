"""Quote check for the Rayner Teo course: every straight-quoted string that
stands before a locator of this source must be in the cited caption blocks."""
import re, sys
from pathlib import Path
ROOT = Path("/home/user/investment-wiki")
SLUG = "felix-renting-vs-buying-5-percent-rule"
NAME = "Felix 2019"
raw = (ROOT / f"raw/transcripts/{SLUG}-raw.md").read_text(encoding="utf-8")
head, body = raw.split("## Transcript", 1)
pairs = re.findall(r"^\[([0-9:]+)\] (.*)$", body, re.M)
keys = [k for k, _ in pairs]; blocks = dict(pairs)

def norm(s):
    s = s.lower().replace("’", "'")
    s = re.sub(r"\b(uh|um)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()

TS = r"(?:[0-9]:)?[0-9]{2}:[0-9]{2}"
def span(locs):
    out = []
    for part in re.split(r",\s*", locs):
        m = re.fullmatch(rf"({TS})(?:–({TS}))?", part.strip())
        if not m:
            continue
        a = m.group(1); b = m.group(2) or a
        if a not in blocks or b not in blocks:
            out.append(None); continue
        i, j = keys.index(a), keys.index(b)
        out.append(" ".join(blocks[k] for k in keys[i:j + 1]))
    return out

full = norm(" ".join(blocks[k] for k in keys))
desc = norm(head)
CIT = re.compile(r"\(\[\[" + SLUG + r"\\?\|" + re.escape(NAME) + rf"\]\], ((?:{TS})(?:[–, ]+(?:{TS}))*)(?:, description)?\)")
BARE = re.compile(rf"\(((?:{TS})(?:[–, ]+(?:{TS}))*)\)")
ANY = re.compile(r"\(\[\[[^\]]+\]\][^)]*\)")
bad = n = 0
for f in sorted((ROOT / "wiki").rglob("*.md")):
    text = f.read_text(encoding="utf-8")
    own = f.name == SLUG + ".md"
    pat = BARE if own else CIT
    for ln, line in enumerate(text.split("\n"), 1):
        pos = 0
        for m in pat.finditer(line):
            seg = line[pos:m.start()]; pos = m.end()
            seg = ANY.split(seg)[-1]
            if own:
                seg = BARE.split(seg)[-1] if False else seg
            quotes = re.findall(r'"([^"]{6,})"', seg)
            texts = [norm(t) for t in span(m.group(1))]
            if any(t is None for t in span(m.group(1))):
                print(f"BAD LOCATOR: {f.name}:{ln}: {m.group(1)}"); bad += 1
            joined = " ".join(t for t in texts if t)
            for q in quotes:
                n += 1
                qn = norm(q)
                if qn in joined:
                    continue
                bad += 1
                where = "ELSEWHERE" if qn in full else ("DESCRIPTION" if qn in desc else "NOT IN CAPTIONS")
                print(f"{where}: {f.name}:{ln}: \"{q}\" @ {m.group(1)}")
        if own:
            # quotes on lines with no locator: must be in the description or the captions
            if not pat.search(line):
                for q in re.findall(r'"([^"]{6,})"', line):
                    qn = norm(q)
                    if qn in desc or qn in full:
                        continue
                    print(f"UNLOCATED, not in capture: {f.name}:{ln}: \"{q}\"")
print(n, "quotes checked,", bad, "to look at")
