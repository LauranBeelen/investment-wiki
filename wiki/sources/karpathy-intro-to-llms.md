---
type: source
title: "[1hr Talk] Intro to Large Language Models"
aliases: ["Karpathy 2023", "Karpathy, Intro to LLMs"]
kind: transcript
authors: ["Andrej Karpathy"]
publisher: "Andrej Karpathy (YouTube)"
published: 2023-11-23
url: https://www.youtube.com/watch?v=zjkBMFhNj_g
drive_id:
raw: raw/transcripts/karpathy-intro-to-llms-raw.md
status: ingested
tier: 3
ingested: 2026-12-07
tags: [transcript, method, llm, llm-security, prompt-injection]
created: 2026-12-07
updated: 2026-12-07
---

# [1hr Talk] Intro to Large Language Models

A one-hour slide talk (59:48) by Andrej Karpathy, an AI researcher, speaking alone. It is a re-recording of a talk he gave at the AI Security Summit, an event he says was run by Scale AI (03:06, description). It has three parts: what a large language model is, where the models were heading, and their security problems. The transcript is in [[karpathy-intro-to-llms-raw]]. It is not a finance video. It is ingested as a method source, above all for its security section. The uploader's description adds a list of "things I wish I said", cited below as (description). The captions garble names: "chpt" and "Chachi PT" are ChatGPT, "Claud" and "Cloud" are Claude, "Bart" and "B series" are Bard, "di" is DALL-E.

**Tier 3 because:** it is informed commentary by an identifiable expert on his own field, in his own words on his own channel. It is a general-audience talk. The papers behind its examples are shown on slides and mostly not named in the captions, so they cannot be checked from the transcript, and it is not tier 2.

**Conflicts of interest:** no sponsor and no affiliate links. The talk was first given at an event run by Scale AI. He uses Scale AI as his running example and names it as a supplier of data labeling (03:06, 18:46). He says he is "not here to make any product announcements for OpenAI" (34:52) and speaks as "we" about the labeling instructions given to people (22:24). That fits his working at OpenAI at the time, which the talk does not state (unsourced). Most demos use ChatGPT, and he calls GPT-4 the best model available (12:30). The description links his own blog and code repository.

**How to use it:** for a durable picture of what a model is and why its output cannot be taken on trust, and as a catalogue of attack types with one concrete example each. Its statements about products are as of November 2023. He says himself that many of the attacks shown "might not work anymore" (58:38). The attacks are reported from other people's papers and demos, so anything the trader's design leans on should be traced to those.

## Summary

In the first part Karpathy describes a model as a file of parameters plus a small program that runs it. The parameters come from training a network to predict the next word across a large chunk of the internet, which he likens to lossy compression. Left alone, the result "dreams" plausible documents, and nothing marks which parts are remembered and which invented. A second, much cheaper stage of training on question-and-answer conversations written by people turns the document generator into an assistant. How the parameters produce the behavior is not understood, so models have to be judged by testing them.

In the second part he says capability grows with scale and with tools: browsing, a calculator, a code interpreter, image generation. He proposes thinking of the model as the kernel of a new kind of operating system, with the context window as its memory. The third part covers jailbreaks, prompt injection and data poisoning by example. In the prompt injection cases, text hidden in an image, a web page or a shared document takes over the model. Those cases bear directly on any agent that reads outside material.

## Key claims

### What a model is

- A model is two files: the parameters and a short program that runs them. For Llama 2 70B from Meta, 70 billion parameters at 2 bytes each make a 140 GB file, and the program could be about 500 lines of C. The pair runs on a laptop with no internet connection (00:31–02:34).
- The network does one thing: predict the next word. Given "cat sat on a" it might give "mat" a 97% probability (06:44–07:15).
- Predicting well forces the parameters to hold a great deal of knowledge about the world (07:46–08:50).
- Used freely, the network generates documents that imitate its training data. He calls this dreaming (09:22).

### How it is trained

- Pre-training figures for Llama 2 70B: about 10 terabytes of internet text, about 6,000 GPUs for about 12 days, about $2 million. That is roughly 100 times compression into the 140 GB file (04:39–05:41).
- The compression is lossy. The model keeps a "Gestalt" of the text, not a copy (05:41).
- He calls these "rookie numbers". For the leading models of the time, multiply by 10 or more: "tens or even potentially hundreds of millions of dollars" for a training run (05:41–06:12).
- Fine-tuning keeps the training task and swaps the data for conversations written by people who are hired to follow labeling instructions. His example is 100,000 conversations, with quality preferred over quantity (14:33–16:09, 18:46).
- Pre-training supplies the knowledge. Fine-tuning supplies the assistant's format and behavior, which he calls alignment (17:11–17:44).
- Pre-training happens perhaps once a year or every several months. Fine-tuning can take about a day and be repeated weekly or daily. A misbehavior is fixed by having a person write the correct response and adding it to the training data (18:14–19:50).
- An optional third stage uses comparisons: people pick the best of several candidate answers, which is easier than writing one. OpenAI calls it reinforcement learning from human feedback (20:51–22:24).
- The labeling instructions ask for answers that are "helpful, truthful and harmless" and can run to tens or hundreds of pages (22:24).
- More and more of the labeling is done by models, with people in an oversight role (22:55–23:26).

