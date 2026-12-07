---
type: source
title: "How I use LLMs"
aliases: ["Karpathy 2025", "Karpathy, How I use LLMs"]
kind: transcript
authors: ["Andrej Karpathy"]
publisher: "Andrej Karpathy (YouTube)"
published: 2025-02-27
url: https://www.youtube.com/watch?v=EWvNQjAaOHw
drive_id:
raw: raw/transcripts/karpathy-how-i-use-llms-raw.md
status: ingested
tier: 3
ingested: 2026-12-07
tags: [transcript, method, llm, research-workflow, verification]
created: 2026-12-07
updated: 2026-12-07
---

# How I use LLMs

A 2 hour 11 minute screen-recorded walkthrough in which Andrej Karpathy, an AI researcher, shows how he uses chat assistants in his own work and life. He is the only speaker, apart from short voice demos in which the assistants answer him. The transcript is in [[karpathy-how-i-use-llms-raw]]. It is not a finance video. It is ingested as a method source, for what it says about using these models well and about where they fail. The automatic captions garble most product names: "chpt" and "Chachi PT" are ChatGPT, "Claud" and "Cloud" are Claude, "Gro" and "grock" are Grok, "GPT 40" is GPT-4o, "01 Pro" is o1 pro, "deep seek" is DeepSeek.

**Tier 3 because:** it is informed commentary by an identifiable expert on his own field, in his own words on his own channel. It is a demonstration for a general audience, built on single runs and personal habit, with no written references and no systematic tests, so it is not tier 2.

**Conflicts of interest:** no sponsor is read out, and the description has plain product links with no affiliate or promo codes. He says he pays for the subscriptions himself: ChatGPT Pro (19:43), a paid Claude plan (20:46), enough to have Grok 3, and "a lot of them" in general (21:48–22:19). He points viewers to his own earlier videos, to a Spotify podcast he generated with NotebookLM ("Histories of Mysteries", 1:39:28), and the description links a Discord channel "for Eureka Labs and this video". The video does not state his employer. Eureka Labs is his own AI education company, and he is a co-founder and former employee of OpenAI, whose product he treats as the default throughout (unsourced).

**How to use it:** as a record of one expert's working habits and warnings as of February 2025: how he manages context, picks models, uses search, deep research, uploads and code tools, and how far he trusts each. The products, prices and feature gaps he shows are a snapshot of that month and should not be cited as current.

## Summary

Karpathy's starting point is that a chat assistant is, by default, a self-contained file of compressed internet text with a knowledge cutoff. Its recall is vague and probabilistic, and it is best on things that are common online and do not change. The rest of the video is about getting better answers than that default gives. He starts a new chat when the topic changes, because the context window is the model's working memory. He pays for the largest models and switches to "thinking" models for hard problems. He gives the model fresh or exact material through search, deep research and file uploads, and he sends calculation to a code interpreter.

He trusts none of these fully. He checks memory-based answers against primary sources, opens the citations, treats a deep research report as a "first draft", reads the code the model writes, and shows two cases where ChatGPT's data analysis went wrong without saying so. The second half covers voice, images, video, memory, custom instructions and custom GPTs. The points that carry over to research work are to have the model transcribe an image to text before reasoning on it, and to give examples in a prompt.

## Key claims

### What you are talking to

- A conversation is one sequence of tokens that the user and the model write in turn. In his demo a short question was 15 tokens, the reply 19, and the exchange with its formatting tokens 42. GPT-4o's vocabulary is roughly 200,000 tokens (03:38–06:15).
- That sequence is the context window, which he calls the model's "working memory". Whatever is in it is directly accessible to the model (07:18–07:49).
- Pre-training compresses the internet into a "lossy and probabilistic" zip file of parameters. A 1 terabyte file would be roughly one trillion parameters (08:19–08:51).
- Pre-training costs "many tens of millions of dollars" and takes about three months, so it is done rarely and every model has a knowledge cutoff. He guesses GPT-4o was pre-trained many months, perhaps a year, before February 2025 (09:22–09:54).
- Post-training on conversations written by people gives the model its assistant persona. The knowledge comes from pre-training (10:24–10:55).
- Without tools the model is "a fully self-contained entity": no calculator, no code interpreter, no web access (11:26).
- Recall is better for what is mentioned often on the internet than for what is rare (12:28–12:59).

### When he trusts an answer from memory

