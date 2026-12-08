---
type: method-note
title: "LLM Wiki"
aliases: ["Karpathy 2026", "Karpathy's LLM wiki gist", "llm-wiki.md"]
kind: article
authors: ["Andrej Karpathy"]
publisher: "GitHub Gist"
published: 2026-04-04
url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
drive_id:
raw: docs/method/raw/karpathy-llm-wiki-raw.md
read: 2026-12-07
tags: [method, knowledge-base, llm-agents]
created: 2026-12-07
updated: 2026-12-08
---

# LLM Wiki

A short note (about 1,900 words) that Andrej Karpathy published as a GitHub gist. He calls it an "idea file": a description of a pattern, meant to be handed to an LLM agent that then works out the details with its user. This wiki is built on it. The full text is in [[karpathy-llm-wiki-raw]].

**Tier 3 because:** it is a practitioner's note by an identifiable expert, describing what works for him. It offers no evidence beyond his own use. For the question "what does Karpathy recommend?" it is the primary record.

**Conflicts of interest:** none found. He names tools (Obsidian, qmd, Marp, Dataview) without any stated tie to them.

**How to use it:** as the reference for how the wiki in this repo is meant to work. It is a method source and says nothing about investing.

## Summary

Most people use an LLM with documents by retrieval: the model finds relevant fragments at question time and answers from them, and nothing accumulates. Karpathy proposes that the LLM instead builds and maintains a persistent wiki of interlinked Markdown files that sits between the reader and the raw sources. Each new source is read once and worked into the existing pages, so cross-references, contradictions and the overall synthesis are already in place when a question comes.

The human chooses sources, directs the analysis and asks questions. The LLM does the summarizing, cross-referencing, filing and bookkeeping. He argues that this division works because maintenance, the part that makes people abandon wikis, costs an LLM almost nothing.

## Key claims

### The idea

- Retrieval over raw documents rediscovers knowledge on every question; "there's no accumulation" (section "The core idea").
- The wiki is "a persistent, compounding artifact": knowledge is compiled once and kept current (section "The core idea").
- The human rarely or never writes the wiki. His own setup is the agent on one side and Obsidian on the other: "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase" (section "The core idea").

### Three layers

- **Raw sources:** immutable, the source of truth. The LLM reads them and never changes them (section "Architecture").
- **The wiki:** LLM-written Markdown pages: summaries, entity pages, concept pages, comparisons, an overview, a synthesis. The LLM owns this layer (section "Architecture").
- **The schema:** a file such as CLAUDE.md that sets structure, conventions and workflows. It is what makes the LLM "a disciplined wiki maintainer rather than a generic chatbot", and the human and the LLM develop it together over time (section "Architecture").

### Three operations

- **Ingest:** the LLM reads the source, discusses the takeaways with the human, writes a summary page, updates the index and the relevant entity and concept pages, and appends to the log. One source may touch 10 to 15 pages. He prefers one source at a time while staying involved; batch ingestion with less supervision is possible. The workflow should be written into the schema (section "Operations").
- **Query:** the LLM finds the relevant pages and answers with citations. Answers can be a page, a comparison table, a slide deck, a chart or a canvas. Good answers should be filed back into the wiki as new pages (section "Operations").
- **Lint:** a periodic health check for contradictions, stale claims that newer sources have superseded, orphan pages, concepts without a page, missing cross-references, and gaps a web search could fill. The LLM should also suggest new questions and sources (section "Operations").

### Index and log

- `index.md` lists every page with a link and a one-line summary, by category, and optionally metadata such as a date or source count. The LLM reads it first when answering. He finds this works at moderate scale, about 100 sources and hundreds of pages, without embedding-based retrieval (section "Indexing and logging").
- `log.md` is append-only and chronological. A fixed prefix such as `## [2026-04-02] ingest | Article Title` makes it searchable with simple tools (section "Indexing and logging").

### Tools and tips

- As the wiki grows, add search over the pages. He suggests qmd, a local search engine for Markdown with a command line and an MCP server (section "Optional: CLI tools").
- Obsidian Web Clipper turns web articles into Markdown for the raw collection (section "Tips and tricks").
- Download article images to a fixed folder such as `raw/assets/` so the LLM can view them. An LLM cannot read text and inline images in one pass, so it reads the text first and the images separately (section "Tips and tricks").
- Obsidian's graph view shows hubs and orphans. Marp makes slide decks from Markdown. Dataview queries page frontmatter (section "Tips and tricks").
- The wiki is a git repo, which gives history and branching for free (section "Tips and tricks").

### Why it should work

- The tedious part of a knowledge base is bookkeeping, and humans abandon wikis when maintenance outgrows value. LLMs "don't get bored" and can update many files in one pass (section "Why this works").
- He relates the idea to Vannevar Bush's Memex of 1945: private, curated, with the links between documents as valuable as the documents (section "Why this works").
- Everything in the note is optional and modular, to be adapted to the domain (section "Note").

## Evidence and method

His own experience. No measurements, no comparison with retrieval, and no examples of failure.

## Limits and open questions

- The note does not discuss how to judge the credibility of sources, or what to do when an LLM summary is wrong. For an investing wiki those are the main risks, and this wiki adds its own rules for them.
- It assumes one curator and moderate scale. It gives no guidance beyond roughly 100 sources other than adding search.
- It is silent on copyright in stored sources and on sources that change after capture.

## Used for

- The structure of this repo: raw captures, the wiki, the schema file, the index and the log. See [[llm-wiki-pattern]].
- The ingest, query and lint operations in `CLAUDE.md`.
