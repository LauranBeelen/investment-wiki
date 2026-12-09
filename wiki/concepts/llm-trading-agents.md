---
type: concept
title: LLM trading agents
aliases: ["AI trading bot", "agentic trading", "trader rules"]
tags: [trader, llm-agents, automation, risk]
created: 2026-12-07
updated: 2026-12-09
---

# LLM trading agents

A trading agent built on a language model: a scheduled program in which the model reads news and account data, decides what to buy or sell, and sends orders to a broker. This page collects what sources say about building one and sets it against the rules this project has adopted for its own trader.

## How it works

The one worked example in the wiki is a 2026 tutorial by Nate Herk, a creator who teaches AI automation ([[herk-claude-24-7-trader|Herk 2026]]). Its design:

- **Scheduled, stateless runs.** Five cloud runs each trading day. Each starts with no memory, reads Markdown files in a repository to learn the strategy and the portfolio, acts, and writes notes back for the next run ([[herk-claude-24-7-trader|Herk 2026]], 05:40, 21:32).
- **Files as memory.** Agent instructions, strategy, trade log, research log and a weekly review ([[herk-claude-24-7-trader|Herk 2026]], 12:49).
- **Parts.** A scheduler, a broker API (Alpaca), a research API and a notification tool ([[herk-claude-24-7-trader|Herk 2026]], 02:04).
- **Judgment per run.** He prefers an agent to a fixed script because he wants the model to reason through each situation ([[herk-claude-24-7-trader|Herk 2026]], 06:41).

The model keeps no state, and the files are its memory. This knowledge base is built the same way.

## Evidence

- **Performance.** Herk says an earlier 30-day run with $10,000 "beat the S&P by about 8%", shown as a chart on screen. At the end of the video the live balance reads 9859 and is not reconciled with the starting amount ([[herk-claude-24-7-trader|Herk 2026]], 00:00, 31:15). One account, one month, no trade list and no risk measure: this is not evidence that the approach works.
- **What the model is good at.** He cites a published benchmark score for agentic financial analysis, and reads it as showing strength in digesting filings and writing theses, not in timing trades from charts ([[herk-claude-24-7-trader|Herk 2026]], 09:44).

## Criticisms and limits

- **Nothing to test.** The tutorial's entries come from the model's judgment after reading news. Only the exits are rules. It cannot be backtested or reproduced ([[herk-claude-24-7-trader|Herk 2026]], 21:02).
- **News flows straight to orders.** The run that reads the web is the run that trades. Text on a web page that is written to look like an instruction can then steer an order (unsourced).
- **Known model failures apply.** Arithmetic done without code, figures recalled instead of fetched, explanations written after the decision (unsourced).
- **The source is tier 4** and promotes the author's paid community.

## In practice

Herk's suggested guardrails ([[herk-claude-24-7-trader|Herk 2026]], 07:42, 17:55, 21:32):

- Paper trading first, real money in phases.
- At most 5% of the portfolio in one position.
- A daily loss cap.
- At most three new positions a week.
- No options.
- A 10% trailing stop on each position, and a cut at 7% down.

A practitioner who tests trading rules finds that a stop-loss helps some kinds of strategy and hurts others ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 56:56–57:58, 1:00:02). See the conflict on [[order-types]]. The position limits that different sources use are compared on [[position-sizing]].

His settings against this project's rules in `CLAUDE.md`. Timestamps in the middle column refer to [[herk-claude-24-7-trader|Herk 2026]]:

| Topic | Herk's tutorial | This project |
|---|---|---|
| Live money | From the start, on an account that was already live (13:25) | Paper by default; live only with the owner's go-ahead in that session |
| Strategy definition | "Best judgment" entries (21:02) | A strategy page with status `backtested` before paper, and a paper record before live |
| Limits | Written in the prompt as guidance (17:55) | Position limits, a daily loss limit and a kill switch enforced in code before any order path exists. The daily loss limit covers all accounts together and cannot be lifted during a session |
| Credentials | Found inside exported files; then moved to environment variables (15:24, 15:54) | Never in the repo, a setup script or chat |
| What can trigger an order | Web research in the same run | Nothing read from a source, a web page or market data, by itself |
| Network | Full access (27:09) | Allowed hosts only |
| Broker | Alpaca | Interactive Brokers. See [[interactive-brokers]] |

What the planned broker's own pages say about trading by program, as of 9 December 2026. They are the firm's statements. The full list is on [[interactive-brokers]].

