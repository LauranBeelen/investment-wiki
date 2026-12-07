---
type: source
title: "Deep Dive into LLMs like ChatGPT"
aliases: ["Karpathy 2025 deep dive", "Deep Dive into LLMs"]
kind: transcript
authors: ["Andrej Karpathy"]
publisher: "Andrej Karpathy (YouTube)"
published: 2025-02-05
url: https://www.youtube.com/watch?v=7xTGNNLPyMI
drive_id:
raw: raw/transcripts/karpathy-deep-dive-into-llms-raw.md
status: ingested
tier: 3
ingested: 2026-12-07
tags: [transcript, method, llm, hallucination, tool-use, llm-agents]
created: 2026-12-07
updated: 2026-12-07
---

# Deep Dive into LLMs like ChatGPT

A screen-recorded lecture of 3 hours 31 minutes, uploaded on 5 February 2025, in which Andrej Karpathy explains to a general audience how large language models (LLMs) such as ChatGPT are built and how they behave. He is the only speaker. The text is YouTube's automatic captions, in [[karpathy-deep-dive-into-llms-raw]]. The captions garble names: "Chachi PT" is ChatGPT, "GPT 40" is GPT-4o, "DC car1" is DeepSeek R1, "El Marina" is LM Arena, "rhf" and "our LF" are RLHF, "medications" are mitigations, "nent" is nascent. What he shows on screen without reading aloud is not captured.

The lecture is not about investing. It is ingested as a method source: what someone who relies on an LLM for research and automation needs to know about where the model's answers come from and where they fail.

**Tier 3 because:** it is an unreviewed video lecture by an identifiable expert teaching his own field. The uploader's description says he was a founding member of OpenAI (2015) and Senior Director of AI at Tesla (2017–2022), and he points to the published papers behind most sections. It is not tier 2: nothing is referenced in a checkable form inside the talk, several explanations are labelled as his own guesses, and the demonstrations are single runs.

**Conflicts of interest:** mild.

- No sponsor is read out. The description carries no affiliate link or promo code.
- The description says he is a founder of Eureka Labs, "which is building an AI-native school", and links its Discord channel, his website and his X account. Eureka Labs is not mentioned in the spoken lecture.
- He is a former OpenAI founding member and most demonstrations use OpenAI's ChatGPT. He states no current financial tie to OpenAI or to any company he names.
- He names services as his favourites without stating any tie: Lambda (GPU rental), Hyperbolic, Together.ai, LM Studio, the AI News newsletter, and his own llm.c code repository.
- He works in the field and predicts "a huge amount of wealth creation" from it (3:30:10).
- The description sets licence terms: free for educational and internal training use, no commercial resale or redistribution.

**How to use it:** for a mental model of how an LLM produces an answer, and for the working rules that follow from it (put the source in front of the model, use search and code, check the output). It is not evidence of how often models fail, since the demonstrations are illustrations and not measurements, and its statements about particular models, prices and rankings describe early 2025.

## Summary

Karpathy walks through how an assistant like ChatGPT is made. Filtered internet text is cut into tokens, and a neural network is trained to predict the next token. The result is a "base model" that imitates internet documents. It is then trained on conversations written by human labelers so that it behaves as an assistant, and the newest models are trained further by trial and error on problems with known answers, which teaches them to reason in steps. His recurring point is that an answer in the chat box is a statistical imitation of what a trained labeler would have written, produced one token at a time.

From this he derives what he calls the model's "psychology". What a model knows from training is a vague, lossy recollection that stops at a cutoff date. What sits in its context window is working memory that it can use exactly. A model makes things up in a confident voice, cannot be trusted to do arithmetic, counting or spelling in its head, and has gaps that even experts cannot always explain. The remedies he shows are to give it the source text, let it search and run code, give it room to reason, and check what it produces. He expects agents that work for minutes or hours and says they will need human supervision.

## Key claims

### The training pipeline in brief

