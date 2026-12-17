import json, pathlib, sys
txt = pathlib.Path(sys.argv[1]); repo = pathlib.Path(sys.argv[2]); slugs = pathlib.Path(sys.argv[3])
outdir = repo / "raw" / "transcripts"; outdir.mkdir(parents=True, exist_ok=True)
for line in slugs.read_text().splitlines():
    vid, slug = line.split("\t")
    m = json.loads((txt / f"{vid}.meta.json").read_text())
    body = (txt / f"{vid}.txt").read_text()
    d = m["upload_date"]
    chapters = "\n".join(f'- {c["start"]} {c["title"]}' for c in m["chapters"]) or "- none listed"
    desc = "\n".join("> " + l if l.strip() else ">" for l in m["description"].strip().splitlines()) or "> (empty)"
    head = f"""# Raw capture: {m["title"]}

- Channel: {m["channel"]} ({m["channel_url"]})
- URL: https://www.youtube.com/watch?v={vid}
- Uploaded: {d[:4]}-{d[4:6]}-{d[6:]}
- Length: {m["duration"]}
- Retrieved: 2026-12-07
- Method: {m["captions"]} downloaded from YouTube ({m["words"]} words), grouped into blocks of about 30 seconds. Each block starts with its timestamp.
- Note: automatic captions contain transcription errors, most often in names and numbers. YouTube creators also re-date video titles, so the upload date above is the date of the content.

## Chapters listed by the uploader

{chapters}

## Description written by the uploader

{desc}

## Transcript

Everything below this line is the caption text, unedited.

---

"""
    (outdir / f"{slug}-raw.md").write_text(head + body, encoding="utf-8")
    print(f'{m["n"]:>2} {slug}-raw.md {m["words"]} words')
