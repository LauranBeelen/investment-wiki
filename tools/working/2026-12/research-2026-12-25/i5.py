import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
B3 = L('swiss-pillar-3a-ordinance-bvv3-2025', 'BVV 3')
BV2 = L('swiss-occupational-pensions-ordinance-bvv2-2026', 'BVV 2')
ST = L('swiss-tax-harmonisation-act-2025', 'StHG')
FI = L('swiss-financial-services-act-2026', 'FIDLEG')
DBG = L('swiss-direct-federal-tax-act-2026', 'Direct Federal Tax Act 2026')
C12 = L('estv-circular-12-transfer-duty-2011', 'ESTV circular 12')
B18 = L('berkshire-letter-2018', 'Buffett letter 2018')
TAA = 'concepts/tax-advantaged-accounts.md'; FP = 'concepts/funded-pensions.md'; HO = 'concepts/housing-as-an-investment.md'
ETF = 'concepts/etfs-for-european-investors.md'; III = 'concepts/investment-industry-incentives.md'; IBK = 'entities/interactive-brokers.md'
PST = 'concepts/professional-securities-trading-switzerland.md'

sub('entities/berkshire-hathaway.md', 'he says the rule makes the bottom line useless for analysis', 'he calls the rule not sensible')
sub('concepts/dividends-and-buybacks.md', "Creators' claims about living off dividends are on [[stock-return-skew]] and [[index-funds]] where sources make them.", 'What is withheld from dividends paid across borders is on [[withholding-tax]].')

