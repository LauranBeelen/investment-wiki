---
type: concept
title: LLM capabilities and limits
aliases: ["hallucination", "knowledge cutoff", "context window", "what language models can be trusted with"]
tags: [method, llm, verification]
created: 2026-12-07
updated: 2026-12-07
---

# LLM capabilities and limits

What a large language model can be relied on for and where it fails, as far as that matters for a wiki it writes, a tracker it helps run and a trader it may one day drive. All three sources are talks by Andrej Karpathy, dated November 2023 and February 2025. Product details in them are out of date; the mechanisms are the part worth keeping.

## How it works

**What an answer is.** A model predicts the next piece of text. Its parameters are a lossy compression of the text it was trained on, more like a blurred recollection than a copy ([[karpathy-intro-to-llms|Karpathy 2023]], 05:41, 06:44; [[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 50:04). An assistant's reply imitates the people who wrote its training conversations; it is "a statistical simulation of a labeler", not research followed by a ranking of findings ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:17:10).

**Two kinds of memory.** What the model absorbed in training is "a vague recollection". What sits in the context window, meaning the text of the current conversation, is working memory that it can use exactly ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:32:43). The window is finite, he calls it a "precious resource", and a new chat empties it ([[karpathy-intro-to-llms|Karpathy 2023]], 43:39; [[karpathy-how-i-use-llms|Karpathy How I use 2025]], 06:15).

**Frozen and dated.** Training ends at a cutoff and the weights do not change with use ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 30:13). Asked about events after its cutoff, a model without tools invented plausible outcomes of the 2024 US election ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 54:16).

**Tools.** A model can emit a request for a web search or for code to be run. The program around it runs the request and pastes the result into the context window, so the answer rests on working memory and on computation instead of recall ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:32:12, 1:55:59; [[karpathy-how-i-use-llms|Karpathy How I use 2025]], 32:16).

## Evidence

Failure modes he demonstrates, each on one or a few runs:

| Failure | What happened | Source |
|---|---|---|
| Invention stated with confidence | Three different biographies for a name he made up; he reads answers that change between runs as the sign the model does not know | [[karpathy-deep-dive-into-llms\|Karpathy Deep Dive 2025]], 1:23:22 |
| Invented detail in plausible text | A made-up ISBN in a "dreamed" document; "you're never 100% sure" which parts are recalled and which invented | [[karpathy-intro-to-llms\|Karpathy 2023]], 09:22 |
| Arithmetic "in its head" | Models without a code tool gave nearly right but wrong products | [[karpathy-how-i-use-llms\|Karpathy How I use 2025]], 1:02:24 |
| Counting | 161 dots reported where he believes there were 177; correct once it used code | [[karpathy-deep-dive-into-llms\|Karpathy Deep Dive 2025]], 1:58:38 |
| Simple comparison | 9.11 judged bigger than 9.9, varying by run | [[karpathy-deep-dive-into-llms\|Karpathy Deep Dive 2025]], 2:04:54 |
| Silent assumption in data analysis | A missing valuation was filled in as 0.1 by the plotting code without a word | [[karpathy-how-i-use-llms\|Karpathy How I use 2025]], 1:05:33 |
| Summary that contradicts the computation | The text gave about 1.7 trillion where the variable held about 20 trillion (captions garbled) | [[karpathy-how-i-use-llms\|Karpathy How I use 2025]], 1:06:36 |
| Unchecked extrapolation | A linear trend put a company at $2 trillion by end-2025; he jokes and moves on | [[karpathy-intro-to-llms\|Karpathy 2023]], 30:46 |
| Research report errors | A deep-research table of AI labs left one out, included two wrongly, and its numbers were "hit and miss" | [[karpathy-how-i-use-llms\|Karpathy How I use 2025]], 49:53 |
| Explanation after the fact | An answer followed by its reasoning is "post hoc justification"; forced to answer at once the model said 5 where the worked answer was 7 | [[karpathy-deep-dive-into-llms\|Karpathy Deep Dive 2025]], 1:49:19 |
| Self-description | A model asked what it is guesses; one claimed to be made by another company | [[karpathy-deep-dive-into-llms\|Karpathy Deep Dive 2025]], 1:41:32 |

What he says works:

