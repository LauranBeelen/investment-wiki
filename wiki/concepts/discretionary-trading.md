---
type: concept
title: Discretionary trading
aliases: ["discretionary trader", "discretionary vs systematic", "gray box", "grey box", "black box system", "trading by judgment"]
tags: [trading, systematic, behaviour]
created: 2026-12-08
updated: 2026-12-08
---

# Discretionary trading

Trading in which a person decides each entry and exit by judgment, as opposed to [[systematic-investing|systematic]] trading, where written and tested rules decide. This page records what one discretionary trader says about the difference, and how it compares with the wiki's one systematic trader.

The page rests on an interview with Adam Grimes, who sells courses that teach discretionary trading. See [[adam-grimes]].

## How it works

Grimes describes his own trading as almost entirely discretionary and based on charts alone, supported by a large amount of statistical work ([[rayner-adam-grimes-interview|Grimes 2023]], 31:52). In his account:

- **Many small judgments.** Reading a chart is "a lot of little pieces of information" that have to be weighed against each other. Two traders who learned the same patterns will often reach different conclusions on the same chart ([[rayner-adam-grimes-interview|Grimes 2023]], 54:49–55:21).
- **No rule set.** He calls it "impossible" to give exact rules for his patterns, and says his trailing stop cannot be reduced to rules although he applies it consistently ([[rayner-adam-grimes-interview|Grimes 2023]], 56:24–56:56, 1:35:20).
- **Learned by exposure.** He teaches by showing many examples and talking through the decisions, "like an apprentice thing" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:31:11). A learner needs enough repetitions to think in probabilities, because a perfectly executed trade can lose ([[rayner-adam-grimes-interview|Grimes 2023]], 1:27:32).
- **Skill does not transfer.** Each new market or time frame had to be relearned ([[rayner-adam-grimes-interview|Grimes 2023]], 38:40).
- **Statistics as a check.** He tests the tools he is tempted to use and drops those that show nothing. See [[technical-analysis]].

### Mixed forms

He describes a middle ground that he says many professionals use ([[rayner-adam-grimes-interview|Grimes 2023]], 1:48:53–1:49:57):

| Form | Who decides the entry | Who manages the open trade |
|---|---|---|
| Black box | The system, unexplained | The system. He says these never work well for people for long |
| Gray box | The system | A person; or the reverse, a person enters and a trailing-stop method manages |
| Discretionary | A person | A person |

For years he managed trades that a colleague had entered on fundamental grounds. He says it worked because neither was attached to the other's half ([[rayner-adam-grimes-interview|Grimes 2023]], 1:49:57–1:50:29). His course separates the two skills in the same way, with trades entered at random so that only the management is practised ([[rayner-adam-grimes-interview|Grimes 2023]], 1:46:48–1:48:53).

## Evidence

None is shown.

- Grimes says his discretionary trading was "pretty consistently better" than his own systematic trading. He gives no figures, periods or account records ([[rayner-adam-grimes-interview|Grimes 2023]], 39:42).
- Older systematic traders told him a good discretionary trader will beat a system, but that such traders are few and that doing it this year is no assurance for next year. He calls that "absolutely true" ([[rayner-adam-grimes-interview|Grimes 2023]], 39:42–40:13).
- He recalls that neural networks were expected to take over trading in the 1990s and did not, and does not expect AI to do so now ([[rayner-adam-grimes-interview|Grimes 2023]], 39:12–39:42).

## Criticisms and limits

- **It cannot be checked.** A method that cannot be written down cannot be backtested, handed to someone else or verified. The only evidence it can ever have is the trader's own record, which this source does not show.
- **Survivorship.** "A good discretionary trader beats a system" says nothing about how many try and fail. Grimes himself says that many people who claim to make money trading do not ([[rayner-adam-grimes-interview|Grimes 2023]], 1:54:36).
- **The comparison is one man's.** His systems may simply have been worse than his judgment. He says he has not done much systematic trading for himself ([[rayner-adam-grimes-interview|Grimes 2023]], 1:39:28).
- **He sells the teaching.** The claim that this skill is real and can be learned through many guided examples is also the case for his courses.
- **He is leaving it.** He plans to move toward systems, saying the reason is how he wants to divide his time ([[rayner-adam-grimes-interview|Grimes 2023]], 37:06, 42:52–43:54).

> [!warning] Conflict
> Grimes says his judgment did better than his systems and that his method cannot be turned into rules ([[rayner-adam-grimes-interview|Grimes 2023]], 39:42, 56:24–56:56). Cesar Alvarez trades only by coded and tested rules and treats untested ideas from magazines and websites as mostly false ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 22:16–22:47).
>
> Neither source is stronger. Both are tier 3 interviews with the same host, both speakers sell what they describe, and neither shows a record. They agree on more than they differ: both say that much of what is taught about trading fails when tested, both say published edges fade, and Grimes concedes that good discretionary traders are rare. The difference that matters for this project is practical. A rule set can be tested before money is risked, and judgment cannot.

## In practice

The planned trader executes written rules, and `CLAUDE.md` requires a tested strategy page before any paper trading. Nothing discretionary can pass that gate. Grimes's "gray box" is still worth noting as a design: a tested rule proposes, a person disposes. The trader rules already contain one element of it, since no live order goes out without the owner's go-ahead.

A trading agent run by a language model is closer to discretionary trading than to systematic trading: the model's judgment decides, and there is nothing to backtest. See [[llm-trading-agents]].

## Gaps

- Any measured comparison of discretionary and systematic traders or funds.
- A record of a discretionary trader that someone else has verified.
- Research on whether trading judgment can be learned, and how long it takes.

## Related

- [[systematic-investing]]: the rule-based side.
- [[price-action-patterns]]: what Grimes applies his judgment to.
- [[technical-analysis]]
- [[backtesting-pitfalls]]: why a tested rule is not proof either.
- [[day-trading]]
- [[investor-behaviour]]
- [[llm-trading-agents]]