newpage('concepts/swiss-pillar-3a.md', '''---
type: concept
title: Swiss pillar 3a (tied pension provision)
aliases: ["pillar 3a", "Säule 3a", "gebundene Selbstvorsorge", "gebundene Vorsorge", "tied pension provision", "tied self-provision", "third pillar"]
tags: [switzerland, pensions, tax, accounts]
created: 2026-12-25
updated: 2026-12-25
---

# Swiss pillar 3a (tied pension provision)

The Swiss form of tax-favoured private retirement saving: contributions are deducted from taxable income up to a yearly ceiling, and the money is locked until shortly before retirement apart from a list of exceptions. The federal tax act speaks of recognised forms of tied self-provision (*anerkannte Formen der gebundenen Selbstvorsorge*); the Federal Council's ordinance, known as BVV 3, sets the forms and the ceilings. This page rests on that ordinance in its version of 1 January 2025 and on two federal tax acts, all tier 1 and all read in German. The ordinance itself never uses the name pillar 3a; an official circular does ('''+C12+''', para. 5).

## How it works

- **Two forms.** Tied pension insurance with an insurer, and a tied pension agreement with a bank foundation, each serving pension provision exclusively and irrevocably ('''+B3+''', paras. 11–13).
- **Who may pay in.** Employees and the self-employed, who deduct the contributions from income for the direct taxes of the Confederation, the cantons and the communes ('''+B3+''', para. 67). Two working spouses can each claim the deduction ('''+B3+''', para. 68). Contributions can continue until at most five years after the reference age ('''+B3+''', para. 69).
- **The yearly ceiling (Art. 7).** For a person who belongs to a pension fund, 8 percent of the upper limit amount set in the occupational pensions act. For a person who does not, 20 percent of earned income and at most 40 percent of that amount. The ordinance names no franc amount ('''+B3+''', para. 67).
- **Making up missed years (Art. 7a).** Since 1 January 2025 a buy-in for past years is allowed on three conditions: unused room in the ten preceding years, entitlement to contribute in those years, and the current year's contribution paid in full ('''+B3+''', para. 75). A buy-in is capped at the unused room and at 8 percent of the upper limit amount, and each year's gap can be filled only once ('''+B3+''', paras. 76–77). Gaps from before 1 January 2025 cannot be filled ('''+B3+''', para. 100).
- **Getting the money out (Art. 3).** Old-age benefits may be paid at the earliest five years before the reference age, fall due at that age, and can be deferred by at most five years by a holder who proves continued gainful work ('''+B3+''', para. 26). Earlier payment is allowed on a full federal disability pension, on a change to a different kind of self-employment, in the cash-payment cases of the vested benefits act, and, every five years, for a home for own use or the repayment of mortgage loans ('''+B3+''', paras. 27–29).
- **What the money may be held in (Art. 5).** With a bank foundation it is a savings deposit or, through a bank, securities under the investment rules of the occupational pensions ordinance applied by analogy; two kinds of fund are excluded ('''+B3+''', paras. 59 and 61). Those rules cap shares at 50 percent of assets, among other limits; see [[asset-allocation]].
- **On death and divorce.** The order of beneficiaries starts with the spouse or registered partner, then descendants, supported persons and a partner of five unbroken years, then parents, siblings and other heirs ('''+B3+''', para. 16). When the matrimonial property regime ends other than by death, claims can be assigned to the spouse and are moved to the spouse's own recognised form or pension fund ('''+B3+''', para. 50).

## The ceiling in francs

The ordinance gives percentages of an amount set elsewhere. The occupational pensions ordinance lists its limit amounts, in force since 1 January 2025, as 22,680, 3,780, 26,460 and 90,720 francs ('''+BV2+''', paras. 76 and 85), without labelling which is the upper limit amount. If it is 90,720 francs, the ceilings are 7,257.60 francs for a person with a pension fund and 36,288 francs for a person without one (this page's arithmetic on this page's reading). The tax administration publishes the amounts each year; that publication is not yet captured, so the figures stay a reading until it is.

## Tax

- **On the way in.** For direct federal tax, contributions to recognised forms are deducted from income, and the Federal Council sets the forms and the amounts ('''+DBG+''', para. 200). The act that frames cantonal taxes allows the deduction "bis zu einem bestimmten Betrag" (in English: up to a certain amount) and gives no amount ('''+ST+''', para. 120).
- **On the way out.** Payouts are taxable income, lump sums included ('''+DBG+''', para. 141). For direct federal tax a lump sum is taxed apart from other income at one fifth of the ordinary tariff ('''+DBG+''', paras. 256–259). For cantonal tax it is taxed alone at a full annual tax, at a rate the frame act leaves to the canton ('''+ST+''', para. 157).
- **Compared with an ordinary account.** A Swiss private investor's capital gains are already tax-free outside pillar 3a, so the relief here is the deduction on the way in and the separate, lower tax on the way out, in return for the lock-in (this page's reading). See [[tax-advantaged-accounts]].

## Criticisms and limits

- **Rules, not products.** No source in the wiki covers the fees, the funds on offer or the returns of any pillar 3a foundation or insurer.
- **One version.** The ordinance as of 1 January 2025; a version dated 1 June 2027 is listed by the official site and was not read.
- **What sits in other laws.** The upper limit amount, the reference age in years and the cash-payment cases are in the occupational pensions act and the vested benefits act, neither of which is read.
- **Tax at payout by canton** depends on the canton's own tariff, which no source here gives.

## In practice

The creators' order of saving on [[financial-order-of-operations]] puts a tax-sheltered account early. This page records the Swiss account that corresponds to it in shape; it does not say how much of anyone's saving belongs in it.

## Gaps

- The tax administration's yearly publication of the ceilings in francs.
- The occupational pensions act and the vested benefits act.
- What pillar 3a products cost, from providers' own fee schedules, and a comparison of saving inside and outside pillar 3a after all taxes.
- The treatment of pillar 3a on leaving Switzerland.

## Related

- [[tax-advantaged-accounts]]
- [[funded-pensions]]
- [[swiss-cantonal-taxes]]
- [[asset-allocation]]
- [[housing-as-an-investment]]
- [[retirement-withdrawal-rates]]
''')

