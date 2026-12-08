---
type: method-note
title: Method notes
tags: [method]
created: 2026-12-08
updated: 2026-12-08
---

# Method notes

Notes on how this knowledge base is built. They are not part of the investment wiki: nothing here is listed in `wiki/index.md`, counted in `wiki/overview.md` or cited on a wiki page. The wiki holds what investing sources say. This folder holds what the builder of the wiki should know.

The rules that actually govern the work are in `CLAUDE.md`. These notes are the reading behind those rules.

## What is here

| Note | What it is |
|---|---|
| [[llm-wiki-pattern]] | The method, and a table of how this repo follows it and what it adds |
| [[karpathy-llm-wiki]] | Notes on Andrej Karpathy's "LLM Wiki" note of 2026-04-04, the primary record of the method |
| [[llm-capabilities-and-limits]] | What a language model can be relied on for and where it fails |
| [[prompt-injection]] | Attacks through the text a model reads, and the rules here that answer them |
| [[karpathy-intro-to-llms]] | Notes on his 2023 talk: what a model is, and its security problems |
| [[karpathy-deep-dive-into-llms]] | Notes on his February 2025 lecture: how assistants are built and why they fail |
| [[karpathy-how-i-use-llms]] | Notes on his February 2025 walkthrough of his own working habits |
| [[andrej-karpathy]] | Who he is and what of his was read |

The captured texts are in `docs/method/raw/`.

## Where the practice has departed from the note

- **One source at a time.** Karpathy's example flow has the model read a source, discuss the key takeaways with the human, and only then write pages. He prefers one source at a time while staying involved, and says batch ingestion with less supervision is possible ([[karpathy-llm-wiki|Karpathy gist 2026]], section "Operations"). The first video batch here, 23 videos on 2026-12-07 and 2026-12-08, was read and filed with no discussion step. Since 2026-12-08 the ingest workflow in `CLAUDE.md` has that step: a takeaways note to the owner before anything is filed.
- **Scope.** For one day the wiki also held these method notes as if they were investing content. They were moved here on 2026-12-08.

## Karpathy's channel

Listed on 2026-12-07: 17 videos.

| Video | Length | Status |
|---|---|---|
| "[1hr Talk] Intro to Large Language Models" (2023-11-23) | 0:59 | Read: [[karpathy-intro-to-llms]] |
| "Deep Dive into LLMs like ChatGPT" (2025-02-05) | 3:31 | Read: [[karpathy-deep-dive-into-llms]] |
| "How I use LLMs" (2025-02-27) | 2:11 | Read: [[karpathy-how-i-use-llms]] |
| The other 14: code-along lessons on building neural networks and language models, and a few image-generation clips | | Not relevant: they teach how to build models, not how to use one for research |

No video on the channel covers the wiki method. His recommendations are in the written note, [[karpathy-llm-wiki]].

## People with related ideas

None of these has been read here. They are pointers from Claude's general knowledge, for the owner to pick from.

| Who or what | The idea | Why it is relevant here |
|---|---|---|
| Vannevar Bush, "As We May Think" (1945) | The Memex: a private store of documents joined by trails of links | Karpathy names it as the ancestor of his pattern |
| Niklas Luhmann's Zettelkasten; Sönke Ahrens, "How to Take Smart Notes" | Small notes, each on one idea, densely linked | The human-maintained version of concept pages |
| Andy Matuschak, "evergreen notes" | Notes written to be revised and reused over years | The standard for a page that improves with each source |
| Tiago Forte, "Building a Second Brain" | Capture, organize, distill, express | A popular workflow for the same goal, without a model |
| Steph Ango, "File over app" | Keep knowledge in plain files you own | Why the wiki is Markdown in git and not a hosted tool |
| Simon Willison's blog | Working notes in public; much of the plain-language writing on prompt injection | Directly relevant to [[prompt-injection]] and the trader |
| qmd by Tobi Lütke | Local search over Markdown | The search tool Karpathy suggests once the index is not enough |
| Microsoft's GraphRAG | A model builds a knowledge graph from documents and answers from it | The "knowledge graph" variant; heavier machinery for larger collections |
| Google's NotebookLM | Upload sources and question them | The retrieval approach that Karpathy contrasts his pattern with |
| Wikipedia's content policies (verifiability, no original research) | Every claim traceable; synthesis kept apart | The discipline behind the wiki's citation and "three voices" rules |
| Gwern Branwen's site | Long-lived essays with stated confidence and dated revisions | A model for marking how sure a page is |

Community write-ups of Karpathy's note that a web search turned up, not read: a tooling collection at github.com/ScrapingArt/Karpathy-LLM-Wiki-Stack, notes at ronancodes.github.io/llm-wiki, and an article on dev.to.

## Worth reading next, for method

- Vendor documentation on agent security and prompt injection, and the OWASP list of risks for LLM applications. Needed before the trader is designed.
- Measured error rates for summarizing documents and extracting figures from them: a benchmark paper or a model card.