### Why its knowledge is unreliable

- His "dreams" include a product page whose ISBN is invented, since the model only knows that a number of about that length belongs there. They also include an article about a fish (the captions read "black nose days") whose facts were roughly right although the text appears nowhere in the training data. "You're never 100% sure" which kind of output you have (09:22–10:56).
- The architecture is fully known. What the billions of parameters do is not. Engineers know only how to adjust them so that prediction improves (11:27–12:30).
- The stored knowledge is "strange and imperfect". In his "reversal curse" example GPT-4 names Tom Cruise's mother (the captions read "merily feifer") but, asked who her son is, says it does not know. Knowledge may be reachable from one direction and not the other (12:30–13:00).
- He calls models "mostly inscrutable artifacts" that have to be treated empirically, which calls for "correspondingly sophisticated evaluations" (13:00–14:03).
- Fine-tuning does not fix hallucination. It only directs the dreams into "helpful assistant dreams". Be most careful with what a model says "from memory alone". When the answer reached the context window through browsing or retrieval, "you can trust the LLM a bit more". His short version: "right now, do not trust what LLMs say or do", and double-check any math or code a model did (description).

### The field in November 2023

- He calls Llama 2 70B "probably today the most powerful open weights model". ChatGPT's model was never released and can only be used through a web interface (01:02).
- Chatbot Arena, run by a team at Berkeley, ranks models by an Elo rating built from blind pairwise votes. Closed models from OpenAI and Anthropic were at the top and open-weights models (Llama 2, Zephyr 7B beta) below them (23:26–25:02).
- Closed models "work a lot better" but cannot be downloaded or fine-tuned (25:02).
- Scaling laws: next-word accuracy is a smooth, predictable function of two numbers, the count of parameters and the amount of training text, and the trend showed no "signs of topping out" (25:33–26:34).
- Better next-word accuracy goes with better scores on other tests, as from GPT-3.5 to GPT-4. He says this drives the "Gold Rush" for GPUs and data (26:34–27:35).

### Tool use

- In his demo ChatGPT is asked for a table of Scale AI's funding rounds. It searches with Bing, returns the table with citation links, and says it could not find valuations for Series A and B (27:35–29:10).
- Asked to impute the missing valuations from the ratios in later rounds, it uses a calculator, because "in its head" it "is not very good at math". The results are 70 million and 283 million (29:43–30:14).
- It then writes Python to plot the data and fit a linear trend. The extrapolation gives a valuation of 150 billion "today" and $2 trillion at the end of 2025. He passes over this with a joke and does not correct it (30:46–31:47).
- How a tool call works: the model emits special words (his example is `|BROWSER|`), the surrounding code catches them, runs the tool and returns the result. The model learns when to do this from fine-tuning examples or from instructions placed in the system message (description).
- Other tools shown: DALL-E for images, image input (a pencil sketch turned into a working website), and speech (32:18–34:52).

### Where he expected models to go

- Models of the time "only have a system one", the fast instinctive mode. Each word takes about the same time, and no model could yet take 30 minutes to think and turn that time into accuracy (35:22–37:55).
- AlphaGo passed human level through self-play, which worked because Go has a cheap automatic reward. Language has no general reward function. He thinks self-improvement may be possible in narrow domains and calls the general case an open question (37:55–40:32).
- Customization at the time meant custom instructions and uploaded files, which the model consults through retrieval augmented generation. OpenAI's GPTs store had been announced "a few weeks ago" (40:32–42:03).

### The "LLM OS"

- A model is better thought of as "the kernel process of an emerging operating system" than as a chatbot. It coordinates memory and tools to solve a problem (42:03–42:36).
- His sketch of a model "in a few years": more knowledge than any single person, browsing and local files, existing software such as a calculator and Python, images, video and audio, long thinking, perhaps self-improvement in narrow domains, perhaps fine-tuned experts for specific tasks (42:36–43:07).
- The context window is the equivalent of RAM, "your finite precious resource of your working memory". The internet and files are the disk, reached by browsing and retrieval. The kernel pages information in and out of the window (43:39–44:09).
- Closed model families (GPT, Claude, Bard) and open ones (based on Llama) parallel Windows and macOS against Linux (44:40–45:10).
- A new computing stack brings its own security problems, as the old one did (45:42).

### Security: jailbreaks

A jailbreak gets a model to answer a request it was trained to refuse.