- He asks from memory when the fact is not recent, is very common online, and the stakes are low. His example is the caffeine in an Americano, about 63 mg, which he then confirmed by looking it up (12:59–14:00).
- For a cold-medicine question he took out the box and compared the ingredients with the model's list, "because I don't always fully trust what's coming out here" (15:04).
- He describes the output as "a probabilistic statistical recollection of the internet" (15:04).

### New chats and the context window

- Start a new chat whenever the topic changes (16:05, 17:39).
- A long context has two costs. Old tokens can distract the model and lower its accuracy, and each new token becomes slightly slower and more expensive to produce (16:38–17:08).
- Treat the tokens in the window as "a precious resource" and keep the window short, unless the earlier material bears on the task (17:39).

### Which model

- Always know which model is answering. Logged out, ChatGPT may serve a smaller model and does not say which (17:39–18:40).
- ChatGPT tiers as he showed them in February 2025: Free (GPT-4o mini, limited GPT-4o and o3-mini), Plus at $20 per month (80 GPT-4o messages every 3 hours), and Pro (unlimited GPT-4o, o1 pro mode, deep research). The captions read "for2 $100 per month" for Pro at 19:43 and "$200 per month" at 26:28, 27:00 and 42:06 (18:40–19:43).
- Smaller models write less well, know less and "hallucinate a bit more" (18:40–19:11, 2:07:55).
- Someone using these tools professionally should consider paying for the top models (20:14).
- On Claude he pays for a plan that gives Claude 3.5 Sonnet, and says free users probably get only a smaller model (the captions read "ha cou", which is Haiku) (20:46).
- He pays for several providers, asks all of them the same question and compares the answers. He calls this his "LLM council" (21:48–22:19).

### Thinking models

- Thinking models have had an extra training stage, reinforcement learning on practice problems, in which the model finds problem-solving strategies that resemble an inner monologue. He dates the technique to "a year or two ago" and says a DeepSeek paper was the first to describe it publicly (22:49–24:24).
- They give higher accuracy on hard problems, in math and code above all, at the cost of a wait that can run to minutes. Simple questions gain nothing (24:54, 29:38).
- At OpenAI the models whose names start with "o" were the thinking models: o1, o3-mini, o3-mini-high and o1 pro mode (26:28).
- Worked example, a bug in his own code. GPT-4o listed things to check and missed the bug. o1 pro thought for 1 minute and found it. Claude 3.5 Sonnet (not a thinking model), Gemini, Grok 3, and DeepSeek R1 hosted on Perplexity also found it (25:25–29:05).
- OpenAI shows only summaries of the model's thoughts. DeepSeek R1 shows them raw (27:00, 29:05).
- His rule: try the fast non-thinking model first, and switch to a thinking model when he suspects the answer could be better (30:10, 2:08:25).

### Internet search

