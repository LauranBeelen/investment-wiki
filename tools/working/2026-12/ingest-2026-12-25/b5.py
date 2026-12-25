import sys; sys.path.insert(0, '/tmp/claude-0/s/731405281177/scratchpad')
from ed import *
E = 'entities/nischa-shah.md'
sub(E, 'Three sources are ingested: that interview and two of her own videos.', 'Five sources are ingested: that interview and four of her own videos.')
append_line(E, '- She studied finance, qualified as a chartered accountant and spent nine years in banking',
 'In April 2025 she says the nine years were spent "understanding how the top 1% manage their money" ('+SA+', 00:00), which sits beside her statement in the interview that her work was on deals.')
sub(E, 'pitched twice in each of her own videos with figures that cannot be checked', 'pitched twice in each of her videos of June and July 2026 with figures that cannot be checked')
append_line(E, '- What she promotes: a free investing workshop',
 'In October 2026 it is pitched three times, and the choice of fund is again left to it ('+SO+', 00:32, 09:28, 18:51).')
append_line(E, '- Her descriptions link "My favourite investment platforms"',
 'Her video of April 2025 is taught on that toolkit and pitches it four times, with a discount code for "the first 500 people" ('+SA+', 02:04, 25:46–26:47, 53:24–54:25). Its description links a savings platform and Trading 212 ('+SA+', description).')
before(E, '| [[doac-nischa-shah-interview\\|Shah interview 2025]] | A 2 hour 9 minute interview',
 '| '+SAt+' | A 54 minute video, 28 April 2025: a yearly budget, two ways to repay debt, goals by time horizon, a 50/30/20 split, a bond share by age, car rules and a rent-or-buy example | The title promises "Financial Literacy in 54 Minutes" and the opening the methods of "the top 1%". The content is a budgeting and saving checklist taught on her paid spreadsheets |')
after(E, '| [[nischa-what-id-buy-2026\\|Shah Jul 2026]] | A 14 minute beginner video',
 '| '+SOt+' | A 19 minute beginner video, 18 October 2026: seven questions, from why to invest to how much to hold in bonds | The title names 2027. It names no fund, broker or fee, and leaves the choice of fund to the workshop |')
after(E, '- June 2026: about 80% of her investments in diversified funds',
 '- October 2026: index funds are "what makes up 80% of my portfolio" ('+SO+', 07:51).')
sub(E, 'How the three differ:', 'How the five differ:')
append_line(E, '- Debt: clear everything charging more than 8% in 2025;',
 'The 8% line is already in her April 2025 video, with a reason, and it is back in October 2026 ('+SA+', 30:30; '+SO+', 14:12).')
append_line(E, '- Emergency fund: three or six months in 2025;',
 'In April 2025 it is one month before the debt and three to six after; in October 2026 one month, then three, then six ('+SA+', 29:58–31:01; '+SO+', 14:42).')
append_line(E, '- Saving: 15% for "future you",',
 'In April 2025 the split is 50/30/20, so 20% ('+SA+', 23:43–24:14). In October 2026 she gives 10 to 20% of take-home pay ('+SO+', 14:42).')
append_line(E, '- Funds: index funds explained through the S&P 500 in 2025;',
 'In October 2026 her monthly purchase is "global diversified funds" ('+SO+', 18:51).')
append_line(E, '- Property: figures for her London flat in 2025;',
 'In April 2025 she works an example that favours neither side ('+SA+', 49:15–51:19).')
after(E, '- Property: figures for her London flat in 2025;',
 '- Bonds: no rule in the interview or in the videos of June and July 2026. In April 2025 and October 2026 the share is the age rounded up to the nearest five, less 10 ('+SA+', 37:14; '+SO+', 17:17). See [[asset-allocation]].')
sub(E, '\nTwo more of her videos are captured and queued, not yet read: "Master Financial Literacy in 54 Minutes" (uploaded 28 April 2025) and "Ex-Banker Explains: How to Invest for Beginners in 2027" (uploaded 18 October 2026).\n', '')

Y = 'entities/humphrey-yang.md'
sub(Y, "Two of his videos are ingested: a 26 minute beginner's guide uploaded on 28 November 2025 and a 15 minute video on renting against buying a home uploaded on 31 May 2023. Both are tier 4:",
 "Three of his videos are ingested: a 52 minute guide uploaded on 31 January 2025, a 26 minute beginner's guide uploaded on 28 November 2025, and a 15 minute video on renting against buying a home uploaded on 31 May 2023. All three are tier 4:")