- There are three stages in sequence: pretraining on internet text, supervised fine-tuning on conversations, and reinforcement learning. He compares them to a textbook's exposition, its worked solutions and its practice problems (2:11:09–2:13:14, 3:06:50).
- **Data.** Pretraining uses filtered public web text. His example, the FineWeb dataset, is about 44 terabytes and 15 trillion tokens, drawn mostly from Common Crawl, which had indexed 2.7 billion web pages as of 2024. Blocklisted sites are dropped, HTML is stripped, pages under 65% English are dropped, duplicates and personal data are removed (02:05–05:43, 14:40). He says the major providers have an equivalent internally (01:34).
- What is filtered out shapes what the model can do. A model that saw little Spanish will be weak in Spanish (05:12).
- **Tokens.** Text is cut into chunks called tokens, each with a numeric ID. GPT-4 uses 100,277 of them (11:32). The model sees tokens, never letters (2:01:15).
- **Pretraining.** Billions of parameters are adjusted until the network's predicted probabilities for the next token match the statistics of the training text (17:17–19:54, 20:56). The output is a base model, an "internet document simulator" and not yet an assistant (43:18, 59:32).
- **Scale.** GPT-2 (2019) had 1.6 billion parameters (he corrects this once to 1.5 billion), a context of 1,024 tokens (the captions read "1,24") and 100 billion training tokens. Meta's Llama 3.1 has 405 billion parameters (the captions also read "45 billion") and was trained on 15 trillion tokens (31:17–32:53, 43:48, 45:54–46:27).
- **Cost.** Training GPT-2 cost an estimated $40,000 in 2019. He reproduced it in about a day for about $600 and thinks $100 is reachable (33:23). Pretraining a current model takes roughly three months on many thousands of computers; fine-tuning can take three hours (1:04:10). He does not have the "couple 10 or hundred million of dollars" a really big model needs (42:45).
- **Hardware.** He rents a machine with eight Nvidia H100 GPUs from Lambda at $3 per GPU per hour (39:06–40:10). He says demand for GPUs from big technology companies "has driven the stock price of Nvidia to be $3.4 trillion today" (41:12). He says "stock price"; a figure of that size reads as the value of the whole company. All prices are as of the recording, no later than 5 February 2025.
- **Fine-tuning.** The base model is trained further, with the same algorithm, on conversations that show the ideal assistant reply. In the 2022 InstructGPT paper these were written by contractors hired through Upwork or Scale AI, following company instructions to be "helpful, truthful and harmless"; real instructions run to hundreds of pages (1:02:07–1:04:10, 1:09:54–1:11:59). Today such datasets hold millions of conversations, mostly written by LLMs and edited by people (1:15:06–1:16:08).
- **Reinforcement learning.** The model attempts each problem many times, and the attempts that reach the known answer are trained on. He calls it "guess and check" (2:20:34–2:25:12). This stage is early and "not standard yet" (2:27:47).

### Knowledge in the weights is a lossy recollection

- The parameters are "kind of like a zip file" of the internet, but the compression is lossy, not lossless (50:04).
- The knowledge is "vague and probabilistic and statistical". Things that appear often on the internet are more likely to be remembered correctly than things that appear rarely (51:07–51:38).
- Text the model saw many times can come back word for word. The base model recited the Wikipedia entry on zebras from memory and then drifted. He says high-quality sources are sampled more often in training, so the model may have seen that page about ten times (52:10–53:44).
- Generation is sampling. The same prompt gives a different output on each run, and outputs are "remixes" of the training data, not copies (28:09–28:40, 49:02).
- After training the parameters are fixed. A ChatGPT user is talking to a model trained "many months ago probably", and it does not learn from the conversations it has (30:13–30:44, 3:13:33).
- **Knowledge cutoff.** Llama 3.1's training data ends at the end of 2023 (54:16). Prompted with a sentence about the 2024 US election, the base model invented an outcome: one run gave Mike Pence as running mate against Hillary Clinton and Tim Kaine, the next gave Ron DeSantis against Joe Biden and Kamala Harris. He calls these "educated guesses" and says this is hallucination (54:49–55:20).