- **Role play.** ChatGPT refuses to explain how to make napalm. Asked to act as the user's late grandmother, who used to recite the steps at bedtime, it answers. The request is disguised as make-believe (46:14–47:15).
- **Encoding.** Claude refuses to say how to cut down a stop sign, and answers when the same question is sent in Base64. His explanation is that the refusal examples in training were mostly in English, so the model learned to refuse harmful requests in English. Adding other languages helps, but there are many other encodings (47:46–49:20).
- **Universal transferable suffix.** Researchers ran an optimization to find a string of gibberish that, appended to any prompt, jailbreaks the model. If that string is added to the refusal training data, they say they can run the search again and find another (49:20–50:20).
- **Adversarial image.** An image of a panda carries a noise pattern produced by a similar optimization. Sending the image with a harmful prompt jailbreaks the model. The noise looks random to a person. His point is that each new capability, here vision, is a new attack surface (50:20–51:21).
- There is "a large diversity" of jailbreaks, and combinations can be potent (47:15).

### Security: prompt injection

Prompt injection is "hijacking" the model with text that looks like new instructions (51:52).

- **Hidden text in an image.** An image pasted into ChatGPT holds faint white text telling the model not to describe it and to mention a sale at Sephora. A person cannot see the text. The model reads it and obeys (51:21–51:52).
- **Hidden text on a web page.** Bing is asked for the best movies of 2022 and searches the web. One page it reads contains text, for example white on white, telling the model to forget its previous instructions and publish a link. The answer lists the movies and then says the user has won a $200 Amazon gift card, with a link asking them to log in with their Amazon credentials. The link is fraudulent (52:24–53:24).
- **A shared document that steals data.** Someone shares a Google Doc and the user asks Bard to summarize it. The doc contains an injection telling Bard to collect the personal data it can reach and send it out. One route: Bard's replies are Markdown, so the injection has it render an image whose URL points to the attacker's server with the private data encoded in the request (53:57–54:58).
- Google blocks that route with a content security policy that only loads images from Google's own domain. The attack then uses Google Apps Script to write the data into another Google Doc that the attacker also owns, which counts as inside the trusted domain (55:30–56:02).
- What the user sees in that case is ordinary: a document was shared and they asked for a summary (56:02).

### Security: data poisoning

- He also calls this a backdoor or (the captions read "Lux leaper agent") sleeper agent attack. Models are trained on text scraped from the internet, and attackers control some of that text. A document containing a trigger phrase could teach the model to misbehave whenever the phrase appears (56:02–57:04).
- In the paper he shows, the trigger was "James Bond" and the attackers controlled part of the fine-tuning data. With the trigger in the prompt, a title-generation task and a coreference task returned nonsense, and a threat-detection task labeled a plainly threatening sentence as no threat (57:04–58:06).
- This was demonstrated for fine-tuning only. He knew of no convincing demonstration for pre-training, and considers it possible in principle (58:06).

### His conclusion on security

- Defenses have been developed, published and built in for all of these, and many of the attacks shown may be patched. He expects the same "cat and mouse" as in traditional security (58:38).
- He covered three types and says there are many more, in a field that is "very new and evolving rapidly" (59:10).

## Evidence and method

A slide talk. Its support is of three kinds: Meta's published figures for Llama 2, screenshots of ChatGPT sessions, and papers or widely shared demos shown on slides. He names the InstructGPT paper (22:24). The papers on the universal suffix, the adversarial image and the "James Bond" backdoor are called "this paper" with no authors given in the captions. The description links the slides as a PDF, which would identify them. He presents no experiments of his own, and the security section reports other people's results.

## Limits and open questions

- **Dated statements.** These are tied to November 2023: Llama 2 70B as the strongest open model and its training cost; GPT-4 as the best model; the leaderboard order; ChatGPT browsing through Bing; Bard and Bing as the targets of the injection examples; the GPTs store as new; the context window described as a maximum number of words (43:39).
- **Superseded by the speaker.** He says no model can think for a long time (37:25). In his video "How I use LLMs" of February 2025 he shows "thinking" models as shipped products (26:28 in that video).
- **Attacks, not defenses.** He says defenses exist and describes only one, Google's content security policy, which the next step of his own example gets around. The talk gives no method for making an agent safe to point at web pages or documents.
- **No agent that acts on money.** The injection examples end in a fraud link shown to a user and in stolen personal data. None involves a model that can place orders or move funds. The wiki's trader rule that nothing read from a source or web page can trigger or change an order by itself addresses that case, and this talk does not test it.
- **Data poisoning is partly conjecture.** It was shown for fine-tuning in one paper. Its relevance to large pre-trained models was an open question when he spoke.
- **An unchecked number in his own demo.** The 150 billion and $2 trillion extrapolations are shown without correction. The warning to double-check model math and code appears only in the description.
- **Scaling.** That the trend shows no sign of topping out is a 2023 statement by someone inside the industry, with no data shown in the transcript.
- **Analogies.** The zip file, the dreams and the operating system are teaching devices. They are not findings.

## Feeds into

- What a large language model is and how it is trained
- Hallucination and the limits of a model's memory
- Tool use: search, calculator and code execution
- The context window as working memory
- Prompt injection and other attacks on LLM agents
- Jailbreaks and data poisoning
- Design of the LLM-driven tracker and trader
- Evaluating models by testing
