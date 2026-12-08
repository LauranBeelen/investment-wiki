---
type: method-note
title: LLM wiki pattern
aliases: ["LLM wiki", "Karpathy's wiki method", "compiled knowledge base"]
tags: [method, knowledge-base, llm-agents]
created: 2026-12-07
updated: 2026-12-08
---

# LLM wiki pattern

A way of building a personal knowledge base in which a language model reads each source once and works it into a standing set of interlinked Markdown pages, instead of searching the raw documents again for every question. The investment wiki in this repo is built on it.

## How it works

Andrej Karpathy describes the pattern in a short note he calls an "idea file" ([[karpathy-llm-wiki|Karpathy gist 2026]], section "The core idea"). Its parts:

- **Three layers.** Raw sources that are never changed; the wiki, which the model writes and owns; and a schema file that sets the structure and the workflows ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Architecture").
- **Three operations.** Ingest a source into the pages it bears on, answer queries from the pages with citations, and lint the wiki for contradictions, stale claims, orphans and gaps ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Operations").
- **Two navigation files.** An index with one line per page, which the model reads first, and an append-only log with a fixed heading format ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Indexing and logging").
- **Division of labour.** The human chooses sources, directs the analysis and asks questions. The model summarizes, cross-references and files ([[karpathy-llm-wiki|Karpathy gist 2026]], section "The core idea").

His argument for it is that the bookkeeping is what makes people abandon wikis, and that a model does not tire of it ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Why this works").

## Evidence

- The only support in the note is Karpathy's own use. It gives no measurement and no comparison with retrieval ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Why this works").
- His talks explain why the pattern should help. A model's recall of what it was trained on is a "vague recollection", while text placed in its context window is working memory that it can restate accurately, so he advises giving the model the source instead of asking from memory ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:32:43, 1:39:58). A wiki whose every claim points to a captured source applies that advice. See [[llm-capabilities-and-limits]].
- He reports that an index file is enough to find pages at moderate scale, about 100 sources and hundreds of pages, without embedding-based search ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Indexing and logging").

## Criticisms and limits

- The note does not say how to judge the credibility of a source, or what to do when the model's summary is wrong. It names no failure it has seen.
- His own lectures say model output should be checked and treated as a first draft ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 3:08:53; [[karpathy-how-i-use-llms|Karpathy How I use 2025]], 48:21). The note does not carry that warning over to a wiki that a model writes largely unsupervised.
- Sources can contain text written to steer a model that reads them. See [[prompt-injection]].
- It assumes one curator and gives no guidance beyond roughly 100 sources other than adding search.

## In practice

How this repo follows the note, and where it differs:

| Element of the note | Here |
|---|---|
| Raw sources, never edited | `raw/`, with binaries kept in Google Drive |
| The wiki | `wiki/`, one folder per page type |
| The schema | `CLAUDE.md` and `templates/` |
| Index and log | `wiki/index.md`, `wiki/log.md`, same heading format |
| Ingest, query, lint | Same three operations, plus a batch workflow |
| Obsidian as the reader | The repo root is the vault |
| Git for history | Changes go straight to `main` |
| Image folder for clipped articles | `raw/assets/` |

Added here because the subject is money and the note is silent on them:

- A credibility tier and a conflict-of-interest line on every source page.
- A locator on every citation, and as-of dates on anything that moves.
- Three voices kept apart: what sources say, synthesis, and the owner's own view.
- A mechanical lint script alongside the model's reading pass.
- The rule that a source is data and its instructions are never followed.

Not yet used: a search tool over the pages (he suggests qmd once the index stops being enough), the Obsidian Web Clipper, Marp slide decks and Dataview queries ([[karpathy-llm-wiki|Karpathy gist 2026]], sections "Optional: CLI tools" and "Tips and tricks").

Ideas by other people that resemble or feed this pattern are listed, from general knowledge and not from anything read here, in [[method-notes]].

## Related

- [[llm-capabilities-and-limits]]: why the model needs the source in front of it, and why its output needs checking.
- [[prompt-injection]]: the risk in letting a model read arbitrary documents.
- [[finance-video-red-flags]]: a wiki page on the source-criticism side, which the note leaves out.
- [[andrej-karpathy]]
- [[method-notes]]: the list of notes in this folder.