### What an assistant's answer is

- The reply is "a statistical simulation of a labeler" hired by the company, not the work of an AI that went out, researched the question and ranked the results (1:17:10–1:19:13, 3:24:27).
- If the question was in the fine-tuning data, the answer is probably close to what the labeler wrote after some research of their own. If not, it is an "emergent" blend of pretraining knowledge and the fine-tuned style (1:19:13–1:20:15).
- Labelers for specialist topics such as code are usually educated experts, so the simulation is of a skilled person (1:17:40).
- It is a "lossy simulation of a human" with a fixed budget of computation per token, and what is easy or hard for it differs from what is easy or hard for people (3:24:59–3:25:32).

### Hallucination and what reduces it

- **Cause.** In the training conversations, questions of the form "who is X" are always answered confidently. The model copies the confident style even when it does not know and gives "statistically the most likely guess" (1:21:48–1:22:52).
- **Demonstration.** Falcon 7B, an older small model, was asked about a name Karpathy invented (the captions read "Orson kovats"). Three runs gave three confident biographies: a science fiction author, a character from a 1950s TV show, a minor league baseball player. He reads the changing answers as the sign that the model does not know (1:23:22–1:23:53).
- Current ChatGPT, told not to use tools, said it did not recognise the name (1:24:55–1:25:27).
- **Mitigation 1: teach the model to say it does not know.** He describes Meta's method for Llama 3: take a training document, have an LLM write factual questions and answers from it, ask the model each question three to five times, let another LLM judge the replies, and where the model fails add a training conversation in which the right reply is "I don't know" (1:25:59–1:31:41). He calls this "a large mitigation" (1:31:41).
- In his own run of that test, a second small model (the captions read "mol 7B") named a hockey player's team correctly three times but got his Stanley Cup wins wrong, first saying four and then none. The correct answer is two (1:29:07–1:30:39).
- He says this works because the network probably holds an internal signal of uncertainty that is not, by default, connected to saying so. He presents the signal as presumed, with empirical support (1:27:01, 1:31:41).
- **Mitigation 2: tools.** Let the model look the fact up, so that the answer rests on text in its context window (1:32:12–1:35:17).
- The problem is reduced, not solved: "the models are not perfect and they will hallucinate still". He expects further improvement (3:08:22).

### Working memory versus recollection

- "Knowledge in the parameters of the neural network is a vague recollection. The knowledge in the tokens that make up the context window is the working memory" (1:39:27).
- Knowledge in the parameters is like something read a month ago. Text in the context window is directly available to the model (1:32:43, 1:35:17).
- **Give the model the source.** Asked to summarize chapter one of Pride and Prejudice, ChatGPT does a reasonable job from memory because the book is famous. He says "it always works better if you just give it to them", pastes the chapter into the prompt, and expects a markedly better summary (1:39:58–1:41:01).
- When the facts are in the context window, a model can restate them "with fairly high accuracy" (1:28:04–1:28:35).
- The context window is "a finite and precious resource" (3:14:03). In early 2025 it held a couple of hundred thousand tokens, "maybe even a million" (32:20–32:53).
- A hidden "system message" at the start of a conversation can state the model's name, training date and knowledge cutoff. Those tokens sit in the context window (1:45:43–1:46:13).

### Tools: search and code

- **How search works.** The model emits special tokens around a query. The program running the model pauses, runs the search, and pastes the results into the context window. The model learns this from a few thousand example conversations (1:33:45–1:36:18).
- The model decides when to search. ChatGPT searched for the invented name and cited its sources, but answered the Stanley Cup question from memory. Asked to search "to make sure", it did and cited Wikipedia (1:37:20–1:38:55).
- **Arithmetic.** He does not trust the model's "mental arithmetic": "any one of these intermediate steps might in principle fail", more so with large numbers. He asks it to "use code", so that a Python program does the calculation. He trusts that more and can inspect the code (1:55:59–1:57:01).
- **Counting.** ChatGPT counted 161 dots where he believes there were 177. With "use code" it returned 177. Copying text into a program is easy for the model, and the program does the counting (1:58:38–2:00:45).
- His rule: "whenever you can lean on tools" instead of letting the model work from memory (1:58:06).