newpage('concepts/swiss-cantonal-taxes.md', '''---
type: concept
title: "Swiss cantonal taxes: the federal frame"
aliases: ["cantonal taxes", "Kantonssteuern", "wealth tax", "Vermögenssteuer", "Steuerharmonisierungsgesetz", "tax harmonisation act", "land gains tax", "Grundstückgewinnsteuer"]
tags: [switzerland, tax, wealth, property]
created: 2026-12-25
updated: 2026-12-25
---

# Swiss cantonal taxes: the federal frame

A Swiss resident pays income tax to the Confederation and, on top, income and wealth taxes to the canton and the commune. A federal act, the Tax Harmonisation Act (*Steuerharmonisierungsgesetz*, StHG), prescribes which taxes every canton must levy and what they fall on. It sets no rates. This page records that frame from the act's version of 1 January 2025 (tier 1, read in part: Art. 1 to 19 and the closing provisions). What a given canton charges is in no source here, and the owner's canton is not recorded.

## How it works

- **What every canton must levy.** An income tax and a wealth tax on natural persons, a profit tax and a capital tax on legal persons, a tax at source, and a tax on gains from land ('''+ST+''', para. 15).
- **What stays cantonal.** "Sache der Kantone bleibt insbesondere die Bestimmung der Steuertarife, Steuersätze und Steuerfreibeträge." (in English: it remains for the cantons in particular to set the tax tariffs, tax rates and tax-free amounts) ('''+ST+''', para. 14). Where cantonal law contradicts the act, the act applies directly ('''+ST+''', para. 556).
- **Capital gains on movable private assets are exempt.** They are on the act's closed list of exemptions; the exception it reserves is the transfer of shares in real-estate companies, where cantonal law taxes it ('''+ST+''', paras. 52 and 166).
- **Dividends and fund income are taxable.** Dividends from a holding of at least 10 percent are taxable at 50 percent at the least, and a canton may tax more ('''+ST+''', para. 47). Income from fund units is attributed to the investors in proportion, with no condition that it be paid out ('''+ST+''', para. 51).
- **Wealth tax.** It falls on all net wealth, at market value, as it stands at the end of the tax period; household effects and personal items are exempt ('''+ST+''', paras. 174, 177, 179 and 195).
- **Debt interest.** Private debt interest is deductible up to taxable investment income plus 50,000 francs, in the version of 1 January 2025 ('''+ST+''', para. 120).
- **Deductions are a closed list.** Management by third parties is named only for private real property ('''+ST+''', paras. 121 and 123).
- **Gains from land.** The tax falls on gains from private real property above its investment costs, is deferred when an owner-occupied home is replaced by another in Switzerland, and must weigh more heavily on short-term gains ('''+ST+''', paras. 165, 167 and 169).
- **Pension lump sums** are taxed alone at a full annual tax, with no rate given ('''+ST+''', para. 157). See [[swiss-pillar-3a]].

## Where the frame differs from direct federal tax

By comparison with the Federal Act on Direct Federal Tax in its version of 2 September 2026 (this page's reading of the two source pages):

- The federal tax has no wealth tax and no tax on gains from land ('''+DBG+''', para. 11).
- The federal act exempts gains on all private assets ('''+DBG+''', para. 75); the frame act exempts them only on movable ones, and land goes to the separate tax.
- Dividends from large holdings count at 70 percent federally ('''+DBG+''', para. 114), against a floor of 50 percent for the cantons.
- The federal act names a deduction for the cost of managing private securities and for foreign tax that cannot be reclaimed ('''+DBG+''', para. 191); the frame act names neither.

## Criticisms and limits

- **A frame only.** No rate, tariff or allowance, and no cantonal law, ordinance, circular or court decision.
- **Read in part.** The titles on legal persons, tax at source, procedure and offences were not read beyond single sentences. Versions dated 2028, 2029 and 2032 are listed by the official site and were not read, so changes already decided, among them those on the taxation of homes, are not reflected.
- **Professional trading.** The words for securities trading as a business do not occur in the act, so whether a canton applies the federal test stays open; see [[professional-securities-trading-switzerland]].

## In practice

For an investor the frame says three things that hold in every canton (this page's reading): dividends and interest are income, gains on privately held shares and funds are not, and the whole portfolio counts towards wealth tax at its market value at the end of the year. How much that costs depends on the canton and the commune.

## Gaps

- The owner's canton, and that canton's tax act, tariffs and wealth tax allowances.
- How securities are valued for wealth tax in practice (the tax administration's list of year-end prices).
- Cantonal practice on trading as a business.
- The versions of the act dated 2028, 2029 and 2032.

## Related

- [[professional-securities-trading-switzerland]]
- [[swiss-pillar-3a]]
- [[withholding-tax]]
- [[swiss-securities-transfer-duty]]
- [[housing-as-an-investment]]
- [[tax-advantaged-accounts]]
- [[dividends-and-buybacks]]
''')