- **Orders are off by default.** On the desktop interface, "the setting 'Read-Only' is enabled by default and will block all API orders" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3358).
- **Paper and live are kept apart.** Different default ports on the desktop interface, and a separate paper username on the web interface ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 3359 and 3280). The broker recommends testing "all programs in a paper environment before moving to production trading" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3353).
- **A program of the broker's has to be installed** for the desktop interface: Trader Workstation or IB Gateway ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3344).
- **Request limits.** Ten a second per username on the web interface. An address that goes over "may be put in a penalty box for 10 minutes" ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 3291 and 3294).
- **The broker acts on the account too.** On margin it sells positions "without prior notice" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 88).
- **Signing in is manual.** An individual "must complete a manual login with their IBKR username and password, which in turn requires 2FA", a second factor ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 431). Access "can be automated only when employing token-based authentication schemes such as OAuth", which are for institutions ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 442 and 432).
- **One session per username.** "Attempting to create a new, competing brokerage session may terminate a previous session" ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 469). For a program the broker recommends "an additional username", so that the customer's own logins do not end its session ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 456).
- **A week at most.** The gateway program can run "for up to a week, from Sunday to Sunday, from a single user authentication" ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 506). A sleeping machine, a system update or a token the broker revokes can end it sooner ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 494–496).
- **Nightly windows.** Logging in and managing orders can be interrupted during a daily reset, 00:15 to 01:45 US Eastern time for North America ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 522 and 526).
- **The desktop program's order checks can be switched off for a program.** Its warnings on order size and value can be bypassed for orders sent through the interface ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 284).
- **A stop needs care.** With a trigger method that does not fit the instrument, "the order may never trigger" ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 226).
- **Not shown in the pages read.** A loss limit held by the broker.

This page's reading: the first two fit this project's rule that paper is the default, since code can refuse the live port and the live username. The fifth means a trading program cannot assume it is the only thing that changes the positions. The simulator's blind spots are on [[paper-trading]].

**Open design question: signing in.** Recorded as the owner approved. Nothing is decided. An individual's sign-in at this broker is manual, with a second factor, at least once a week, and it cannot be scripted. So the planned trader cannot sign itself in. Wherever it runs, the owner signs in by hand, and a session that ends in between stays down until the owner returns. A cloud session of this repo cannot do that sign-in, and under the rule that credentials never go in the repo, a setup script or chat it must not be given the means. Open: where the trader runs, which username it uses, and what it does when its session is lost while positions are open. Whether a kill switch in the trader's own code can act while its session is down is part of that question (this page's reading).

**A Swiss tax question for the trader.** This is this page's reading of one official circular and one statute. For direct federal tax, capital gains on private assets are tax-free and gains from trading that counts as self-employment are income ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], paras. 3–4). The administration puts frequent trades, short holding periods, borrowed money and derivatives beyond hedging in the foreground. A systematic or planned approach is a lesser sign that does not suffice alone ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], paras. 24–31 and 38). Trades placed by an authorised third party count as the taxpayer's own; the circular names a bank and a trustee and does not discuss software ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 39). So what a strategy does is what the test looks at, and not that a program runs it. The transfer duty is a separate matter. The Stamp Duties Act counts a resident person as a securities dealer only where the activity is to trade for third parties or to arrange trades as adviser or asset manager ([[swiss-stamp-duties-act-2024|Stamp Duties Act 2024]], para. 104), so a program that trades only its owner's account does not make the owner one. Nothing is decided here. See [[professional-securities-trading-switzerland]] and [[swiss-securities-transfer-duty]].

What he reports going wrong during setup is useful as a checklist: a leaked key, a prompt that looked for keys in a file that did not exist, a variable name off by one word, and his advice to run every scheduled job by hand before trusting it ([[herk-claude-24-7-trader|Herk 2026]], 15:24, 29:11).

## Synthesis

The wiki's own reading, resting on [[herk-claude-24-7-trader|Herk 2026]] alone:

- The tutorial shows that the plumbing is easy. It shows nothing about whether a model's trading judgment has value, and no ingested source does.
- Herk's own reading of the benchmark points toward using the model where its output can be checked: reading filings, drafting a thesis, keeping the log, flagging what changed. Entry and exit rules that are written down and tested do not need a model to execute them.
- Where a model does act, the limits that matter are the ones it cannot talk its way past: checks in code, separate credentials, and a human approval step.

## Gaps

- Any independent, long-run record of an LLM-driven strategy.
- A citable source on how language models fail and on attacks through the text they read. The two points marked unsourced above rest on the project's method notes in `docs/method/`, which are not wiki sources.
- Interactive Brokers' full interface documentation: what the interface reports when a session is lost or when the broker itself closes a position, and how a second username for a program is set up and limited. Its pages on signing in, sessions, order types and paper accounts are read; see [[interactive-brokers]] and [[paper-trading]].
- Rules that apply to a Swiss resident running automated orders, beyond the federal tax test on [[professional-securities-trading-switzerland]].

## Related

- [[systematic-investing]]: rule-based investing without a model in the loop.
- [[backtesting-pitfalls]]: what a test of a strategy has to guard against.
- [[order-types]]: the stop and trailing-stop orders the tutorial relies on.
- [[technical-analysis]]: the chart-based timing that the cited benchmark says nothing about.
- [[paper-trading]]: what a paper record can and cannot show.
- [[professional-securities-trading-switzerland]]: how Swiss federal tax looks at frequent, systematic trading.
- [[swiss-securities-transfer-duty]]: who counts as a securities dealer for the Swiss transfer duty.