after(Y, '- He has a Roth IRA at Robinhood,',
 '- He owns shares in Robinhood. He says he bought them from February to August 2024 and that the position has more than doubled; nothing is shown ('+YJ+', 30:17). In the same video he names M1 Finance, Fidelity and Robinhood as the brokers he uses and recommends to beginners ('+YJ+', 21:01–21:33).\n'
 '- In January 2025 he shows an M1 Finance account that he says he opened with $50,000 on 25 November 2024. All of it is in a three-fund portfolio, which he sets at 60% US shares, 30% international shares and 10% bonds ('+YJ+', 34:53–35:24, 33:51).\n'
 '- He ran a paid community in which he posted his purchases and sales. The description of the video that pitches it now marks it discontinued ('+YJ+', 30:17, description).')
append_line(Y, '- He reads out no sponsorship. He names Robinhood three times',
 'Ten months earlier he had said that he owned its shares ('+YJ+', 30:17).')
after(Y, '> In the video he says he would "probably stay away from Vanguard"',
 '>\n> In his video of January 2025 Vanguard is on his list of brokers with no comment, and the same sign-up link is in the description ('+YJ+', 21:01, description).')
before(Y, 'What the renting video argues:',
 'What the guide of January 2025 adds ('+YJ+'):\n\n'
 '- The same case for investing, the same passage from Maggiulli and the same 2012 example as the later guide (07:43–09:15). For corroboration the two guides are one voice.\n'
 '- A glossary of ten terms and three ways to group shares (10:49–16:26).\n'
 '- Fundamental against technical analysis, five company measures, and "soft" factors shown on his own purchase of Robinhood shares (23:07–30:17). See [[intrinsic-value]].\n'
 '- A three-fund portfolio of 60/30/10, so the earlier guide is not US-only (32:19–33:51). See [[asset-allocation]] and [[global-diversification]].\n'
 '- Demonstrations in the M1 Finance and Fidelity apps (34:53–47:17). See [[order-types]].\n'
 '- US tax on gains: short-term and long-term rates, and tax loss harvesting (47:47–50:21). None of it describes Switzerland.\n\n'
 'Points to treat with care in it:\n\n'
 '- The title says "2026/2027" on a video of January 2025.\n'
 '- A ranking of assets taken from another creator\'s street-quiz clip puts shares first at 5.2% a year and real estate tenth at 3% (02:04). See [[long-run-asset-returns]].\n'
 '- Here the Federal Reserve\'s target is 2% (04:08). In the later guide it is "2 to 3%".\n'
 '- Three figures look wrong as captioned. The source page lists them.\n')
sub(Y, '\nOne more of his videos is captured and queued, not yet read: "Stock Market for Beginners 2026/2027 – The Ultimate Investing Guide" (uploaded 31 January 2025). Nothing on this page comes from it.\n', '')

B = 'analyses/beginner-investing-videos-compared.md'
before(B, '### For a Swiss resident',
 '### Two more guides by the same creators\n\n'
 'Two further beginner guides were read on 25 December 2026: '+SO+' and '+YJ+'. They are not added to the tables above, because each repeats a video that is already in them. What they add:\n\n'
 '- **They fit the agreed core.** Both make an index fund the main holding, show a fallen giant, quote 8 to 10% a year and promote something of the creator\'s own ('+SO+', 07:51, 07:19, 02:05, 00:32; '+YJ+', 19:29, 20:00, 01:02, 30:17).\n'
 '- **A stock and bond split.** The five videos above give none. Shah now gives a rule by age, and Yang his own 60/30/10 ('+SO+', 17:17–17:48; '+YJ+', 33:51). See [[asset-allocation]].\n'
 '- **Yang\'s earlier guide is not US-only.** 30% of his three-fund portfolio is international ('+YJ+', 33:51).\n'
 '- **Cash and debt first.** Shah has both steps, with a debt line of 8%. Yang has neither ('+SO+', 14:12–14:42).\n'
 '- **The template crosses creators.** Shah\'s video of October 2026 shares two set pieces with Yang\'s of January 2025: the 2012 example of a market called overpriced, and a ticker explained as an airport code with London Heathrow as the case ('+YJ+', 08:44–09:15, 18:27; '+SO+', 10:31, 12:37).\n'
 '- **Named origins.** Shah names Vanguard and J.P. Morgan for two figures, without titles ('+SO+', 11:33, 13:08). Neither has been read.\n'
 '- **A stake in a recommended broker.** Yang says he owns Robinhood shares and recommends Robinhood ('+YJ+', 21:01–21:33, 30:17). See [[investment-industry-incentives]].\n')