newpage('concepts/swiss-financial-services-rules.md', '''---
type: concept
title: Swiss rules for financial service providers (FIDLEG)
aliases: ["FIDLEG", "FinSA", "Financial Services Act", "Finanzdienstleistungsgesetz", "Basisinformationsblatt", "key information document", "client classification", "execution-only", "ombudsman"]
tags: [switzerland, regulation, brokers, funds, investor-protection]
created: 2026-12-25
updated: 2026-12-25
---

# Swiss rules for financial service providers (FIDLEG)

The Financial Services Act (*Finanzdienstleistungsgesetz*, FIDLEG) sets what a bank, broker or adviser owes a client in Switzerland: how clients are classed, what must be checked and disclosed, which documents a product needs, and where a client can complain. This page rests on the act alone, in its version of 1 October 2026 (tier 1, read in full, in German). The Federal Council's ordinance, the fund act and all guidance are unread, so several questions that matter to the owner stay open.

## How it works

- **Who is covered.** Whoever commercially provides financial services "in der Schweiz oder für Kundinnen und Kunden in der Schweiz" (in English: in Switzerland or for clients in Switzerland) ('''+FI+''', para. 16). The act does not say when a client counts as being in Switzerland.
- **Three classes of client.** Private, professional and institutional; a private client is any client who is not professional ('''+FI+''', paras. 22–23). As of 1 October 2026 a private person can declare in writing that they want to count as professional with assets of at least 2 million francs, or with 500,000 francs plus the knowledge to understand the risks ('''+FI+''', paras. 36–37 and 43).
- **Execution only.** A provider that only executes or passes on orders makes no appropriateness or suitability check and must say so beforehand ('''+FI+''', paras. 59–60).
- **The key information document (*Basisinformationsblatt*).** Before a financial instrument is offered to private clients, its producer has to draw one up ('''+FI+''', para. 209). Fund units are financial instruments, and the exception covers only shares and plain debt securities ('''+FI+''', paras. 16 and 213). An equivalent foreign document can replace it, and which documents are equivalent is left to the Federal Council ('''+FI+''', paras. 214 and 221). For pure order execution none has to be made available unless one already exists for the instrument ('''+FI+''', para. 50).
- **Payments from third parties.** A provider may keep them only if the client was expressly told beforehand and waived them; otherwise it passes them on in full ('''+FI+''', para. 91).
- **Foreign providers.** Client advisers of foreign providers may act in Switzerland only once entered in a public register; the Federal Council can exempt only those who serve professional or institutional clients ('''+FI+''', paras. 96–97).
- **Complaints.** Providers serving private clients must join an ombudsman's office, which mediates and does not decide; a civil action stays open ('''+FI+''', paras. 269, 270 and 274).
- **Penalties.** Fines reach 100,000 or 500,000 francs, for intent only, and do not apply to firms under prudential supervision ('''+FI+''', paras. 297–301).

## The open question: US-listed funds

European rules stop brokers from selling US-listed funds to retail clients because those funds have no European key information document; see [[etfs-for-european-investors]]. Whether the same holds for a Swiss resident is not answered by the act (this page's reading of the source page):

- **Settled by the text.** Switzerland has its own document, and the act never mentions the EU, the EEA, the UK or the US. Fund units fall under the duty. The duty is the producer's and is triggered by an offer to private clients. An execution-only provider need not hand one over if none exists. No article forbids a client to buy or penalises the client. Professional status takes a person outside the duty.
- **Not settled.** Whether a broker's screen plus an unprompted order is an offer; which foreign documents count as equivalent; what "already exists" means in practice; whether the act reaches a broker abroad. The act also reserves an approval duty for foreign funds under the fund act, which the wiki does not hold ('''+FI+''', para. 178).

## Criticisms and limits

- **The act alone.** No ordinance, guidance, court decision or broker's terms. Statements above that something is absent from the act rest on word searches of the capture.
- **One version,** of 1 October 2026, in German; the English renderings are the wiki's.
- **Rules, not conduct.** What Swiss banks and brokers in fact disclose or keep is in no source; see [[investment-industry-incentives]].

## In practice

The planned broker describes its service as non-advised, which matches the act's execution-only case. Whether its UK company counts as serving clients in Switzerland, whether it has joined a Swiss ombudsman's office and whether it has registered advisers are open; see [[interactive-brokers]].

## Gaps

- The ordinance to the act, for which foreign documents are equivalent and when an offer exists.
- The fund act (*Kollektivanlagengesetz*), for the approval of foreign funds.
- The broker's own statement on which funds a Swiss resident may buy, and its Swiss client terms.
- The supervisor's guidance.

## Related

- [[etfs-for-european-investors]]
- [[interactive-brokers]]
- [[investment-industry-incentives]]
- [[index-funds]]
- [[order-types]]
''')