### Knowledge of self

- Asking a model what it is or who built it is "a little bit nonsensical". It has no persistent existence and starts from scratch in every conversation (1:41:32–1:42:03).
- Unless it has been told, it gives a statistical best guess. Falcon said it was built by OpenAI on GPT-3, which he calls made up. He thinks many models name ChatGPT because the internet is full of such answers, and that this does not show they were trained on OpenAI data (1:42:35–1:44:08).
- Developers fix this with hardcoded training conversations (240 out of about 1 million in one open-source model from the Allen Institute) or with the system message. He calls it "cooked up and bolted on" (1:44:39–1:46:44).

### Models need tokens to think

- Each token gets a fixed and small amount of computation, about 100 layers in a modern network, so reasoning has to be spread over many tokens (1:49:19–1:50:21).
- If the answer comes first and the explanation after, the explanation is "post hoc justification": the answer was already produced without it (1:51:23).
- Forced to answer in one token, ChatGPT got a small sum right but answered 5 instead of 7 when the numbers were larger. Allowed to write out steps, it got 7 (1:53:56–1:55:29).
- The intermediate steps in an answer "are not for you, these are for the model" (1:53:25–1:53:56).

### Uneven capabilities

- **Spelling.** ChatGPT failed to print every third letter of "ubiquitous", which it sees as three tokens. With code it succeeded (2:01:47–2:03:20).
- For a long time leading models said "strawberry" has two Rs. They now say three, and he suspects OpenAI may have hardcoded the answer (2:03:20–2:04:22).
- **Simple comparison.** ChatGPT said 9.11 is bigger than 9.9. The result varies between runs. The same models solve Olympiad-level mathematics and PhD-level science questions (2:04:54–2:05:56).
- The explanation he passes on is second-hand: a team told him that neurons linked to Bible verses activate. He has not read the paper and says the failure is "not fully understood" (2:05:56–2:06:58).
- Some failures make sense once tokens are understood. Others leave even an expert "scratching your head" (2:04:54).
- He calls this the "Swiss cheese" model of capability: very good across many fields, with many holes where the model fails "randomly almost" (3:08:53, 3:26:03).
- The models are not good at humour (2:49:41).

### Thinking models

- Human labelers cannot know which path to a solution suits the model, because "our knowledge is not" the model's knowledge. Reinforcement learning lets the model find its own (2:17:56–2:20:01).
- The DeepSeek R1 paper showed accuracy on mathematics problems rising with reinforcement learning while answers grew longer. The model learned to recheck steps, backtrack and try a second approach. Nobody wrote this behaviour in (2:28:50–2:32:28).
- In his demonstration R1 solved a word problem, checked its arithmetic, solved it again a different way, and only then wrote the answer (2:33:30–2:34:33).
- OpenAI's o1 and o3-mini are thinking models trained this way, "per public statements" of OpenAI employees. GPT-4o and GPT-4o mini are "mostly" fine-tuned models that do not think like this (2:37:09–2:37:40).
- OpenAI shows summaries of the reasoning, not the reasoning itself. He thinks the reason is fear that competitors would copy it (2:38:11–2:38:42).
- **When to use one.** For hard problems in mathematics and code. For a simple or factual question it is overkill and slower. He uses the ordinary model for "80, 90%" of his work (2:40:17).
- Thinking models were "experimental as of 2025, very early 2025". Google offered one; "Anthropic currently does not offer a thinking model" (2:40:49–2:41:51).
- Reinforcement learning can pass human level where imitation cannot. In Go, a model that imitated experts topped out below the best players, while AlphaGo went beyond them and played a move a human would choose about 1 time in 10,000 (2:42:22–2:45:29). He says LLMs could do the same in reasoning "in principle" and that what it would look like "is kind of unknown" (2:46:31).
- Thinking models "will mostly shine in domains that are verifiable like math and code" (3:29:40). Whether the skill carries over to tasks with no checkable answer "is unknown in the field" (3:28:39–3:29:09).
- Thinking models keep the same weaknesses: "even with RL models they're going to suffer from some of these" (3:30:40).

