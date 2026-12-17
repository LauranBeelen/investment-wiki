"""Turn downloaded json3 captions + info.json into timestamped plain-text transcripts."""
import json, pathlib, re, sys

dl = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); ids = pathlib.Path(sys.argv[3]).read_text().split()
BLOCK_MS = 30_000

def ts(ms):
    s = ms // 1000
    h, m, s = s // 3600, (s % 3600) // 60, s % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

rows = []
for n, vid in enumerate(ids, 1):
    info = json.loads((dl / f"{vid}.info.json").read_text())
    manual = set(info.get("subtitles") or {})
    tracks = {p.name.split(".")[-2]: p for p in dl.glob(f"{vid}.*.json3")}
    if "en" in tracks and any(k.startswith("en") for k in manual):
        lang, kind = "en", "manual captions"
    elif "en-orig" in tracks:
        lang, kind = "en-orig", "automatic captions"
    else:
        lang, kind = sorted(tracks)[0], "automatic captions"
    events = json.loads(tracks[lang].read_text()).get("events", [])
    blocks, cur, cur_start = [], [], None
    for ev in events:
        text = "".join(seg.get("utf8", "") for seg in ev.get("segs", []) or [])
        text = text.replace("\n", " ")
        if not text.strip():
            continue
        start = ev.get("tStartMs", 0)
        if cur_start is None:
            cur_start = start
        if start - cur_start >= BLOCK_MS and cur:
            blocks.append((cur_start, re.sub(r"\s+", " ", "".join(cur)).strip()))
            cur, cur_start = [], start
        cur.append(text if text.startswith(" ") or not cur else " " + text)
    if cur:
        blocks.append((cur_start, re.sub(r"\s+", " ", "".join(cur)).strip()))
    body = "\n\n".join(f"[{ts(s)}] {t}" for s, t in blocks)
    words = len(body.split())
    chapters = info.get("chapters") or []
    meta = {
        "n": n, "id": vid, "title": info.get("title"), "channel": info.get("channel") or info.get("uploader"),
        "channel_url": info.get("channel_url"), "upload_date": info.get("upload_date"),
        "duration_s": info.get("duration"), "duration": info.get("duration_string"),
        "captions": kind, "lang": lang, "words": words,
        "chapters": [{"start": ts(int(c["start_time"] * 1000)), "title": c["title"]} for c in chapters],
        "description": info.get("description") or "",
        "view_count": info.get("view_count"),
    }
    (out / f"{vid}.txt").write_text(body + "\n", encoding="utf-8")
    (out / f"{vid}.meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    rows.append(meta)

tot = 0
for m in rows:
    tot += m["words"]
    d = m["upload_date"] or "????????"
    print(f'{m["n"]:>2} | {d[:4]}-{d[4:6]}-{d[6:]} | {m["duration"] or "?":>8} | {m["words"]:>6} w | {m["captions"][:6]} | ch {len(m["chapters"]):>2} | {m["channel"]} | {m["title"]}')
print("total words:", tot)