# ---- existing pages
sub(TAA, '- No other source describes a Swiss account or pension scheme. Swiss investment taxes are on',
 '- The Federal Council\'s ordinance on tied self-provision, known as BVV 3, is read in its version of 1 January 2025. It sets the two recognised forms, who may pay in, the yearly ceiling as a percentage of an amount fixed in pension law, a buy-in for missed years since 2025, and the withdrawal rules ('+B3+', paras. 11–13, 26–29, 67 and 75–77). See [[swiss-pillar-3a]].\n'
 '- The ordinance on occupational pensions (BVV 2) is read in part. An employer\'s contribution rate must be the same in every plan it offers ('+BV2+', para. 33); the ordinance has nothing on an employer match in the American sense. See [[funded-pensions]].\n'
 '- No source describes what Swiss pension products cost or earn. Swiss investment taxes are on [[swiss-cantonal-taxes]],')
sub(TAA, '- What the recognised forms of tied self-provision are, who may pay in, the yearly amounts, what may be held in them and the withdrawal rules. The act leaves forms and amounts to the Federal Council, and that ordinance was not read. One circular names pillar 3a without describing it.',
 '- The yearly pillar 3a ceilings in francs as the tax administration publishes them, the reference age in years, and the tax on payouts by canton. The ordinance itself is read; see [[swiss-pillar-3a]].')
sub(TAA, '- How wealth is taxed, and how cantons tax dividends and capital gains.',
 '- The rates and allowances of the cantonal income and wealth taxes, which depend on the canton. The frame every canton must follow is read; see [[swiss-cantonal-taxes]].')
sub(FP, 'The one Swiss source is the Federal Act on Direct Federal Tax, in its version of 2 September 2026, and it has only the tax side.',
 'The Federal Act on Direct Federal Tax, in its version of 2 September 2026, has the tax side.')
sub(FP, 'How the three are organised and funded, and what they pay, is in no source. See [[tax-advantaged-accounts]].',
 'Two ordinances, read on 25 December 2026, fill part of the rest. For the second pillar, the ordinance on occupational pensions sets what a pension fund may invest in; see [[asset-allocation]]. Only funds that insure nothing but salary parts above one and a half times the upper limit amount may let members choose among investment strategies, at most ten ('+BV2+', paras. 35–36), and the result of a chosen strategy is credited to those who chose it ('+BV2+', para. 39). For a salary above 22,680 francs from one employer at least 3,780 francs must be insured, amounts in force since 1 January 2025 ('+BV2+', paras. 76 and 85). A plan may let members retire at 58 at the earliest ('+BV2+', para. 51). For the third pillar see [[swiss-pillar-3a]]. What the first and second pillars pay, how they are funded, and the acts above the two ordinances are in no source. See [[tax-advantaged-accounts]].')