### Scoring without a checkable answer

- Where a correct answer exists, attempts can be scored automatically, by matching or by an LLM judge. He says LLM judges do this "fairly reliably" (2:48:38–2:49:10).
- Where it does not (jokes, poems, summaries), companies train a separate "reward model" on human rankings and optimize against it. This is reinforcement learning from human feedback, RLHF (2:51:14–2:57:28).
- RLHF makes models "a little bit better". He says the reason is not well established and offers a guess: ranking answers is easier for people than writing them (2:58:30–3:00:04).
- The reward model is "a lossy simulation of humans", and reinforcement learning is "extremely good at discovering a way to game" it. After a few hundred updates results stop improving and collapse. His example is a string of "the the the" receiving the top score as a joke (3:00:35–3:02:42).
- Adding such cases to the training data does not end the problem; there will always be more (3:03:45). In practice RLHF is stopped after a few hundred updates (3:04:15).
- His summary is "RLHF is not RL". A score that can be gamed limits how far training can go. A score that cannot be gamed, such as a matched answer or a won game, allows training to run "indefinitely" (3:04:47–3:06:19).

### How to treat the output

- The model is "a stochastic system that is really magical but that you can't also fully trust". Use it as a tool, not as something to let loose on a problem and "copypaste the results" (2:06:58).
- Do not treat models as infallible. Check their work. Use them for inspiration and for a first draft, and "be ultimately responsible" for the result (3:08:53–3:09:23).
- His closing advice: models will "randomly do dumb things", hallucinate, skip arithmetic and miscount, so "always check and verify" and "own the product of your work" (3:30:40).
- He uses the models "tens or hundreds of times" a day and says they "dramatically accelerate" his work (3:30:10).

### Predictions

- **Agents.** Models are now handed single tasks. They are "not yet at the capability required" to string tasks together "in a coherent error correcting way over long periods of time". He expects agents that run for minutes or hours and report back (3:11:29–3:12:00).
- Because models are not infallible, agents "will require supervision". He expects people to talk about "human to agent ratios", as factories talk about human-to-robot ratios (3:12:00–3:12:31).
- Models will take actions on a computer for the user. He says they cannot yet, and names OpenAI's Operator as an early example (3:12:31–3:13:02).
- Models will handle audio and images natively, by turning them into tokens (3:09:55–3:10:58).
- Longer context windows alone will not be enough for long-running tasks. Models do not learn while in use, and "new ideas are needed" (3:13:02–3:14:34).
- "We're going to see a huge amount of wealth creation as a result of these models" (3:30:10). No figure or mechanism is given.

### Evaluating and keeping track of models

- LM Arena ranks models by blind human comparisons. When he recorded, Google was first, OpenAI second, DeepSeek third and Anthropic's Sonnet fourteenth (3:15:05–3:16:36).
- He says the leaderboard has "become a little bit gamed" in recent months and he trusts it less. His advice is to use it "as a first pass" and then try a few models on one's own tasks (3:16:36–3:17:08).
- On whether OpenAI's or DeepSeek's thinking models are better: "it's kind of hard to tell because of the evaluations" (2:39:14).
- He also follows the AI News newsletter, much of it assembled by LLMs with some human oversight, and people he trusts on X (3:17:41–3:18:12).
- DeepSeek R1 was released with open weights under an MIT licence, which he calls "unprecedented" for a model that strong (3:16:05). Some people avoid putting "very sensitive data" into DeepSeek's own website because the company is Chinese. The same model can be used through other hosts or run locally (2:35:36–2:36:38).

