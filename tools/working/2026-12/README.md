# Working scripts, December 2026

A record, not maintained tools. These are the one-off scripts written while the wiki was built between 7 and 17 December 2026. They are kept so that nothing about how a capture or a page came about is lost when the cloud container is cleared. They are copied as they ran: the paths inside point at a temporary folder that no longer exists, so a script needs its paths changed before it runs again.

What is here:

- `*_build.py`, `*_assemble.py`, `fedlex_*.py`, `ftc_capture.py`, `write_raw.py`, `build_transcripts.py`: how the captures of the Swiss federal acts, the tax administration's circulars, the treaty sheets and other documents under `raw/` were converted from the published files.
- `*_updates.py` and `rw1_*.py` to `rw11.py`: the scripts that wrote each batch of changes into the topic pages. Each one checks every quotation against the capture before it writes anything.
- `ibkr_updates.py` holds the `Page` class the later scripts reuse; the top of `rw7.py` holds the helpers that check a quotation against a numbered paragraph, a PDF page or a transcript timestamp.
- `quotes_*.py`, `qcheck*.py`, `*_check.py`, `findq.py`: one-off checks of quotations.
- `ytsearch.py`: searches YouTube from the command line and prints video ids, lengths, channels and titles.
- `ingest-brief-2026-12-07.md`, `integrate-brief-2026-12-07.md`: the first briefs given to reader agents, since replaced by `docs/method/reader-brief.md`.
- `ingest-2026-12-25/`: the filing of the last three queued videos. `ed.py` holds the helpers, `b1.py` to `b6.py` wrote the changes into the topic pages, and `vq.py` checks every quotation cited to one of the three captions against the caption block at the cited timestamp.

The tools that are maintained are in `tools/` and are listed in `CLAUDE.md`.

- `research-2026-12-25/`: the research stretch of 25 December. `rs.py` is the helper for batch edits of wiki pages; `i1.py` to `i7.py` wrote the first wave's material into the topic pages, `ix1.py` added the index lines and `d1.py` the Drive ids.
