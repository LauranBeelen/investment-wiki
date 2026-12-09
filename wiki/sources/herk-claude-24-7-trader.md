---
type: source
title: "I Turned Claude Into a 24/7 Trader"
aliases: ["Herk 2026", "Claude 24/7 trader"]
kind: transcript
authors: ["Nate Herk"]
publisher: "Nate Herk | AI Automation (YouTube)"
published: 2026-04-17
url: https://www.youtube.com/watch?v=6MC1XqZSltw
drive_id:
raw: raw/transcripts/herk-claude-24-7-trader-raw.md
status: ingested
tier: 4
ingested: 2026-12-07
tags: [transcript, automation, llm-agents, trading-bot]
created: 2026-12-07
updated: 2026-12-07
---

# I Turned Claude Into a 24/7 Trader

A 33-minute screen-recorded tutorial in which Nate Herk, a creator who teaches AI automation, sets up Claude Code to trade a live brokerage account on a schedule. The transcript is in [[herk-claude-24-7-trader-raw]]. The captions garble product names: "Cloud Code" is Claude Code, "a genetic" is agentic, and "open Claude" appears to be a different agent tool he used before (written "Open Claw" later in the captions).

**Tier 4 because:** it is creator content. Its one performance claim is a chart from a single 30-day run of his own account, shown on screen and not documented.

**Conflicts of interest:** he sells courses and a paid community (Skool), runs a consulting firm, and the description carries an affiliate code for a hosting company and a link to a voice tool. The video is built around a newly released product feature. No sponsor is declared.

**How to use it:** as a worked example of how an LLM trading agent can be wired together, and of what goes wrong on the way. It is not evidence that the approach makes money, and several of its practices are looser than this wiki's own [[llm-trading-agents|trader rules]].

## Summary

Herk moves a trading agent he calls "Bull" from another agent tool into Claude Code. The agent runs as five scheduled cloud "routines" each trading day. Each run starts with no memory, reads Markdown files in a GitHub repo to learn the strategy and the state of the portfolio, researches the market, may place orders through the Alpaca brokerage API, and writes what it learned back to the repo for the next run.

He says his goal is only to beat the S&P 500 with long-term or swing positions, not to day trade, and he repeats that it is an experiment and not financial advice. He never states the strategy's entry rules. What he does show are the guardrails he suggests, the schedule, and the practical failures he hit during setup.

## Key claims

### The performance claim

- In an earlier 30-day challenge he gave the agent $10,000 and it "beat the S&P by about 8%" (00:00, 01:32). The evidence is a chart on screen.
- His whole instruction for that challenge was a few sentences: act as a wealth advisor, research, use sub-agents, and try to beat the S&P. He says he "barely had to touch it" for 30 days (08:43–09:13).
- At the end of the video the live account balance reads 9859 (31:15). The video does not reconcile this with the $10,000 starting amount.
- The agent's own weekly review graded its week a C (30:45).

### What the model is good at

- The model's published benchmark for agentic financial analysis is 64.4%, about four points above the previous version (00:00, 09:44).
- Herk's reading: the benchmark rewards digesting filings and writing fundamentals-driven theses. It says nothing about timing trades from charts. He concludes it fits long-term, swing or fundamentals-driven strategies and not day trading (09:44–10:45).

### Architecture

- **Stack:** Claude Code routines as the scheduler, Alpaca's API as the broker, the Perplexity API for research, ClickUp for notifications (02:04–02:34).
- **Stateless runs:** every run wakes up knowing nothing. Discipline and learning come from files: each run reads them, does its job, and writes lessons back (05:40–06:41).
- **Memory files:** agent instructions, trading strategy, trade log, research log, weekly review (12:49–13:20).
- **Context budget:** he plans for about 200,000 tokens per run and warns that reading more files degrades the result (06:11–06:41).
- **Why an agent and not a fixed script:** he wants the model to work through problems with judgment on each run (06:41–07:11).
- **Remote runs need a repo:** a cloud routine clones the GitHub repo, works, and is destroyed. Anything not pushed back to the main branch is lost to the next run (23:05–24:36).

### The schedule

Five routines on weekdays, in US Central time (21:32–22:04, 28:11–28:41):

- **6:00 pre-market:** research catalysts and draft trade ideas.
- **8:30 market open:** execute the planned trades and set 10% trailing stops.
- **Noon:** cut positions that are down 7% and tighten stops on winners.
- **3:00 pm close:** end-of-day summary.
- **Friday 4:00 pm:** weekly review.

### Guardrails he suggests

- Start with paper trading and add real money in phases (07:42–08:12, 17:55).
- At most 5% of the portfolio in one position (17:55).
- A daily loss cap (17:55).
- At most three new positions a week (17:55).
- No options (17:55).
- An agent without guardrails "might just kind of start to go off the rails" (18:27).
- He says he will read the full history of every run and adjust prompts and files (18:27).

### What went wrong during setup

- The files exported from his old agent contained his live brokerage API key. Claude flagged it and he rotated the key (15:24–15:54).
- Keys belong in the cloud environment's variables, not in the repo (15:54, 26:59).
- The first test run failed because the prompt looked for the keys in a file that did not exist, and then because a variable name differed by one word (29:11–30:13).
- His advice: run every new routine by hand a few times before trusting the schedule (29:11).

### Settings he chose

- A cloud environment with full network access (27:09).
- Permission for the agent to push to any branch, including main (28:41–29:11).
- Live money from the start, since he was continuing an account that was already live (13:25–13:51).

## Evidence and method

A demonstration on his own account. The 8% figure covers 30 days, one account and one run, with no list of trades, no risk measure and no comparison beyond a line on a chart. Everything else is his description of what he built.

## Limits and open questions

- **No strategy to test.** Entries come from the model's "best judgment" after reading news (21:02). Only the exits are rules. The result cannot be backtested or reproduced.
- **Thirty days is too short** to tell skill from luck, and the account balance at the end is below the starting amount he mentions.
- **News goes straight to orders.** Web research feeds the same run that places trades, with no check in between.
- **Loose safety settings.** Full network access, pushes to main, and live money with an unspecified strategy are all choices this wiki's trader rules forbid.
- **Broker.** He uses Alpaca. The video says nothing about Interactive Brokers, which the owner plans to use, or about access from Switzerland.
- **Promotion.** The video leads viewers to his community and courses for the setup document.

## Feeds into

- Concepts: [[finance-video-red-flags]], [[investment-industry-incentives]], [[llm-trading-agents]], [[order-types]], [[paper-trading]], [[position-sizing]], [[technical-analysis]]
- Entities: [[interactive-brokers]]
- Not yet on any page: the scheduling and memory-file design as a pattern for the tracker.
