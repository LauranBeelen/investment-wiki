# Investment knowledge base

A private research base: a wiki compiled by Claude from sources I choose, a tracker for market and macro indicators, and later an automated trader.

## Reading the wiki

1. Clone this repo.
2. In Obsidian: "Open folder as vault" and pick the repo folder.
3. Start at `wiki/index.md` or `wiki/overview.md`. The graph view shows how pages connect.

Pull before reading to get Claude's latest changes.

## Adding sources

- Drop files in the Google Drive folder [Investment Wiki Sources](https://drive.google.com/drive/folders/11SFnUMjqn_dgFFrhCbI2SL1YCDk-NHZ6).
- Or attach a file, or paste a link, in a Claude session on this repo.

Then ask Claude to ingest it.

## Working with Claude

| Say | Claude does |
|---|---|
| "Ingest ..." | Reads the source, writes its summary page, updates every page it bears on, logs it |
| Any question | Answers from the wiki with citations, and files answers worth keeping |
| "Lint the wiki" | Finds broken links, orphans, contradictions, stale facts and gaps |

The rules Claude follows are in `CLAUDE.md`. Notes on how the knowledge base is built, including Andrej Karpathy's LLM wiki note, are in `docs/method/`. They are not part of the wiki.