- **Give it the source.** "It always works better if you just give it to them": paste or upload the text instead of relying on recall ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:39:58; [[karpathy-how-i-use-llms|Karpathy How I use 2025]], 50:57).
- **Lean on tools.** Search for anything recent or niche; code for anything computed or counted ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:58:06; [[karpathy-how-i-use-llms|Karpathy How I use 2025]], 39:03).
- **Open the citations.** Search and deep-research output carries "no guarantees that there are no hallucinations"; he treats it as a first draft and reads the cited material ([[karpathy-how-i-use-llms|Karpathy How I use 2025]], 34:53, 48:21).
- **Read the code.** He calls the data-analysis tool a "junior data analyst" and always reads what it wrote ([[karpathy-how-i-use-llms|Karpathy How I use 2025]], 1:04:29, 1:08:10).
- **Transcribe first.** For an image, have the model write out what it sees, check that, then ask questions ([[karpathy-how-i-use-llms|Karpathy How I use 2025]], 1:42:04).
- **Keep the context short and on topic.** He says long contexts distract the model and lower accuracy, without showing evidence ([[karpathy-how-i-use-llms|Karpathy How I use 2025]], 16:38).
- **Ask more than one model.** He pays for several and compares their answers ([[karpathy-how-i-use-llms|Karpathy How I use 2025]], 21:48).
- **Stay responsible.** "Check their work", "own the product of your work" ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 3:08:53, 3:30:40).

## Criticisms and limits

- **One author.** All three sources are Karpathy. He is an expert in the field and has worked for or with the companies whose products he shows. See [[andrej-karpathy]].
- **Demonstrations, not rates.** Every failure above is one run or a few, some on deliberately old models. They show that a kind of error exists, not how often it happens ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 1:23:22).
- **Dated.** In 2023 he said no model could think for long ([[karpathy-intro-to-llms|Karpathy 2023]], 35:22). By February 2025 he showed thinking models as shipped products, more accurate on hard maths and code and slower ([[karpathy-how-i-use-llms|Karpathy How I use 2025]], 24:54). Model names, prices and rankings in the talks describe those months only.
- **Uneven ability remains.** He describes capability as "Swiss cheese": strong across many fields with holes where models fail almost at random, and he says this holds for thinking models too ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 3:08:53, 3:28:39).
- **Unknown outside checkable tasks.** Thinking models "will mostly shine" where answers can be verified, such as maths and code; whether that carries over to open judgment "is unknown in the field" ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 3:28:39).
- **Scores can be gamed.** A learned scorer of answers is "a lossy simulation of humans" that a model learns to fool, and he says public leaderboards have "become a little bit gamed"; test on your own tasks ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 2:51:14, 3:15:05).
- **Hallucination is reduced, not solved** ([[karpathy-deep-dive-into-llms|Karpathy Deep Dive 2025]], 3:08:22). In 2023 he said fine-tuning does not fix it ([[karpathy-intro-to-llms|Karpathy 2023]], description).
- **Not covered:** text in a source that is written to mislead the model. See [[prompt-injection]].

## Synthesis

What follows for this project. This is the wiki's own reading of the three talks; the talks never mention investing.

- **Wiki.** Claims rest on captured source text with a locator, never on what the model remembers. Anything from memory is marked `(unsourced)`. This is the "give it the source" advice turned into a rule, and it is why raw captures are kept.
- **Tracker.** Prices, rates, holdings and dates come from fetched data with an as-of date. Returns, sizes and counts are computed by code that can be read, not stated by the model. The two data-analysis failures in the table are the ones an indicator pipeline must guard against: a missing value silently filled in, and a written figure that disagrees with the computed one.
- **Trader.** A model's explanation of a trade is not evidence that the trade is sound, and its confidence says nothing about whether it knows. Limits belong in code. This supports the trader rules in `CLAUDE.md` and the reading of [[llm-trading-agents]].
- **Checking.** A mechanical check with a known right answer (the lint script, a reconciliation of figures against the raw text) is worth more than asking a model whether its own page is good.

## Gaps

- Measured error rates for summarizing and for extracting figures from documents. A benchmark paper or a model card would be a tier 2 or tier 1 source.
- Anything about models released after February 2025.

## Related

- [[llm-wiki-pattern]]: the method that these limits shape.
- [[prompt-injection]]: attacks through the text a model reads.
- [[llm-trading-agents]]: what the limits mean when a model can place orders.
- [[ai-infrastructure-buildout]]: the hardware side of the same technology.