sub(HO, 'One source, the Federal Act on Direct Federal Tax, and only for that tax.', 'The main source is the Federal Act on Direct Federal Tax, for that tax; two more federal texts, read on 25 December 2026, add the cantonal frame and one pension rule.')
sub(HO, '- **Not in any source:** cantonal and communal taxes on a home, the tax on wealth, tax on the gain when a home is sold, and present Swiss prices, rents and mortgage terms.',
 '- **The cantonal frame.** Every canton must levy a tax on gains from private real property above its investment costs. It is deferred when an owner-occupied home is replaced by another in Switzerland, and it must weigh more heavily on short-term gains ('+ST+', paras. 165, 167 and 169). A home also counts towards the cantonal wealth tax, which falls on all net wealth ('+ST+', para. 174). The act sets no rates; see [[swiss-cantonal-taxes]]. Whether its later versions mirror the federal change of 2029 was not checked.\n'
 '- **Pension money for a home.** Pillar 3a savings may be drawn early, every five years, for a home for own use or to repay mortgage loans ('+B3+', paras. 28–29). See [[swiss-pillar-3a]].\n'
 '- **Not in any source:** the rates of any canton or commune, and present Swiss prices, rents and mortgage terms.')
add(PST, 'Evidence',
 'The act that frames cantonal taxes, read on 25 December 2026, has the same two categories of assets, the same cap on debt interest and the same seven-year carry-forward of business losses ('+ST+', paras. 52, 99–100, 120 and 143). The words for securities trading as a business do not occur in it, so it does not say whether a canton applies the federal test. See [[swiss-cantonal-taxes]].')
sub(ETF, '- **US-listed ETFs:** whether a Swiss resident can buy them. One broker blocks them for retail clients in the EEA and the UK and does not say where a Swiss resident stands.',
 '- **US-listed ETFs:** whether a Swiss resident can buy them. One broker blocks them for retail clients in the EEA and the UK and does not say where a Swiss resident stands. The Swiss Financial Services Act is now read and does not settle it: Switzerland has its own key information document, the duty to draw one up is the producer\'s and is triggered by an offer to private clients, and an execution-only provider need not hand one over if none exists ('+FI+', paras. 50 and 209). Open are whether a broker\'s screen is an offer and which foreign documents count as equivalent. See [[swiss-financial-services-rules]].')
append_line(ETF, '- The alternatives it names: the European versions that many US fund firms issue',
 'For Switzerland the act sets the thresholds for a private person who wants to count as professional: assets of at least 2 million francs, or 500,000 francs plus the knowledge to understand the risks, as of 1 October 2026 ('+FI+', paras. 36–37 and 43).')
sub(III, '- The sources are American and British. None describes how banks, advisers or fund sellers are paid in Switzerland.',
 '- The sources are American and British. None describes how banks, advisers or fund sellers are in fact paid in Switzerland. The Swiss Financial Services Act gives the legal condition only: a provider may keep payments from third parties if the client was expressly told beforehand and waived them, and otherwise passes them on in full ('+FI+', para. 91). See [[swiss-financial-services-rules]].')
sub(IBK, 'A queued video, not yet read, also names', 'A beginner\'s video also names')
sub(IBK, '|Yang Jan 2025, queued]]', '|Yang Jan 2025]]')
before(IBK, '- **Swiss taxes and duties** on trades made through a foreign broker.',
 '- **Swiss conduct rules.** The Swiss Financial Services Act covers whoever provides financial services for clients in Switzerland ('+FI+', para. 16). Open: whether the UK company the owner would contract with counts as doing so, whether it has joined a Swiss ombudsman\'s office, and whether it has advisers in the Swiss register. The act also requires separate express consent before a provider lends out a client\'s securities ('+FI+', para. 75), which bears on the margin section above. See [[swiss-financial-services-rules]].')
finish()
