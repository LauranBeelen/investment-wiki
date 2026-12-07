# /// script
# requires-python = ">=3.11"
# dependencies = ["yt-dlp[default]"]
# ///
"""Capture YouTube videos as raw transcripts. Run from the repo root:

    uv run tools/youtube_capture.py VIDEO=slug [VIDEO=slug ...]

VIDEO is a watch URL or a video id. Each capture is written to
raw/transcripts/<slug>-raw.md with the video's details, the uploader's
description and the captions in blocks of about 30 seconds.

Needs www.youtube.com in the environment's allowed hosts. YouTube refuses
its normal clients from cloud machines, so this asks as the embedded player
and falls back to the creator client.
"""

import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLIENTS = ["web_embedded", "web_creator"]
BLOCK_MS = 30_000


def video_id(ref):
    m = re.search(r"(?:v=|youtu\.be/|/shorts/|/embed/)([A-Za-z0-9_-]{11})", ref)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", ref):
        return ref
    sys.exit(f"cannot find a video id in {ref!r}")


def download(vid, workdir):
    """Fetch info.json and English captions. Returns the client that worked."""
    for client in CLIENTS:
        for attempt in range(2):
            subprocess.run(
                [sys.executable, "-m", "yt_dlp", "--js-runtimes", "node",
                 "--extractor-args", f"youtube:player_client={client};player_skip=webpage",
                 "--skip-download", "--write-subs", "--write-auto-subs",
                 "--sub-langs", "en,en-orig", "--sub-format", "json3",
                 "--write-info-json", "--no-progress", "--sleep-subtitles", "3",
                 "-o", str(workdir / "%(id)s.%(ext)s"),
                 f"https://www.youtube.com/watch?v={vid}"],
                capture_output=True, text=True,
            )
            if list(workdir.glob(f"{vid}.*.json3")) and (workdir / f"{vid}.info.json").exists():
                return client
            time.sleep(15)  # captions are rate limited; wait and retry once
    return None


def stamp(ms):
    s = ms // 1000
    h, m, s = s // 3600, (s % 3600) // 60, s % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def transcript(vid, workdir, info):
    tracks = {p.name.split(".")[-2]: p for p in workdir.glob(f"{vid}.*.json3")}
    manual = any(k.startswith("en") for k in (info.get("subtitles") or {}))
    if "en" in tracks and manual:
        lang, kind = "en", "manual captions"
    elif "en-orig" in tracks:
        lang, kind = "en-orig", "automatic captions"
    else:
        lang, kind = sorted(tracks)[0], "automatic captions"
    blocks, cur, start0 = [], [], None
    for ev in json.loads(tracks[lang].read_text()).get("events", []):
        text = "".join(seg.get("utf8", "") for seg in ev.get("segs") or []).replace("\n", " ")
        if not text.strip():
            continue
        start = ev.get("tStartMs", 0)
        if start0 is None:
            start0 = start
        if start - start0 >= BLOCK_MS and cur:
            blocks.append((start0, re.sub(r"\s+", " ", "".join(cur)).strip()))
            cur, start0 = [], start
        cur.append(text if text.startswith(" ") or not cur else " " + text)
    if cur:
        blocks.append((start0, re.sub(r"\s+", " ", "".join(cur)).strip()))
    return kind, "\n\n".join(f"[{stamp(s)}] {t}" for s, t in blocks)


def capture(ref, slug, root):
    out = root / "raw" / "transcripts" / f"{slug}-raw.md"
    if out.exists():
        print(f"skip {slug}: {out.relative_to(root)} exists, and raw captures are never rewritten")
        return True
    vid = video_id(ref)
    with tempfile.TemporaryDirectory() as tmp:
        workdir = pathlib.Path(tmp)
        client = download(vid, workdir)
        if not client:
            print(f"FAILED {slug}: no captions could be downloaded for {vid}")
            return False
        info = json.loads((workdir / f"{vid}.info.json").read_text())
        kind, body = transcript(vid, workdir, info)
    d = info.get("upload_date") or ""
    uploaded = f"{d[:4]}-{d[4:6]}-{d[6:]}" if len(d) == 8 else "unknown"
    chapters = "\n".join(
        f'- {stamp(int(c["start_time"] * 1000))} {c["title"]}' for c in info.get("chapters") or []
    ) or "- none listed"
    desc = "\n".join(
        "> " + line if line.strip() else ">" for line in (info.get("description") or "").strip().splitlines()
    ) or "> (empty)"
    channel = info.get("channel") or info.get("uploader")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"""# Raw capture: {info.get("title")}

- Channel: {channel} ({info.get("channel_url")})
- URL: https://www.youtube.com/watch?v={vid}
- Uploaded: {uploaded}
- Length: {info.get("duration_string")}
- Retrieved: {datetime.date.today().isoformat()}
- Method: {kind} downloaded from YouTube ({len(body.split())} words), grouped into blocks of about 30 seconds. Each block starts with its timestamp.
- Note: automatic captions contain transcription errors, most often in names and numbers. YouTube creators also re-date video titles, so the upload date above is the date of the content.

## Chapters listed by the uploader

{chapters}

## Description written by the uploader

{desc}

## Transcript

Everything below this line is the caption text, unedited.

---

{body}
""", encoding="utf-8")
    print(f"ok {slug}: {channel} | {info.get('title')} | {uploaded} | {info.get('duration_string')} | {len(body.split())} words | {kind}")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pairs", nargs="+", metavar="VIDEO=slug")
    parser.add_argument("--root", type=pathlib.Path, default=ROOT, help="repo root (default: this repo)")
    args = parser.parse_args()
    ok = True
    for pair in args.pairs:
        ref, sep, slug = pair.rpartition("=")
        if not sep or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            sys.exit(f"expected VIDEO=slug with a kebab-case slug, got {pair!r}")
        ok = capture(ref, slug, args.root) and ok
        time.sleep(2)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