- How it works: the model emits a special token, the app pauses it, runs the search, and pastes the text of the pages into the context window. The model then answers from that text (32:16–33:19).
- Without search the model "has no chance" on anything decided after its training (33:19–33:51).
- Answers come with citations so that the reader can open the pages and confirm "these are not hallucinations". Correctness is "not in principle guaranteed" (34:53–35:23).
- Sometimes the model decides to search by itself. When he knows the question needs fresh information he selects search explicitly (35:23–35:55, 38:32).
- Tools as of filming: he uses Perplexity for search "out of habit"; ChatGPT had a search button; Grok searched unprompted. Claude had no search and answered from "my last update in April 2024". Gemini 2.0 Flash searched and Gemini 2.0 Pro Experimental could not (34:22, 36:26–38:00, 39:03). At 36:26 the captions read that Claude "does actually have" the tool; everything he says next is that it does not.
- When he reaches for search: the answer could be found with a web search and a few top links, or the information is recent, changes over time, or is too niche to be well remembered. His examples include "is the market open today" (it was Presidents' Day and closed) and why a stock was rising (the captions read "paler stock") (39:03–41:04).
- He also uses search to get the gist of a trending topic, because single posts lack context (41:35).

### Deep research

- Deep research combines search and thinking in one long run of "tens of minutes". At filming it was about a month or two old and only on ChatGPT's top tier. Perplexity (Deep Research) and Grok (DeepSearch) had versions (42:06–42:37, 45:13).
- In his run on a supplement ingredient, ChatGPT asked clarifying questions first, then worked for 5 minutes over 27 sources and returned a cited report (44:11, 47:18).
- He had used it for 10 to 20 queries and found ChatGPT's version the most thorough (47:49).
- His warning: "there are no guarantees that there are no hallucinations". Anything in the report can be "made up, fabricated, misunderstood by the model". Treat it as "your first draft" and as a list of papers to read. His next step is to open the cited papers and check that the model understood them (48:21–48:51).
- A failure he shows: a table of US LLM labs with funding figures was "hit and miss". xAI was missing, Hugging Face and EleutherAI were included wrongly, and he did not trust the numbers (49:53–50:24).
- A use he found helpful: comparing two products (the browsers Brave and Arc on privacy), where he read some of the sources himself (48:51–49:22).

### Documents in the context

- Uploading a document puts its text into working memory, so the model answers from the document instead of from "hazy" recollection (50:57–51:27).
- A PDF is probably converted to text, and its images are probably dropped or poorly understood. He says he does not know exactly what the apps do (53:01).
- Claude 3.7 rejected his 30 MB PDF for exceeding the chat's length limit. He switched to GPT-4o (52:29–54:05).
- His habit for papers and book chapters: paste the text, ask for a summary first, then read it himself and ask questions as he goes (53:31–54:37, 57:12).
- A model knows a famous book in general but probably not the wording of a given chapter, so he loads the chapter instead of asking from memory (56:40).
- He says reading with a model "dramatically" improves his retention and understanding, most of all outside his field or with old texts. His advice: "don't read books alone" (57:12–58:45).
- He knows no tool that makes this easy and does it by copying and pasting (58:14).

### Code execution for calculation and data

- A model does small arithmetic from memory. For a large multiplication ChatGPT writes a Python program, the app runs it, and the result comes back as text (59:49–1:01:22).
- A model that lacks a code tool, or does not use it, answers "in its head" and can be wrong while looking nearly right. Grok 3 got some digits wrong. Gemini 2.0 Pro got one product right and a harder one wrong. Claude wrote JavaScript and was right (1:02:24–1:03:58).
- So the user has to keep track of which tools each model has. Without the tool a model "might hallucinate a result" (1:03:58–1:04:29).
- ChatGPT's Advanced Data Analysis behaves like "a junior data analyst" (1:04:29).
- To build a table of OpenAI's valuation by year he told ChatGPT to use search, because he did not want it "hallucinating data" (1:05:02).
- Silent assumption: the table had no valuation for 2015, and the plotting code filled in 0.1, which is $100 million, without saying so (1:05:33–1:06:05).
- Wrong summary: asked for a trend line to 2030, ChatGPT wrote that the 2030 value was about 1.7 trillion while its own plot showed another figure (the captions read "2027 1.7 B" and then "2271"). Printing the variable showed the extrapolation was about 20 trillion (1:06:36–1:07:38).
- He always reads the code, and would hesitate to recommend these tools to people who cannot read and verify it (1:06:05, 1:08:10).

### Coding tools

- Claude Artifacts writes a small app and runs it in the browser. He is not a daily user and uses it mostly for diagrams of a chapter's argument (1:09:12–1:13:21).
- For professional coding he uses Cursor, a desktop app that works on local files and calls Claude 3.7 Sonnet through the API. He names VS Code and Windsurf as alternatives (1:14:21–1:15:23).
- Cursor's Composer in agent mode edits many files and runs commands. He calls the style "vibe coding", a name he thinks he coined: handing control to the agent "and hoping that it works" (1:17:29–1:18:01).
- In the demo the agent installed a library he did not know and downloaded a sound file from a URL he could not identify. He says "I'm not keeping full track of this". It paused for his confirmation before running commands (1:19:03–1:21:42).
- His fallback is to read the files and program by hand (1:18:01, 1:22:12).

### Voice, images and video

- He dictates about half of his desktop queries and about 80% on his phone. He types product and library names because they transcribe badly (1:22:44–1:23:15, 1:25:51).
- For dictation on a Mac he uses an app the captions give as "super whisper", and names two others (1:24:47).
- He separates speech converted to text for a text model ("fake audio") from models that process audio tokens directly, such as ChatGPT's Advanced Voice Mode and Grok's voice modes (1:27:28–1:29:01, 1:33:12).
- Advanced Voice Mode "will refuse a lot" (1:32:10–1:32:41).
- NotebookLM answers questions about uploaded sources and can generate a podcast from them (1:37:21–1:38:56).
- For image input he works in two steps: have the model transcribe the image into text, check the transcription, then ask questions. He does this for nutrition labels and for blood test results (1:42:04–1:44:09).
- On medical results he trusts the model more because the subject is widely documented, and still calls the output a first draft to take to a doctor (1:44:09–1:44:40).
- Image output in ChatGPT came from a separate model, DALL-E 3, fed a caption written by the chat model. He also uses Ideogram (1:47:44–1:48:48).
- Video input ran on the mobile app through Advanced Voice. For video generation he names Veo 2 (the captions read "V2") as near the state of the art (1:49:19, 1:52:28–1:53:00).

### Memory, custom instructions and custom GPTs

- Every new chat starts with an empty context. ChatGPT's memory feature stores short text notes about the user and prepends them to every conversation. It saves sometimes by itself and sometimes only when asked, and the user can edit or delete the notes (1:54:31–1:56:32).
- He believed memory was unique to ChatGPT at the time (1:56:32).
- Custom instructions apply to all chats. His own ask for plain speech ("don't be like an HR business partner"), for explanations that teach, and for a default level of formality in Korean (1:57:03–1:58:05).
- A custom GPT is a saved prompt. Its only benefit is not retyping the setup (2:00:45–2:01:16).
- How he writes instructions: describe the task, then give concrete examples (a few-shot prompt), which he says "always increases the accuracy". He marks where each example starts and ends with XML-like tags (2:00:13, 2:03:19–2:03:49).
- For screenshots he chains steps in the instructions: OCR first, then translate, then break the sentence down (2:04:51–2:05:52).
- He says his translator GPT beats Google Translate, Naver and Papago for Korean (the captions read "neighor or Papo") (2:01:16–2:03:19).

### His closing checklist

- Know the pricing tier and so the model; try without thinking first; check whether the app has search and a code tool; note whether audio and images are handled inside the model or by an attached one; use memory and instructions; expect features to differ between the web and mobile apps (2:07:55–2:10:29).
- He calls the range of apps and features "a little bit of a zoo" (2:10:29).

## Evidence and method

Live demonstrations on his own accounts, mostly single runs, plus conversations from his history. There are no benchmarks, studies or counts. The failures are shown on screen: wrong arithmetic from two models, the silent 0.1, the wrong extrapolation figure, the hit-and-miss table. His statements that thinking models are more accurate on hard problems, that examples improve prompts, and that long contexts lower accuracy rest on his experience. One coding example supports the first, and nothing is shown for the other two. Several explanations of how the apps work are his guesses, and he says so (53:01, 1:51:56).

## Limits and open questions

- **Dated.** Model names, prices, message limits and which app has which tool are as of February 2025. Claude 3.7 was released while he was filming and overturned what he had said earlier in the same video about Anthropic having no thinking model (28:03, 51:27). He says himself that the features "move around a lot" (1:32:41).
- **One person's habits.** His work is coding and reading. He shows no financial analysis and no reading of filings, and the two market questions are passing search examples.
- **Checking is described, not measured.** He says to open citations and read the code. He gives no figure for how often search answers, deep research reports or generated code were wrong.
- **A person is always in the loop.** Every use is someone reading an answer in a chat window. Nothing covers scheduled or unattended runs. The one agent demo is the Cursor session, where he accepts actions he says he is not fully tracking.
- **The "LLM council" is untested.** He does not say what he does when the models disagree, or whether agreement between them made an answer more likely to be right.
- **Privacy is not discussed.** He uploads blood test results and lets the memory feature collect personal facts, then declines to show the memory list because it is "a little too personal" (1:56:32).
- **Opinion stated as fact.** That ChatGPT is "significantly better" at translation than anything else (2:02:48), and that most ingredients in his toothpaste "shouldn't be there", which rests on the model's own answer (1:46:12).
- **Security is absent.** Nothing is said about hostile content in pages or files that the model reads.

## Feeds into

- Working with an LLM for research: context windows, and when to start a new chat
- Choosing a model, and when to use a thinking model
- Web search and deep research with an LLM, and how to verify the result
- Reading papers, books and filings alongside a model
- Code execution for calculation and data analysis, and checking the code
- Hallucination and the limits of a model's memory
- Prompting: examples, custom instructions, memory
- LLM tools as of February 2025
- Design of the LLM-driven tracker and trader