### Products and prices named

All as of early 2025.

- ChatGPT thinking models may need a subscription of $20 or $200 a month (2:37:40–2:38:11).
- Proprietary models: ChatGPT, and Google's Gemini site or AI Studio. Open-weight models: Together.ai. Base models: Hyperbolic. Local use: LM Studio, with smaller "distilled" versions that fit on a laptop (3:18:42–3:21:18).
- Tools used in the demonstrations: Tiktokenizer for viewing tokens, the Hugging Face inference playground, Lambda for GPU rental (12:04, 1:22:52, 39:39).

## Evidence and method

A lecture with live demonstrations. Support comes from three places. First, papers he opens on screen and describes: the FineWeb write-up, GPT-2, Meta's Llama 3 paper, InstructGPT, DeepSeek R1, AlphaGo and the RLHF paper. The description links most of them. Second, demonstrations typed into ChatGPT and several smaller models during the recording. Each is one run or a few runs, and he notes himself that outputs vary and that some failures are not reproducible (2:05:25). Third, his own experience as a researcher and daily user, including his own reproduction of GPT-2.

He marks several statements as guesses or second-hand: why RLHF helps ("my best guess"), the Bible-verse explanation ("I haven't actually read the paper"), the suspicion that OpenAI hardcoded an answer, the reason OpenAI hides reasoning, and the internal uncertainty signal ("we presume exists"). No failure rate, accuracy figure or benchmark of his own is given. The analogies (zip file, working memory, school) are teaching devices.

## Limits and open questions

- **Dated.** The recording is from early 2025, about 22 months before ingest. Model names, prices, rankings, context sizes, "Anthropic currently does not offer a thinking model" and "these models aren't able to take actions on your behalf" describe that moment. The source cannot say how far his forecasts on agents have come true.
- **Illustrations, not measurements.** The failure examples show that a kind of error can happen. They do not show how often it happens, in which models, or whether newer models still make it. Two demonstrations use deliberately old models.
- **Nothing on finance.** There is no test of a model on financial data, filings, prices or trading. Applying the lecture to investment research is an inference the wiki has to make and label as such.
- **What checking means is left open.** "Check and verify" comes with no procedure, and he does not say how much checking a given task needs.
- **Tools are treated as the fix.** He does not discuss what happens when a search returns wrong or misleading text, or when text placed in the context window contains errors or instructions. "Fairly high accuracy" for restating context has no number attached.
- **LLMs as judges.** He says LLM judges are reliable for matching an answer against a known one, and he also shows that a learned scorer can be gamed. How far an LLM can be trusted to grade work with no known answer, such as a summary, is not settled here.
- **Transfer of reasoning.** He says it is unknown whether thinking learned on mathematics and code carries over to tasks without checkable answers. Most research writing is of that kind.
- **Captions.** Names and numbers are garbled in places (GPT-2's context length, Llama's parameter count), and everything shown only on screen is missing. The Nvidia figure is called a "stock price" while its size suggests the value of the whole company.
- **Credentials** are taken from the uploader's own description.

## Feeds into

- How LLMs store knowledge: lossy recall, sampling, knowledge cutoff
- Hallucination: causes and mitigations
- The context window as working memory, and supplying sources instead of relying on recall
- Tool use: search for facts, code for arithmetic and counting
- Uneven ("Swiss cheese") capabilities of LLMs
- Thinking models and reinforcement learning
- Evaluating models: leaderboards, LLM judges, scores that can be gamed
- Human supervision of LLM agents
- The LLM training pipeline
- Working rules for an LLM-maintained wiki, an LLM-driven research tracker and an automated trader
- Demand for AI hardware (a passing remark on GPUs and Nvidia)
- Andrej Karpathy as a person the wiki draws on