after(B, '- The original of the one argument that is sourced:',
 '- The Vanguard comparison of lump-sum and regular investing and the J.P. Morgan figures on record highs, which Shah names in October 2026.')

X = 'index.md'
after(X, '- [[nischa-changing-how-i-invest]]:',
 '- [[nischa-financial-literacy-54-minutes]]: Nischa Shah\'s 54-minute personal-finance checklist, April 2025, taught on her own paid spreadsheets. Two ways to repay debt, a 50/30/20 budget, a bond share by age, two car rules and a rent-or-buy example. Nothing sourced.\n'
 '- [[nischa-how-to-invest-for-beginners]]: Nischa Shah\'s seven questions for a beginner, October 2026, under a title dated 2027. Close to her July video. Names Vanguard and J.P. Morgan for two figures, without titles.')
after(X, '- [[yang-investing-2026-beginners-guide]]:',
 '- [[yang-stock-market-for-beginners]]: Humphrey Yang\'s 52-minute US guide, January 2025, under a title dated 2026/2027. The earlier and longer form of his November guide, with a glossary, five company measures, a three-fund split, two broker demonstrations and US tax on gains.')
sub(X, 'Captured and not yet filed. Reasons are in [[source-suggestions-2026-12]].\n\n- [[yang-stock-market-for-beginners]]: Humphrey Yang\'s main beginner guide, 2025.\n- [[nischa-financial-literacy-54-minutes]]: Nischa Shah\'s personal-finance summary, 2025.\n- [[nischa-how-to-invest-for-beginners]]: Nischa Shah\'s beginner guide, October 2026.\n',
 'None. Every captured source is filed as of 25 December 2026.\n')

V = 'overview.md'
sub(V, 'The wiki rests on 113 sources:', 'The wiki rests on 116 sources:')
sub(V, '43 YouTube videos,', '46 YouTube videos,')
sub(V, 'Another 3 videos are captured and queued.', 'No captured source is waiting to be read.')
sub(V, '| 4, unverified or promotional | 26 |', '| 4, unverified or promotional | 29 |')

S = 'analyses/source-suggestions-2026-12.md'
sub(S, 'Ten of those have since been read and three are still queued.', 'All 13 have since been read, the last three on 25 December 2026.')
sub(S, "| The channel's main guide; probably repeats what is already here |",
 "| The channel's main guide; probably repeats what is already here. Read on 2026-12-25: it does, as the earlier and longer form of his November 2025 guide. New are US tax on gains, five company measures and his holding of Robinhood shares |")
sub(S, "| Her summary of the checklist; probably repeats what is already here |",
 "| Her summary of the checklist; probably repeats what is already here. Read on 2026-12-25: a walk through her paid toolkit. New are two ways to repay debt, a 50/30/20 split, a bond rule by age, two car rules and a rent-or-buy example |")
sub(S, "| Her October 2026 guide; a check on whether her advice moved |",
 "| Her October 2026 guide; a check on whether her advice moved. Read on 2026-12-25: close to July 2026. The 8% debt line is back and the emergency fund is one, three, then six months. She names Vanguard and J.P. Morgan for two figures |")
sub(S, '| Vanguard research on lump-sum versus regular investing | 2 | [[dollar-cost-averaging]] |',
 '| Vanguard research on lump-sum versus regular investing. Shah quotes a result from it in October 2026, without a title ([[nischa-how-to-invest-for-beginners]]) | 2 | [[dollar-cost-averaging]] |\n'
 '| J.P. Morgan\'s figures on returns in the year after the S&P 500 closes at a record high, from 1988. Shah quotes them in October 2026 without a title, so the publication has still to be identified ([[nischa-how-to-invest-for-beginners]]). Added 2026-12-25, as the owner agreed | 2–3 | [[time-in-the-market]] |')
sub(S, '| Nick Maggiulli, "Just Keep Buying" and his articles | 3 | The one named source in the beginner videos |',
 '| Nick Maggiulli, "Just Keep Buying" and his articles. Yang links the article in the description of his January 2025 video ([[yang-stock-market-for-beginners]]); its host is not yet allowed | 3 | The one named and linked source in the beginner videos |')
finish()
