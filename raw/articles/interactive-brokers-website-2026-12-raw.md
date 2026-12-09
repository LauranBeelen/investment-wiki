# Raw capture: Interactive Brokers website: pages on accounts, fees, market data, orders, routing, paper trading and the API (December 2026)

- Site: www.interactivebrokers.co.uk, www.interactivebrokers.com
- Author: the site's owner; no author is named on the pages
- Published: not stated on the pages; they are reference pages that change without notice
- Retrieved: 2026-12-09, all parts
- Method: 30 pages downloaded by `tools/article_capture.py --into` and written as 39 parts; 51299 words, 3413 numbered paragraphs.
- Reading aid: the number in square brackets at the start of each paragraph was added at capture, for citing. The numbers run on from one part to the next. Headings are not numbered. A table row is one paragraph, with its cells separated by a vertical bar.
- Not captured: 78 image(s), each marked where it stood with its address; the pages' menus, forms and footers; anything a page loads only after a click.

| Part | Page | Text taken from | Words | Paragraphs | URL |
|---|---|---|---|---|---|
| 1 | How can I transfer my account to IB Switzerland? | the page's `article` element | 125 | 1–4 | https://www.interactivebrokers.com/support/faq/content/transfer-account-ib-switzerland-61914746 |
| 2 | Which IBKR entity carries my account? | the page's `article` element | 271 | 5–26 | https://www.interactivebrokers.com/support/faq/content/ibkr-entity-carries-account-38458938 |
| 3 | IBUK Services Guide / Interactive Brokers U.K. Limited | the page's `main` element | 2413 | 27–128 | https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php |
| 4 | Account Guide / Interactive Brokers U.K. LimitedDifferent type of investments: stock tradingTrust AccountsFamilyISASIPPFamily OfficeSmall BusinessAdvisorMoney ManagerBroker & FCMPTGTitleCompliance OfficersAdministrators: section `uk-disclosure` | the element with id `uk-disclosure` | 172 | 129–135 | https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#uk-disclosure |
| 5 | Client Protection - Strength and Security / Interactive Brokers U.K. Limited | the page's `main` element | 1317 | 136–155 | https://www.interactivebrokers.co.uk/en/general/security-investor-protection.php |
| 6 | Financial Strength - Strength and Security / Interactive Brokers U.K. Limited | the page's `main` element | 447 | 156–176 | https://www.interactivebrokers.co.uk/en/general/financial-strength.php |
| 7 | Account Guide / Interactive Brokers U.K. LimitedDifferent type of investments: stock tradingTrust AccountsFamilyISASIPPFamily OfficeSmall BusinessAdvisorMoney ManagerBroker & FCMPTGTitleCompliance OfficersAdministrators | the page's `main` element | 2315 | 177–275 | https://www.interactivebrokers.co.uk/en/accounts/account-guide.php |
| 8 | Traders and Investors / Interactive Brokers U.K. LimitedProfessional PricingGlobal MarketsTrading TechnologyA Broker You Can TrustInvestors MarketplaceAccount StructureOpen Account | the page's `main` element | 1946 | 276–395 | https://www.interactivebrokers.co.uk/en/accounts/individual.php |
| 9 | Commissions & Fees / Interactive Brokers U.K. Limited | the page's `main` element | 885 | 396–472 | https://www.interactivebrokers.co.uk/en/pricing/commissions-home.php |
| 10 | Commissions Stocks / Interactive Brokers U.K. Limited | the page's `main` element | 10074 | 473–1481 | https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php |
| 11 | Commissions Spot Currencies / Interactive Brokers U.K. Limited | the page's `main` element | 659 | 1482–1502 | https://www.interactivebrokers.co.uk/en/pricing/commissions-spot-currencies.php |
| 12 | Other Fees / Interactive Brokers U.K. LimitedCorporate Actions & Dividend ProcessingTradingWithdrawals & Physical DepositsSecurity Transfer FeesPrime BrokerageStock LoanExposure Fee for High Risk AccountsAccount Maintenance and Reporting FeesPass-Through Custody & Maintenance Fees | the page's `main` element | 5216 | 1503–1913 | https://www.interactivebrokers.co.uk/en/pricing/other-fees.php |
| 13 | Market Data Pricing / Interactive Brokers U.K. Limited | the page's `main` element | 7093 | 1914–2329 | https://www.interactivebrokers.co.uk/en/pricing/market-data-pricing.php |
| 14 | Margin Trading / Interactive Brokers U.K. Limited | the page's `main` element | 464 | 2330–2361 | https://www.interactivebrokers.co.uk/en/trading/margin.php |
| 15 | Margin Rates and Financing / Interactive Brokers U.K. Limited | the page's `main` element | 1515 | 2362–2478 | https://www.interactivebrokers.co.uk/en/trading/margin-rates.php |
| 16 | Interest Rates / Interactive Brokers U.K. Limited | the page's `main` element | 2670 | 2479–2600 | https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php |
| 17 | Products ETF Trading / Interactive Brokers U.K. Limited | the page's `main` element | 835 | 2601–2677 | https://www.interactivebrokers.co.uk/en/trading/products-etfs.php |
| 18 | PRIIPs regulation | the page's `article` element | 1098 | 2678–2730 | https://www.interactivebrokers.com/support/faq/content/priips-regulation-1136192471 |
| 19 | What options do EEA and UK retail clients have for trading ETFs, especially those similar to US ETFs? | the page's `article` element | 337 | 2731–2750 | https://www.interactivebrokers.com/support/faq/content/options-eea-uk-retail-clients-691845113 |
| 20 | Dedicated to Best Price Execution / Interactive Brokers U.K. Limited | the page's `main` element | 574 | 2751–2767 | https://www.interactivebrokers.co.uk/en/trading/smart-routing.php |
| 21 | Interactive Brokers (U.K.) Limited Order Execution Policy / Interactive Brokers LLC | the page's `main` element | 1861 | 2768–2797 | https://www.interactivebrokers.com/en/accounts/legalDocuments/mifidExecPolicy.php |
| 22 | Order Types and Algos / Interactive Brokers U.K. Limited: section `marketModal` | the element with id `marketModal` | 98 | 2798–2812 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#marketModal |
| 23 | Order Types and Algos / Interactive Brokers U.K. Limited: section `limitModal` | the element with id `limitModal` | 85 | 2813–2827 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#limitModal |
| 24 | Order Types and Algos / Interactive Brokers U.K. Limited: section `stopModal` | the element with id `stopModal` | 355 | 2828–2845 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#stopModal |
| 25 | Order Types and Algos / Interactive Brokers U.K. Limited: section `stopLimitModal` | the element with id `stopLimitModal` | 333 | 2846–2864 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#stopLimitModal |
| 26 | Order Types and Algos / Interactive Brokers U.K. Limited: section `trailingModal` | the element with id `trailingModal` | 170 | 2865–2880 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#trailingModal |
| 27 | Order Types and Algos / Interactive Brokers U.K. Limited: section `trailingLimitModal` | the element with id `trailingLimitModal` | 212 | 2881–2896 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#trailingLimitModal |
| 28 | Order Types and Algos / Interactive Brokers U.K. Limited: section `bracketModal` | the element with id `bracketModal` | 1200 | 2897–3007 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#bracketModal |
| 29 | Order Types and Algos / Interactive Brokers U.K. Limited: section `outsideRTHModal` | the element with id `outsideRTHModal` | 133 | 3008–3024 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#outsideRTHModal |
| 30 | Order Types and Algos / Interactive Brokers U.K. Limited: section `stopProtectionModal` | the element with id `stopProtectionModal` | 374 | 3025–3055 | https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#stopProtectionModal |
| 31 | IB API / Interactive Brokers U.K. Limited | the page's `main` element | 882 | 3056–3160 | https://www.interactivebrokers.co.uk/en/trading/ib-api.php |
| 32 | Free Trial / Interactive Brokers U.K. Limited | the page's `main` element | 397 | 3161–3181 | https://www.interactivebrokers.co.uk/en/trading/free-trial.php |
| 33 | How can I open a paper trading account? | the page's `article` element | 265 | 3182–3202 | https://www.interactivebrokers.com/support/faq/content/open-paper-trading-account-37128282 |
| 34 | What are the limitations of the paper trading account? | the page's `article` element | 276 | 3203–3214 | https://www.interactivebrokers.com/support/faq/content/limitations-paper-trading-account-35807733 |
| 35 | Market data considerations for the paper trading account | the page's `article` element | 918 | 3215–3262 | https://www.interactivebrokers.com/support/faq/content/market-data-considerations-paper-trading-1136176599 |
| 36 | Paper Trading Account definition | the page's `entry-content` element | 434 | 3263–3278 | https://www.interactivebrokers.com/campus/glossary-terms/paper-trading-account/ |
| 37 | Using a Paper Account / Interactive Brokers / Documentation | the page's `article` element | 173 | 3279–3288 | https://www.interactivebrokers.com/docs/web-api/authentication/paper |
| 38 | Pacing Limitations / Interactive Brokers / Documentation | the page's `article` element | 316 | 3289–3321 | https://www.interactivebrokers.com/docs/web-api/trading/usage-and-availability/pacing-limitations |
| 39 | Installing & Configuring TWS for the API | the page's `main` element | 2391 | 3322–3413 | https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/ |

Everything below this line is the extracted text, unedited apart from the part headings and the paragraph numbers.

---

# Part 1. How can I transfer my account to IB Switzerland?

- URL: https://www.interactivebrokers.com/support/faq/content/transfer-account-ib-switzerland-61914746
- Text taken from: the page's `article` element
- Paragraphs 1–4

### Overview

[1] Currently Interactive Brokers Group has no legal entity operating in Switzerland with which clients can open an account.

### Account Management for Swiss Residents

#### Account Opening for Swiss Residents

[2] Clients residing in Switzerland open their accounts with [Interactive Brokers (U.K.) Limited](https://www.interactivebrokers.co.uk/en/home.php).

#### Transferring an Existing Account

[3] In order to transfer an existing IBKR account to another IBKR entity, you will first need to open a new account under the new entity using your new residential address. Once the account is open, you will need to request a manual transfer of assets. Please note that the manual transfer is not guaranteed and the process may take several weeks to complete.

### Additional Information

[4] - [How do I request a manual transfer of cash and/or assets between two IBKR accounts?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/60344413)

# Part 2. Which IBKR entity carries my account?

- URL: https://www.interactivebrokers.com/support/faq/content/ibkr-entity-carries-account-38458938
- Text taken from: the page's `article` element
- Paragraphs 5–26

[5] Account holders may confirm the IBKR entity through which their account is carried by reviewing the information located at the top of their Activity Statement.

[6] To check your Activity Statement:

[7] - Log in to [Client Portal](https://www.interactivebrokers.com/sso/resolver?action=ACCT_MGMT_MAIN)

[8] - Click Performance & Reports followed by Statements

[9] - In the Default Statements panel, select Activity

[10] - Select Period, Date, Format and Language

[11] - Click View or Download, as desired.

[12] - The IBKR entity is displayed at the top of the statement

[13] Interactive Brokers Group, Inc. conducts business through a number of broker subsidiaries as outlined below. The IBKR entity through which an account is carried is generally based upon the account holder's country of legal residency or, in the case of an entity, its country of formation. Note that certain entities maintain relationships with others for the purpose of providing services such as clearing and execution and this information is disclosed in the [Customer Agreement](https://individuals.interactivebrokers.com/en/index.php?f=1552).

[14] - [Interactive Brokers LLC (IB LLC)](http://www.interactivebrokers.com)

[15] - [Interactive Brokers Canada Inc (IBC)](http://www.interactivebrokers.ca)

[16] - [Interactive Brokers (U.K.) Limited (IBUK)](http://www.interactivebrokers.co.uk)

[17] - [Interactive Brokers Ireland Limited (IBIE)](http://www.interactivebrokers.ie/en/home.php)

[18] - [Interactive Brokers Australia Pty. Ltd. (IBA)](http://www.interactivebrokers.com.au)

[19] - [Interactive Brokers Hong Kong Limited (IBHK)](http://www.interactivebrokers.com.hk)

[20] - [Interactive Brokers (India) Pvt. Ltd. (IBI)](http://www.interactivebrokers.co.in)

[21] - [Interactive Brokers Securities Japan, Inc. (IBSJ)](http://www.interactivebrokers.co.jp)

[22] - [Interactive Brokers Singapore Pte. Ltd. (IBSG)](http://www.interactivebrokers.com.sg)

[23] If you are not yet a client, or want to confirm which entity would apply to you based on your country of residence, visit [Available Countries and Territories](https://www.interactivebrokers.com/en/accounts/open-account-country-list.php) to confirm whether your country is supported, and use [Choose Your Country or Region](https://www.interactivebrokers.com/en/choose-country-region.php) to be directed automatically to the correct IBKR entity's webpage for your location.

[24] Additional Information

[25] - [How do I download my Activity Statements?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/27290344)

[26] - [How do I download a confirmation letter for the account opening?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/40352533)

# Part 3. IBUK Services Guide | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php
- Text taken from: the page's `main` element
- Paragraphs 27–128

## IBUK Services Guide

(Image: https://www.interactivebrokers.co.uk/images/web/hero-forms-disclosures.jpg?v=1dde4f09fb797d13e10fdf67160265d0 (alternative text: Forms and Disclosures))

[27] Forms and Disclosures

### IBUK Services Guide

### IBUK Guide to our Services (Retail Clients)

[28] This reference guide provides a summary of our services, account types and other account features. This guide is for convenience only and is not a substitute for our terms and conditions. Please refer to the agreement that applies to your account type for the full terms and conditions that apply to your account and to your relationship with us.

[29] Navigate to:

[30] - [About Us](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#about)

[31] - [Understanding which Interactive Brokers Entity Serves your Account](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#understanding)

[32] - [Additional Account Features](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#accounts)

[33] - [Protecting Your Money and Assets](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#protect)

[34] - [Investing with IBKR](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#invest)

[35] - [The Fees You Will Pay](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#fees)

[36] - [Data Privacy and Confidentiality](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#privacy)

[37] - [How to Make a Complaint](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#complaints)

[38] - [Changing Your Mind / Cancellation Rights](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#cancel)

[39] - [Closing Your Account](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#close)

[40] - [Supporting Our Clients](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#support)

#### About Us

[41] Interactive Brokers (U.K.) Limited ("IBUK") is authorised and regulated by the Financial Conduct Authority ("FCA") to conduct investment business in the United Kingdom.

[42] We are part of the Interactive Brokers Group, a global network of brokers offering access to over 150 exchanges with advanced trading tools and low commissions.

[43] IBUK provides non-advised (execution-only) online brokerage services to its clients.

[44] For many services, we work with our US affiliate, Interactive Brokers LLC ("IBLLC").

[45] IBLLC is regulated in the United States by the Securities and Exchange Commission ("SEC") and the Commodity Futures Trading Commission ("CFTC").

#### Understanding which Interactive Brokers Entity Serves your Account

[46] When you open an account with IBUK, different parts of your service may be handled by IBUK or its US affiliate, IBLLC. Here is how it breaks down:

[47] Principal Trading Account This is your main brokerage account for most products, including stocks, bonds and mutual funds.

[48] |

[49] Who provides the service?

[50] - IBUK introduces you to services offered by IBLLC.

[51] - IBLLC is the carrying broker and provides the core brokerage services – trade execution and custody (holding your assets).

[52] How it works: You enter into a three-way agreement with IBUK and IBLLC. Your day-to-day trading activity flows through IBLLC.

[53] Read the [IBUK and IBLLC Client Agreement](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=6207)

[54] Covered Products Account This account can be used to trade certain over-the-counter products, such as contracts for difference (CFDs) and precious metals, or non-US index futures and options.

[55] |

[56] Who provides the service?

[57] - IBUK is the carrying broker.

[58] How it works: Your Covered Products account is linked to your principal trading account. It cannot be opened on its own. However, the agreement that applies to this account is between you and IBUK only (not IBLLC).

[59] Your Covered Products account and your principal trading account work together to help you maintain your positions. If there is not enough cash in either account, we can check for eligible collateral and may transfer funds or arrange margin loans on either of the two accounts to support your trading.

[60] Read the [Client Agreement for Products Carried IBUK](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=6066)

[61] Stocks and shares individual savings accounts (ISA) Tax free savings for individuals.

[62] ISA:

[63] - For UK tax residents aged 18+.

[64] - Invest up to £20,000 per tax year, tax-free

[65] [Learn more about ISAs](https://ibkrguides.com/kb/article-4182.htm)

[66] Junior ISA:

[67] - For UK children under 18.

[68] - Invest up to £9,000 per tax year, tax free.

[69] - A parent/guardian opens the account; anyone can contribute.

[70] [More about JISAs](https://ibkrguides.com/kb/article-4587.htm)

[71] |

[72] Who provides the service?

[73] - IBUK is the approved ISA manager and your carrying broker.

[74] - IBLLC is not involved with this account.

[75] How it works: You can open a Stocks and Shares Individual Savings Account ("ISA") or Junior ISA without a principal trading account. The legal agreement that applies to an ISA or Junior ISA is between you and IBUK only.

[76] Read the [IBUK General Terms of Business ](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=6600)

#### Additional Account Features

[77] Depending on your account type and subject to our eligibility criteria, certain additional account features may be available to you, including:

##### Margin-Enabled Account

[78] What is margin trading?

[79] When trading with us, “margin trading” means entering into transactions where:

[80] - you are using borrowed funds to purchase financial instruments ("margin loan"); or

[81] - the transaction involves leverage, either directly (e.g. CFDs, futures) or indirectly (e.g. options or leveraged ETFs).

[82] In both cases, leverage allows you to gain exposure to a position that is larger than amount of cash you are investing. Because this increases your risk, you will usually need to provide collateral (such as cash or other assets) to cover potential losses.

[83] If you open a margin account with us, the securities you buy are used as collateral. If the value of your securities (or futures contracts) falls, the value of your collateral falls too. To protect against losses, IB may take action, such as:

[84] - Selling some of your securities or other assets held in any of your IB accounts, or

[85] - Issuing a margin call (asking you to deposit more funds).

##### Important things to know about margin accounts with IB:

[86] - We usually do not issue margin calls. If your account falls below required margin levels, we are likely to act without waiting for you to add more funds.

[87] - We do not cover intraday margin shortfalls. If your margin levels fall during the trading day, we will not automatically top up your account.

[88] - We generally sell assets without prior notice. If your margin falls below requirements, we will usually liquidate positions in your account immediately — without notifying you first, and without giving you the chance to decide what gets sold, when, or in what order.

[89] You can learn more about the risks of using a margin-enabled account in our [Margin Trading Risk Disclosure](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=1005).

##### Connected Accounts - How Your IBUK carried and IBLLC carried accounts work together

[90] If you have a Covered Products account with IBUK as well as a principal trading account with IBLLC, they are designed to work together seamlessly.

[91] Not enough cash in your Covered Products account?

[92] If your Covered Products account does not have enough cash to open or maintain a position, we will check your principal trading account for eligible collateral.

[93] - If you hold assets in your principal trading account account that qualify as collateral, we may offer you a margin loan based on those assets.

[94] - If you do not have eligible collateral in your IBUK account, we will check your IBLLC account. Depending on what’s available there:

[95] - If you have excess cash in your IBLLC account: We may transfer that cash to your IBUK account to cover the shortfall.

[96] - If you don’t have enough cash, but you do have eligible assets: IBLLC may give you a margin loan using those assets as collateral (based on the agreement you have with IBLLC). The loaned cash will then be moved to your IBUK account.

[97] Note: Restrictions apply to CFDs trading, which means that you cannot use collateral from your IBLLC account to open or maintain positions in CFDs.

[98] Support goes both ways

[99] Your IBUK account can also be used to support your IBLLC account in the same way—by providing access to eligible assets or excess cash when needed.

##### Stock Yield Enhancement Programme

[100] The [Stock Yield Enhancement Program](https://www.interactivebrokers.co.uk/en/pricing/stock-yield-enhancement-program.php) ("SYEP") enables you to earn extra income on the fully-paid shares of stock held in your account by allowing IBLLC to borrow shares from you in exchange for collateral. IBLLC then lends the shares to traders who want to sell them short and are willing to pay interest to borrow them. Each day that your stock is on loan, you will be paid interest on the collateral (U.S Treasury or cash) value for the loan based on market rates.

[101] If you have a principal trading account with us, you may be able to enrol in the SYEP if you meet certain criteria. You can choose to enrol when opening an account with us or at a later stage.

[102] If you are eligible and decide to enrol, you will be required to review and accept the terms of two additional agreements with IBLLC:

[103] - [Master Securities Lending Agreement for Interactive Brokers LLC's Fully-Paid Lending Program](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4216)

[104] - [Securities Account Control Agreement](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4217)

#### Protecting Your Money and Assets

[105] Your money and assets with Interactive Brokers are protected differently depending on whether custody services on your IBUK account are provided by either IBUK or IBLLC.

[106] Your principal IBUK trading account is “carried” by IBLLC, which means that IBLLC provides you with custody services. When IBLLC provides custody services to you, your money and assets are protected in accordance with US law, under either the U.S. Securities Investor Protection Act or the CFTC customer funds segregation rules.

[107] If you either trade Covered Products and/or open an ISA/JISA with IBUK, it means that IBUK provides your custody services. When IBUK provides you with custody services, your money and assets are protected under the UK rules and your eligible assets will be protected under the UK Financial Services Compensation Scheme.

[108] Read our guide [How your assets are protected](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=3083) for a more detailed explanation of how your money and assets are protected in your different accounts.

#### Investing with IBKR

[109] When you open an account with IBUK, we tell you about some of the risks applicable to different types of financial instruments and to the services that we make available to you, as well as more general risks associated with the investment markets. In addition to general risk disclosure, we deliver specific risk disclosures that are relevant to certain products or services, which apply to your account, as appropriate.

[110] Account type | Risk Disclosure

[111] Principal trading account | [General Trading Risk Disclosure](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4785 )

[112] Covered products account | [General Risk Disclosures for Covered Products](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4787 )

[113] ISA / JISA | [General Terms of Business – Risk Disclosure](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4786)

[114] Our risk disclosures cannot cover every risk you should consider and other significant aspects of those instruments, services, or markets. You should ensure you are comfortable with the risks involved before using our services. You may wish to seek professional advice before investing.

#### The Fees You Will Pay

[115] Commissions, fees, and interest rates for direct clients are as specified on the IBUK website. You might also be required to pay commissions, fees and interests that are charged to you by third parties (for example by a broker that introduces you to us or a financial advisor for your IBUK account).

[116] For clients who use an intermediary, your intermediary may also retain some or all of the interest that would otherwise be payable to your account. You should check with your intermediary the level of fees applicable, and the rates of interest charged or paid.

[117] Our [Costs and Charges Guide](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4378) provides more information on the commissions, fees and interest that we may apply to your account.

#### Data Privacy and Confidentiality

[118] When you open an IBUK account or use our products, services, and/or applications, we will use your personal data to provide those services to you. We are committed to protecting the privacy and confidentiality of your personal data, and we have developed specific policies and practices as part of a global privacy program designed to protect the privacy and security of your personal data. For further details about how we process your personal data we refer you to our [Privacy Policy](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=2192) and [Cookie Policy](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=4399).

#### How to Make a Complaint

[119] Information about our complaints handling procedures is set out in the [IBUK Complaints Handling Policy and Procedures Summary](https://www.interactivebrokers.co.uk/en/accounts/legalDocuments/complaints.php). You have the right to request further information in relation to those procedures. If you would like to make a formal complaint, the best way to contact us is by submitting a WebTicket in the Message Center in Client Portal on the IBUK Website. Alternatively, you can send a letter to us at Complaints Handling, Interactive Brokers, 20 Fenchurch Street, London EC3M 3BY or email [ibukcomplaints@interactivebrokers.co.uk](mailto:ibukcomplaints@interactivebrokers.co.uk). You can also call IBUK Client Services using the telephone numbers provided on the IBUK website.

[120] You also may potentially be able to complain to the UK Financial Ombudsman Service. Details of who is an eligible complainant, and the procedures to make a complaint can be found on the [Financial Ombudsman Service website](https://www.financial-ombudsman.org.uk/).

#### Changing Your Mind / Cancellation Rights

[121] You have 14 days from the signing of your account application to change your mind. If you wish to cancel, you must inform us in writing using any of the methods listed in the agreement applicable to your account. There is no fee applicable to the exercise of your cancellation rights. However, you remain responsible for any transactions, shortfall or market movements that might have impacted your account before exercising cancellation rights. You are also responsible for paying any costs and charges related to any transaction or service we have provided. You can also close your account with us at any time (see below).

#### Closing Your Account

[122] Unless we have informed you of restrictions that prevent you from closing your account, you can end your relationship with us at any time by using the “Close Account” page in the Client Portal. You will need to close or transfer out all open positions and withdraw any remaining balance before your IBUK Account can be closed. More information about how you can close your account is available in our [Close Your Account](https://www.ibkrguides.com/clientportal/closingyouraccount.htm) guide. We will not charge you a fee for exercising your right to close your account(s) with us.

#### Supporting Our Clients

##### Consumer Duty

[123] The FCA Consumer Duty is a regulatory framework aimed at ensuring that financial firms prioritise the interests of their customers and provide them with fair treatment. It sets out a range of requirements and expectations for firms, including the obligation to consider the needs of vulnerable customers and provide appropriate support and assistance to deliver good outcomes.

[124] IBKR is committed to adhering to the FCA Consumer Duty and has developed policies and procedures to support vulnerable customers and, where possible, provide them with appropriate support and accommodation.

[125] You should refer to the [Frequently Asked Questions](https://www.interactivebrokers.co.uk/en/general/contact/ibot-container.php) webpage to learn more about the support available to our customers

##### Education

[126] IBKR Campus was created by Interactive Brokers to provide a wide variety of financial education offerings to our clients and the public. You can learn more about trading, financial markets and Interactive Brokers trading tools by visiting [IBKR Campus](https://www.interactivebrokers.eu/campus/).

##### Accessibility

[127] We are always trying to find ways to make our trading platforms and online services easier to use. Our accessibility options include, screen reader support, keyboard navigation and ARIA landmarks to help you navigate pages more easily. For more information refer to our [Accessibility Frequently Asked Questions](https://www.interactivebrokers.co.uk/lib/cstools/faq/#/content/642249940).

##### Protect Yourself Against Fraud and Scams

[128] Anyone can be the target of financial fraud and scams. Your best defence is to stay informed, alert and secure. Our [Warning on Frauds and Scams](https://www.interactivebrokers.co.uk/en/general/warnings-on-frauds-and-scams.php) webpage has more information on how you can protect yourself.

# Part 4. Account Guide | Interactive Brokers U.K. LimitedDifferent type of investments: stock tradingTrust AccountsFamilyISASIPPFamily OfficeSmall BusinessAdvisorMoney ManagerBroker & FCMPTGTitleCompliance OfficersAdministrators: section `uk-disclosure`

- URL: https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#uk-disclosure
- Text taken from: the element with id `uk-disclosure`
- Paragraphs 129–135

[129] The risk of loss in online trading of stocks, options, futures, currencies, foreign equities, and fixed income can be substantial. Options are not suitable for all investors. For more information, read the "[Characteristics and Risks of Standardized Options](https://www.theocc.com/about/publications/character-risks.jsp)".

[130] Your capital is at risk and your losses may exceed the value of your original investment.

[131] Interactive Brokers (U.K.) Limited is authorised and regulated by the [Financial Conduct Authority](https://www.fca.org.uk/). FCA Reference Number 208159.

[132] Cryptoassets are unregulated in the UK. Interactive Brokers (U.K) Limited ("IBUK") is registered with the Financial Conduct Authority as a cryptoassets firm under the Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017.

[133] Interactive Brokers LLC is regulated by the US SEC and CFTC and is a [member of the SIPC](https://www.interactivebrokers.co.uk/en/index.php?f=ibgStrength&p=acc) (www.sipc.org) compensation scheme; products are only covered by the UK FSCS in limited circumstances.

[134] Before trading, clients must read the relevant risk disclosure statements on our [IBUK Services Guide – Investing with IBKR](https://www.interactivebrokers.co.uk/en/accounts/forms-and-disclosures-services-guide.php#invest) page.

[135] For a list of IBG memberships worldwide, [see our exchange listings](https://www.interactivebrokers.co.uk/en/general/about/exchange_memberships.php).

# Part 5. Client Protection - Strength and Security | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/general/security-investor-protection.php
- Text taken from: the page's `main` element
- Paragraphs 136–155

## Client Protection - Strength and Security

(Image: https://www.interactivebrokers.co.uk/images/web/hero-ibstrength.jpg?v=668390771b9e421a75245d6cb7e112a9 (alternative text: Strength and Security))

[136] STRENGTH AND SECURITY

### Client Protection

### Client Protection at Interactive Brokers LLC versus Industry Standards

[137] Interactive Brokers LLC (IBKR) takes a proactive approach to client protection. IBKR determines the amount of cash and securities owed to clients daily and segregates funds for the exclusive benefit of clients, along with a large buffer. IBKR was the first broker-dealer approved by FINRA to calculate its client reserve obligation (under Rule 15c3-3) on a daily basis, while the industry standard is to perform this calculation on a weekly or monthly basis.

[138] IBKR's enhanced client protection reduces the risk of clients not receiving a full refund in the event of the firm’s liquidation. At nearly all other broker-dealers, the amount owed to clients is determined weekly or monthly. This poses a risk to clients' funds deposited in the interim, since those firms generally will only protect what was on deposit as of the last time a computation was performed. IBKR determines what is owed to clients and sets aside funds to cover our obligations every business day. In the highly unlikely event of our dissolution, trustees would more easily be able to determine what is owed to each client. At other broker-dealers, trustees would have to re-create the past week of activity which, as evidenced by the Lehman bankruptcy, would substantially delay the remittance of assets.

[139] IBKR applies real-time risk margin requirements to client accounts, whereas most the rest of the industry applies end-of-day risk margin. If a client is deemed to have insufficient assets to cover the risk of their open positions, IBKR typically will perform real-time liquidations of their positions to return the account to margin compliance. Other broker-dealers often permit clients to carry this risk over multiple days.

[140] IBKR's real-time risk margin requirement and protective liquidations greatly minimize our clients’ exposure to losses attributable to other clients’ trading, and the risk that client losses pose to IBKR. The practice of other broker-dealers to calculate risk of the end of the day increases the likelihood that volatile market conditions could expose their clients to risk compared to IBKR clients in similar market conditions. Firms that do not impose real-time liquidations, and allow clients to promise to bring in funds at a future date to cover the risk, expose clients to the credit risk of other clients.

[141] Another major benefit of doing business with IBKR is that it does not carry any proprietary inventory. IBKR solely acts as a facilitator for client trading and does not make any directional bets. Two of the most significant broker-dealer bankruptcies of the past decade (Lehman Brothers and MF Global) were caused by the risk generated from proprietary holdings.

[142] Since IBKR does not make proprietary bets, the risk of IBKR going bankrupt and client funds being tied up in a liquidation is significantly less than other broker-dealers that which take proprietary positions. Additionally, IBKR’s clients do not have to worry about their broker making proprietary bets against them.

[143] All broker-dealers are permitted to loan client securities (called "rehypothecation") if a client borrows on margin. When IBKR engages in rehypothecation of client securities, it sets aside 103% of the market value of client securities rehypothecated, on daily basis. Most other broker dealers set aside this money only once a week.

[144] By setting aside client funds daily, IBKR ensures that there is segregated cash in excess of the market value of securities rehypothecated to make clients whole. For other broker-dealers that only perform this calculation weekly, client funds and assets are subjected to an increased risk that the firm has not protected its clients for the intraweek use of client assets, which could result in losses to clients.

[145] Similarly, unlike other broker-dealers, IBKR segregates cash daily to cover securities owed to clients that temporarily are not in a good control location 1. This is a common occurrence in the industry, known as a "segregation deficit". Other broker-dealers may allow these deficits to persist for several days before taking required action.

[146] IBKR reduces clients’ risk by ensuring that the market value of all securities not designated in a good control location are properly segregated in cash on a daily basis. This allows IBKR clients to retain a high level of confidence that it will properly segregate all of their assets. Many other broker dealers will carry the deficit for several days without taking any additional steps to protect clients.

[147] Finally, IBKR is not affiliated with a bank, which is unlike most comparably capitalized broker-dealers. Not being affiliated with a bank provides IBKR , with a more stable platform for our clients should a marketwide crisis arise.

[148] Broker-dealers affiliated with banks are subject to further supervision by banking regulators, which results in additional uncertainty as to who has rights to the assets in the event of a bankruptcy. Since IBKR is not a bank, we believe clients' assets would be returned in a more timely fashion than for bank- owned broker-dealers. Moreover, in a financial crises scenario, IBKR’s financial resources would be dedicated solely to ensuring the continued smooth operations of the broker-dealer. Bank-affiliated broker-dealers, on the other hand, are capitalized by their bank affiliate, and are generally set-up as a subsidiary of a bank holding company affiliate. Unlike IBKR these bank-affiliated broker-dealers are not independent, self-capitalized entities adding a layer of additional risk for their clients. In a financial crisis those broker-dealers are competing with their banking affiliates for capital and liquidity. This could result in the capital being pulled out of the broker-dealer and funds being deployed at the affiliated banking entity to the detriment of brokerage clients.

[149] Indeed, during the height of the financial crisis, while clients were removing funds and equity from these bank- affiliated broker-dealers, those clients were depositing their assets with IBKR as a safe haven. As a result of IBKR's strong financial position, client equity and client cash increased by 77% and 65% respectively from November 2008-November 2009.

### Account Protection

[150] Interactive Brokers (U.K.) Ltd. ("IBUK") custodies certain of your securities positions and cash with its US affiliate, Interactive Brokers LLC ("IBLLC"), which is licensed by the US Securities & Exchange Commission and a member of the US Securities Investor Protection Corporation ("SIPC"). To the extent that your securities and cash are custodied at IBLLC, they are protected by SIPC for a maximum coverage of $500,000 (with a cash sublimit of $250,000) and under Interactive Brokers LLC's excess SIPC policy with certain underwriters at Lloyd's of London for up to an additional $30 million (with a cash sublimit of $900,000) subject to an aggregate limit of $150 million. Futures and options on futures are not covered. This coverage provides protection against failure of a broker-dealer, not against loss of market value of securities.

### Interactive Brokers Business Continuity Plan

[151] In accordance with applicable regulations, Interactive Brokers ("IBKR") has developed a Business Continuity Plan ("BCP") to assist the firm in promptly addressing and responding to the possibility of a future Significant Business Disruption ("SBD"). This plan is designed to mitigate or eliminate the impacts of SBDs of varying scope.

[152] IBKR's BCP was developed using a risk-based approach to identify critical systems and functions and determine the means by which clients will be provided prompt access to their funds and accounts in the event of an SBD. Additionally, the plan describes resiliency and redundancy controls implemented within the systems infrastructure to minimize the potential adverse effects of a disruption.

[153] IBKR's BCP is designed to restore client access to the systems which service funds and positions within 24 hours of a disruption, although recovery time can vary depending on the nature of the disruption, the specific services that have been disrupted or factors outside of IBKR's control.

[154] To review key elements of IBKR’s BCP, please read our [BCP Disclosure](https://www.interactivebrokers.co.uk/Universal/servlet/Registration_v2.formSampleView?formdb=3070).

###### Disclosure

[155] - Good Control Location - A depository/custodian that has been approved by the Securities and Exchange Commission (SEC) to hold client assets.

# Part 6. Financial Strength - Strength and Security | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/general/financial-strength.php
- Text taken from: the page's `main` element
- Paragraphs 156–176

## Financial Strength - Strength and Security

(Image: https://www.interactivebrokers.co.uk/images/web/hero-ibstrength.jpg?v=668390771b9e421a75245d6cb7e112a9 (alternative text: Strength and Security))

[156] STRENGTH AND SECURITY

### Financial Strength

(Image: https://www.interactivebrokers.co.uk/images/2015/strength_security_001.png (alternative text: Strength and Security))

### Financial Strength

[157] When placing your money with a broker, you need to make sure your broker is secure and can endure through good and bad times. The [financial statements](https://www.interactivebrokers.co.uk/en/general/about/financials.php) of Interactive Brokers LLC are available on our website for your review.

[158] Note that Interactive Brokers LLC and its affiliates are owned by Interactive Brokers Group (IBG LLC).

[159] In a recent interview, Thomas Peterffy, Founder and Chairman of the Board of Directors, shared his views on the current state of financial markets, including rising interest rates and their impact on Interactive Brokers. He also discussed IBKR's interest rates on instantly available cash balances and how clients are positioned to navigate the current environment.

[160] [

(Image: https://www.interactivebrokers.co.uk/images/web/cnbc-video-icon.jpg (alternative text: CNBC Thomas Peterffy video interview icon))

[161] March 13, 2023 | 8:08 PM EDT

[162] CNBC interview with Thomas Peterffy

[163] [Watch Video](https://www.cnbc.com/video/2023/03/13/interactive-brokers-has-100-billion-in-cash-says-chairman-thomas-peterffy.html)

### Important Strength and Security Facts about Interactive Brokers Group1

[164] - IBKR IS NOT A BANK, and as a regulated securities broker dealer, we cannot carry securities classified as HTM (Held To Maturity), which are not required to be marked to market on a bank's books. We also cannot make unsecured, long-term loans.

[165] - The only kind of loans we can make are margin loans fully secured by marketable securities.

[166] - Our real-time margining system marks all client positions to market continuously. All orders are credit vetted before being executed and positions in accounts with inadequate margin deposits are liquidated automatically.

[167] - ALL of our positions are marked to market daily and the resulting payables/receivables are reconciled to outside sources automatically.

[168] - IBKR invests cash in very short-term investments maturing within a few months. We hold no material positions in over-the-counter securities or derivatives. We hold no CDOs, MBS or CDS.

[169] - On a consolidated basis, IBG LLC has $23.3 billion in equity capital, over $14.6 billion in excess of regulatory requirements.

[170] - IBG LLC's owners are our public company, Interactive Brokers Group, Inc. (26.6%) and the firm's employees and their affiliates (73.4%). Unlike at most other firms, where management owns a relatively small share, we participate substantially in the downside just as much as in the upside. Because of this vested interest, we run our business conservatively.

[171] - IBG LLC reported $4.8 billion of pretax income for 2025.

[172] - IBG LLC has no long-term debt.

[173] - Interactive Brokers LLC is rated "A- Outlook Stable" by Standard & Poor's. [S&P Rating Report](https://www.interactivebrokers.co.uk/en/general/about/ratingSandP.php).

[174] - Interactive Brokers LLC's financial statements, which reflect the mark to market profit/loss on all securities positions, are submitted monthly to its regulators in its FOCUS report. [View latest report.](https://www.interactivebrokers.co.uk/en/general/about/focusFilings.php)

[175] - IBKR is a member of the S&P 500 stock index.

###### Disclosure

[176] - Information as of the end of Q3 2026. "Interactive Brokers Group" and "IBKR" include the Group's operating subsidiaries.

# Part 7. Account Guide | Interactive Brokers U.K. LimitedDifferent type of investments: stock tradingTrust AccountsFamilyISASIPPFamily OfficeSmall BusinessAdvisorMoney ManagerBroker & FCMPTGTitleCompliance OfficersAdministrators

- URL: https://www.interactivebrokers.co.uk/en/accounts/account-guide.php
- Text taken from: the page's `main` element
- Paragraphs 177–275

## Account Guide

(Image: https://www.interactivebrokers.co.uk/images/web/hero-account-config.jpg?v=e7d9ab81524b9f17d4da57b17443c2b5 (alternative text: Configuring Your Account))

[177] CONFIGURING YOUR ACCOUNT

### Guide to Choosing the Right Account

[178] Clients worldwide trade stocks, options, futures, currencies, bonds, funds and more on 175 global markets from a single unified platform .

[179] Use the information in the following tables to learn more about our available account types and features.

#### Additional Resources:

[180] [How to Open an Account, Deposit, and Withdraw Funds](https://ibkrcampus.eu/trading-lessons/open-an-account-deposit-and-withdraw/)

[181] [Benefits of an IBKR Trading Account](https://www.interactivebrokers.co.uk/en/whyib/overview.php)

[182] [Available Platforms for an IBKR Trading Account](https://www.interactivebrokers.co.uk/en/trading/trading-platforms.php)

[183] [ Individual and Joint Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-account-structures-individuals) [ Trust Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-trust-accounts) [ Family Account ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-famliy-advisor-accounts) [ Stocks and Shares Individual Savings Account (ISA) ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-isa-accounts) [ Self-Invested Personal Pension (SIPP) Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-sipp-accounts) [ Family Office Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-family-office-accounts) [ Small Business Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-small-business-accounts) [ Advisor Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-advisor-accounts) [ Money Manager Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-money-manager-accounts) [ Broker & FCM Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-broker-accounts) [ Proprietary Trading Group Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-ptg-accounts) [ Hedge & Mutual Fund Accounts ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-hedge-fund-accounts) [ Compliance Officers ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-compliance-officers) [ Administrators ](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php#t-administrators)

##### Individual and Joint Accounts

[184] Individuals | Joint

[185] Client Description | A single account holder. | Two account holders. Can be one of these types: Tenants with Rights of Survivorship, Tenancy in Common, Community Property, or Tenancy by the Entirety.

[186] Account Description | Assets held in a single account owned by a single account holder. | Assets held in a single account owned by two account holders.

[187] Trading Access & Account Management | Account holder has access to all functions. Can add additional users with a Power of Attorney. | Both account holders have access to all functions. Can add additional users with a Power of Attorney.

[188] Margin | Cash, Reg T and Portfolio Margin are available. | Same as Individuals.

[189] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/individual.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/individual.php)

##### Trust Accounts

[190] Client Description | A legally established entity in which assets are held by one party for the benefit of another party.

[191] Account Description | A single account controlled by a Trustee with Settlors and Grantors.

[192] Trading Access & Account Management | One or more trustees have access to all functions.

[193] Margin | Same as Individuals.

[194] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/trust.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/trust.php)

##### Family Account

[195] Client Description | An advisor who is exempt from registration and has 15 or fewer clients.

[196] Account Description | A master account linked to individual client accounts. The master account is used for fee collection and trade allocations. The advisor can open a single client account for his or her own trading.

[197] Client Markups | % of equity, flat fee, % of P&L, fee per trade, and manual billing. Note that client markups differ for advisors under IB UK jurisdiction.

[198] Trading Access & Account Management | The advisor has access to trading and most Account Management functions. Clients do not have access to trading but have access to all Account Management functions.

[199] Margin | Cash, Reg T and Portfolio Margin are available. Each client account is individually margined.

[200] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/family-account.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/family-account.php)

##### Stocks and Shares Individual Savings Account (ISA)

[201] Client Description | UK residents (for tax purposes) age 18 or older.

[202] Account Description | ISAs offer a tax-efficient opportunity to save up to £20,000 in each tax year (April 6 to April 5). By HMRC rules (subject to change), income earned is tax-free, as are any gains when you sell your investments.

[203] Client Markups | There is no minimum deposit needed to open an ISA account although you must fund your account in GBP, as mandated by HMRC ISA rules, and there is a £3 monthly minimum charge.

[204] Trading Access & Account Management | Our commissions are just £3/€3 per trade for UK and most European stocks, while US stocks start from just USD 0.005 per share. Trade through our simple to use smartphone App, available on iPhone and Android.

[205] Margin | Not available.

[206] [Open an Account](https://www.interactivebrokers.co.uk/en/trading/isa-accounts.php#open-acct) [More info](https://www.interactivebrokers.co.uk/en/trading/isa-accounts.php)

##### Self-Invested Personal Pension (SIPP) Accounts

[207] Client Description | UK residents between the ages of 18 and 75.

[208] Account Description | Interactive Brokers (UK) Limited does not accept SIPP’s outright, rather it does accept a SIPP Administrator of a SIPP to open a master account. We only accept UK registered companies with the Financial Conduct Authority which are authorised SIPP Administrators that are in good standing and adhere to our terms and conditions. Afterwards, a SIPP Administrator's clients can open sub accounts and trade their SIPP through Interactive Brokers (UK) Limited.

[209] Client Markups | Initial deposit USD 5,000 + USD 10 minimum brokerage fee per month + IB brokerage fees (applicable) + Market data fees (if applicable) and other costs may apply.

[210] Trading Access & Account Management | SIPP sub-accounts are cash accounts that can trade stocks, bonds, equity options, futures, futures options, single stock futures (SSFs), ETFs, currencies and warrants.

[211] Margin | Not available.

[212] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/individuals/sippAccount.php#open-acct) [More info](https://www.interactivebrokers.co.uk/en/accounts/individuals/sippAccount.php)

##### Family Office Accounts

[213] Client Description | An individual who is a Family Office Manager.

[214] Account Description | Master account linked to multiple client accounts.

[215] Client Markups | % of equity, flat fee, % of P&L, fee per trade, and manual billing.

[216] Trading Access & Account Management | Family Office Manager can access some or all accounts or functions. Client users can trade and directly fund and view statements.

[217] Margin | Cash, Reg T and Portfolio Margin are available. Each client account is individually margined.

[218] Pre-Trade Allocations | Family Office Manager can pre-trade allocate account %, % of equity, or % of positions.

[219] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/family-office.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/family-office.php)

##### Small Business Accounts

[220] Client Description | A small business corporation, partnership, limited liability company or unincorporated legal structure.

[221] Account Description | A single account which holds assets owned by the entity account holder.

[222] Trading Access & Account Management | Users can be configured to have some or all trading and Account Management functions.

[223] Margin | Cash, Reg T and Portfolio Margin are available.

[224] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/small-business.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/small-business.php)

##### Advisor Accounts

[225] Client Description | An Individual or Organization Registered Advisor that manages both client administration (Wealth Management) and the client's money (Money Management).

[226] Account Description | A master account linked to individual or organization client accounts.The master account is used for fee collection and trade allocations. The advisor can open a single account for his or her own trading. The account can be white branded with the advisor's corporate identity.

[227] Client Markups | % of equity, flat fee, % of P&L, fee per trade, and manual billing.

[228] Trading Access & Account Management | The advisor has access to trading and most Account Management functions. Organization Advisors can have multiple users, each with access to different functions and jurisdiction over different client accounts. By default, client do not have access to trading, but client trading can be enabled. Clients have access to all Account Management functions.

[229] Margin | Cash, Reg T and Portfolio Margin are available. Each client account is individually margined.

[230] Pre-Trade Allocations | Advisor(s) can pre-trade allocate cleared trades by account %, % of equity, or % of positions.

[231] Multiple Tiers | Advisors have the ability to add an Advisor account with clients, a Multiple Hedge Fund account with fund or SMA accounts, or a Separate Trading Limit account (STL) under the master account.

[232] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/advisor.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/advisor.php)

##### Money Manager Accounts

[233] Client Description | An Individual or Organization Registered Advisor that is hired on behalf of another advisor (Wealth Manager) to manage some or all of their client's money.

[234] Account Description | A new separate client account is opened for any client for whom a Money Manager manages money. Money Managers can manage money across multiple advisors (Wealth Managers) and their clients.

[235] Client Markups | % of equity, flat fee, % of P&L, fee per trade, and manual billing, set by the advisor (Wealth Manager).

[236] Trading Access & Account Management | The Money Manager has access to trading only. Assets are moved to the Money Manager client account by the Advisor (Wealth Manager). Organization Money Managers can have multiple trading users, each with jurisdiction over different client accounts.

[237] Margin | The Money Manager client account inherits the margin type from the client's Wealth Manager client account. The Wealth Manager and Money Manager client accounts are margined separately.

[238] Pre-Trade Allocations | Same as Advisors

[239] Multiple Tiers | Not available.

[240] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/money-manager.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/money-manager.php)

##### Broker & FCM Accounts

[241] Fully Disclosed

[242] Client Description | A Registered Broker or FCM that provides marketing and advice to clients. We provide all other functions, including client registration, trade execution/clearing and reporting.

[243] Account Description | A master account linked to an individual or organization client accounts. The master account is used for fee collection. The broker can open a single proprietary trading account. The account can be white branded with the broker's corporate identity.

[244] Client Markups | Fee per trade.

[245] Trading Access & Account Management | The broker has access most Account Management functions. Brokers can have multiple users, each with access to different functions and jurisdiction over different client accounts. Clients have access to all trading and Account Management functions.

[246] Margin | Cash, Reg T and Portfolio Margin are available. Each client account is individually margined.

[247] Pre-Trade Allocations | Not Available.

[248] Multiple Tiers | Brokers have the ability to add an Advisor account with clients, a Multiple Hedge Fund account with fund or SMA accounts, or a Separate Trading Limit account (STL) under the master account.

[249] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/broker.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/broker.php)

##### Proprietary Trading Group Accounts

[250] Organization | Separate Trading Limit

[251] Client Description | A corporation, partnership, limited liability company or unincorporated legal structure. | Same as Organization.

[252] Account Description | Single account which holds assets owned by the entity account holder. | Multiple, linked accounts all in the name of a single entity. Assets in all accounts are owned by the entity account holder. Each account has its own trading limits and can have its own trading strategy.

[253] Trading Access & Account Management | One or more users. Users can be configures to have some or all trading and Account Management functions. | Master user(s) are designated and can be configured to have some or all trading and Account Management functions. Sub account users only access to their single account functions.

[254] Margin | Cash, Reg T and Portfolio Margin are available. | Cash, Reg T and Portfolio Margin are available. At trade initiation, each sub account is margined separately. For maintenance and liquidation purposes, all accounts are consolidated.

[255] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/proprietary-trading-group.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/proprietary-trading-group.php)

##### Hedge & Mutual Fund Accounts

[256] Single | Multiple | Allocation (Give-Up)

[257] Client Description | A single fund managed by an investment manager. | Multiple funds managed by an investment manager. | Multiple co-mingled funds managed by an investment manager. Investment manager maintains individual fund activity function separately or gives up to a third-party prime broker.

[258] Account Description | A single account with one or more users. Configuring authorized trader sub accounts adds the ability to maintain multiple sub accounts for different strategies. | A master fund admin account linked to multiple individual fund accounts. The master account is used for trade allocations. Individual client accounts can also be opened under the master account. | A single allocation account for trade executions that allows for end of day give-up of trades to accounts at third-party prime brokers.

[259] Client Markups | Soft Dollars for five different commission tiers available. | Same as Single Fund. | Same as Single Fund.

[260] Trading Access & Account Management | Users can be configured to have some or all trading and Account Management functions. | Master fund admin users have access to some or all funds or functions. Each fund can have its own set of users with access to some or all Account Management Functions. | Fund investment manager(s) has access to some or all functions.

[261] Margin | Cash, Reg T and Portfolio Margin are available. | Cash, Reg T and Portfolio Margin are available. Each fund account is individually margined. | Cash, Reg T and Portfolio Margin are available. All fund trades are consolidated and margined together.

[262] Pre-Trade Allocations | Not Available. | Master fund admin users can pre-trade allocate by account %, % of equity, or % of positions. | Not Available.

[263] Multiple Tiers | Not Available | Investment manager has the ability to add an Advisor account with clients, a Multiple Hedge Fund account with fund or SMA accounts, or a Separate Trading Limit account (STL) under the master account. | Same as Fully Disclosed Broker.

[264] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/hedge-fund.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/hedge-fund.php)

##### Compliance Officers

[265] EmployeeTrack

[266] Client Description | Any organization that needs to monitor all or some of their employees' trading activity.

[267] Account Description | A single account linked to multiple individual and joint employee accounts for the purpose of monitoring their trading activity.

[268] Trading Access & Account Management | Trading is completely controlled by the broker employee with Compliance access to trade activity.

[269] Margin | Not applicable.

[270] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/compliance-officer.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/compliance-officer.php)

##### Administrators

[271] Client Description | Any organization that provides third-party administrative services to other institution accounts. The services offered by such an organization might include auditing, accounting and legal counsel.

[272] Account Description | A single account linked to multiple Advisor, Single or Multiple Hedge Fund, and Proprietary Trading Group accounts for the purpose of providing reporting and other administrative functions to one or more client, fund or sub accounts.

[273] Trading Access & Account Management | An Administrator cannot trade and has no access to IB trading platforms. An Administrator logs into Account Management once to perform reporting functions for the multiple client, fund and sub accounts to which he or she is assigned.

[274] Margin | Not Applicable.

[275] [Open an Account](https://www.interactivebrokers.co.uk/en/accounts/administrator.php#open-acct) [More Info](https://www.interactivebrokers.co.uk/en/accounts/administrator.php)

# Part 8. Traders and Investors | Interactive Brokers U.K. LimitedProfessional PricingGlobal MarketsTrading TechnologyA Broker You Can TrustInvestors MarketplaceAccount StructureOpen Account

- URL: https://www.interactivebrokers.co.uk/en/accounts/individual.php
- Text taken from: the page's `main` element
- Paragraphs 276–395

## Traders and Investors

(Image: https://www.interactivebrokers.co.uk/images/web/hero-microsite-individual-account.jpg?v=d8dfc51ff582515ca55a56160699da4d (alternative text: IBKR is the Professional's Gateway to the World's Markets))

### IBKR is the Professional's Gateway to the World's Markets

[276] [ Professional Pricing](https://www.interactivebrokers.co.uk/en/accounts/individual.php#lower-cost-inst) [ Global Markets](https://www.interactivebrokers.co.uk/en/accounts/individual.php#global-access) [ Innovative Technology](https://www.interactivebrokers.co.uk/en/accounts/individual.php#trading-tech-img) [ Strength & Stability](https://www.interactivebrokers.co.uk/en/accounts/individual.php#broker-security) [ Investors' Marketplace](https://www.interactivebrokers.co.uk/en/accounts/individual.php#investors-marketplace-sec) [ Account Structure](https://www.interactivebrokers.co.uk/en/accounts/individual.php#org-chart) [ Open Account](https://www.interactivebrokers.co.uk/en/accounts/individual.php#open-acct)

### The IBKR Advantage

[277] - The lowest margin rates, with rates as low as USD 4.38%.1

[278] - Earn interest of up to 3.38% on instantly available USD cash balances.2

[279] - Our Stock Yield Enhancement Program lets you earn extra income on the fully-paid shares of stock held in your account.

[280] - Invest in stocks, options, futures, currencies, bonds, funds and more across 175 markets in 40 countries from a single unified platform.

[281] - Fractional shares let you divide investments among more stocks to achieve a more diversified portfolio.

[282] - Powerful trading technology and advanced trading tools help you create and execute your trading strategies with ease from virtually any desktop or mobile device.

[283] 1. For more information, [see our disclaimers](https://www.interactivebrokers.co.uk/en/general/disclaimers.php).

[284] 2. Restrictions apply. For additional information, [see our interest rates](https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php). Credit interest rate as of November 13, 2026.

### Professional Pricing - Maximize Your Returns

[285] IBKR offers low trading fees1 and with IBKR’s Universal Account, clients can trade stocks, options, futures, currencies, bonds, and funds around the world from a single screen.** If an exchange provides a rebate, we pass some or all of the savings directly back to you.3

[286] [Learn About Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-home.php)

[287] The lowest margin rates, with rates as low as USD 4.38%.2

[288] [Compare Margin Rates](https://www.interactivebrokers.co.uk/en/trading/margin-rates.php)

[289] Earn interest rates of up to USD 3.38% on instantly available cash.3

[290] [Compare Interest Rates](https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php)

[291] Earn extra income on your lendable shares.

[292] [ See Stock Yield Enhancement ](https://www.interactivebrokers.co.uk/en/pricing/stock-yield-enhancement-program.php)

[293] ** Regulations require securities and commodities activities to be conducted in separate accounts. Universal Account refers to the consolidation of these accounts for display purposes only, enabling clients the ability to use a single platform to conduct trading activity and view consolidated activity and position information for all products and services offered.

[294] - Low trading fees according to BrokerChooser Online Broker Survey 2026: [Read the full article](https://brokerchooser.com/broker-reviews/interactive-brokers-review) Online Broker Reviews, December 2025. "Interactive Brokers has low trading fees and one of the best margin rates in the industry. IB currently pays interest (up to 3.38% for USD) on cash balances if you have a $100k account (net asset value)."

[295] - Subject to any applicable legal or regulatory requirements.

[296] - According to StockBrokers.com Interactive Brokers Review: [Read the full article](https://www.stockbrokers.com/review/interactivebrokers) Online Broker Reviews, January 28, 2026. "The industry’s cost leader: Interactive Brokers continues to set the benchmark for cost efficiency, offering margin rates and high yields on idle cash that consistently outperform the competition." View our [margin rates](https://www.interactivebrokers.co.uk/en/whyib/low_cost.php) for more information.

[297] - Restrictions apply. See additional information on [interest rates](https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php). Credit interest rate as of November 13, 2026.

### Discover a World of Opportunities

[298] With IBKR’s Universal Account, clients can trade stocks, options, futures, currencies, bonds, and funds around the world from a single screen.** Fund your account in multiple currencies and trade assets denominated in multiple currencies. Access market data 24 hours a day and six days a week.

### 175

[299] Markets

### 40

[300] Countries

### 29

[301] Currencies*

[302] [Global Markets](https://www.interactivebrokers.co.uk/en/whyib/global_access.php)

[303] Available currencies vary by Interactive Brokers affiliate.

[304] Graphic is for illustrative purposes only and should not be relied upon for investment decisions.

(Image: https://www.interactivebrokers.co.uk/images/web/map-solo-2245664933.png (alternative text: Map Locations))

[305] Local Time: Open Closed

[306] mssage123

[307] ** Regulations require securities and commodities activities to be conducted in separate accounts. Universal Account refers to the consolidation of these accounts for display purposes only, enabling clients the ability to use a single platform to conduct trading activity and view consolidated activity and position information for all products and services offered.

### Explore our Global Offering

#### [IBKR GlobalAnalyst](https://www.interactivebrokers.co.uk/en/trading/globalanalyst.php)

[308] IBKR GlobalAnalyst is designed for investors who are interested in international portfolio diversification. It helps you find new opportunities to diversify your portfolio and discover undervalued companies that may have greater growth potential.

#### [Bond Marketplace](https://www.interactivebrokers.co.uk/en/trading/products-bonds.php)

[309] IBKR has no mark-ups or built-in spreads and offers low and fully transparent commissions on bonds. Access a vast universe of more than 1 million bonds and trade US Treasuries around the clock five days per week.

#### [Mutual Fund Marketplace](https://www.interactivebrokers.co.uk/en/trading/products-mutual-funds.php)

[310] The Mutual Fund Marketplace offers an extensive availability of mutual funds from around the world. Use our Mutual Fund Search Tool to search funds from more than 500 fund families and filter funds by country, fund family, transaction fee or fund type.

#### [Short Securities Availability](https://www.interactivebrokers.co.uk/en/trading/short-securities-availability.php)

[311] The Shortable Instruments (SLB) Search tool is a fully electronic, self-service utility that lets clients search for availability of shortable securities. Shortable availability and borrow fees are broadcast in real-time on Trader Workstation (TWS), IBKR Desktop, the Client Portal, FTP files and API data feeds.

#### [24/5 Trading](https://www.interactivebrokers.co.uk/en/trading/etf-overnight-trading.php)

[312] Trade select US stocks and ETFs around the clock, five days per week. Access US stocks and ETFs when market-moving news happens and trade during Asian market hours or whenever it is convenient for you.1

[313] 1. Any discussion or mention of an ETF is not to be construed as a recommendation, promotion or solicitation. All investors should review and consider associated investment risks, charges and expenses of the investment company or fund prior to investing. Before acting on this material, you should consider whether it is suitable for your particular circumstances and, as necessary, seek professional advice.

### Technology to Help Individual Investors and Traders Succeed

#### [Trading Platforms](https://www.interactivebrokers.co.uk/en/trading/trading-platforms.php)

[314] Powerful enough for the professional trader but designed for everyone. Available on desktop, mobile and web.

#### [Comprehensive Reporting](https://www.portfolioanalyst.com/en/pa/home.php#analytics-and-reporting)

[315] Real-time trade confirmations, margin details, transaction cost analysis, sophisticated portfolio analysis and more.

#### [Order Types and Algos](https://www.interactivebrokers.co.uk/en/trading/ordertypes.php)

[316] 100+ order types – from limit orders to complex algorithmic trading – help you execute any trading strategy.

#### [Fractional Trading](https://www.interactivebrokers.co.uk/en/trading/fractional-trading.php)

[317] Buy or sell any eligible US or European stocks/ETFs using fractional shares, which are stock units that amount to less than one full share, or by placing an order for a specific dollar amount rather than quantity of shares.

#### [Free Trading Tools](https://www.interactivebrokers.co.uk/en/trading/features-in-focus.php)

[318] Spot market opportunities, analyze results, manage your account and make better decisions with our free trading tools.

#### [Free Account Tools](https://www.interactivebrokers.co.uk/en/trading/account-highlights.php)

[319] Manage taxes and corporate actions, learn about T+1 settlement and trade allocations, and read about additional tools and services available to clients.

#### [API Solutions](https://www.interactivebrokers.co.uk/en/trading/ib-api.php)

[320] Our proprietary API and FIX CTCI solutions let institutions create their own automated, rules-based trading system that takes advantage of our high-speed order routing and broad market depth.

#### [AI News Summaries](https://www.interactivebrokers.co.uk/en/trading/news-summaries.php)

[321] AI News Summaries uses generative AI to quickly summarize the key points of news published by select providers, saving you time and allowing you to react more quickly to changing market conditions.

### Create and Manage Your Complete Portfolio

#### [Mutual Fund/ETF Replicator](https://www.interactivebrokers.co.uk/en/trading/mutual-fund-etf-replicator.php)

[322] Identify and invest in lower cost ETFs with similar strategies to higher-fee mutual funds.

#### [Environmental, Social and Governance (ESG)](https://www.interactivebrokers.co.uk/en/trading/esg-enviro-social-gov.php)

[323] ESG scores from Refinitiv give you and your clients a new set of tools for making investment decisions based on more than just financial factors.

#### [PortfolioAnalyst](https://www.portfolioanalyst.com/en/pa/home.php)

[324] Link your investment, banking, checking, savings, annuity, incentive plan and credit card accounts into a complete portfolio view, to calculate returns, understand risks, measure performance, track spending and plan for retirement.

#### [Impact Dashboard](https://www.interactivebrokers.co.uk/en/trading/impact-dashboard.php)

[325] Use the Impact Dashboard to identify and invest in companies that share the values held by your clients.

### A Broker You Can Trust

[326] When placing your money with a broker, you need to make sure your broker is secure and can endure through good and bad times in the broader financial markets. Our strong capital position, conservative balance sheet and automated risk controls are designed to protect IBKR from major market events that can threaten the stability of financial institutions.

[327] Member of the

[328] S&P 500

[329] Nasdaq Listed: IBKR

[330] $23.3B

[331] Equity Capital*

[332] 73.4%

[333] Privately Held*

[334] $14.6B

[335] Excess Regulatory Capital*

[336] 5.58M

[337] Client Accounts*

[338] 4.27M

[339] Daily Avg Revenue Trades*

[340] [IBKR Protection](https://www.interactivebrokers.co.uk/en/general/financial-strength.php)

(Image: https://www.interactivebrokers.co.uk/images/web/home-security.jpg?v=16bc5109771a1fe5f202675551139124 (alternative text: Secure metal vault door))

[341] For additional information and the latest quarterly metrics for Interactive Brokers Group and its affiliates, visit [Quarterly Earnings on Investor Relations](https://investors.interactivebrokers.com/en/general/about/quarterly-earnings.php). The number of client accounts displayed includes all account types across all IBG affiliates.

### Investors' Marketplace

[342] 600+

[343] investment services

[344] 320+

[345] research services

[346] 450+

[347] technology services

[348] 200+

[349] administrative services

[350] 40+

[351] business dev services

[352] The Investors' Marketplace lets individual traders and investors, institutions and third-party service providers meet and do business together.

[353] Search for and do business with multiple advisors, brokers, and wealth managers. Access dozens of advisor portfolios, including Smart Beta portfolios, offered by Interactive Advisors. Accredited investors and qualified purchasers can search for, research and invest with hedge funds.

[354] - Advertise your services at no cost and reach individual and institutional users worldwide.

[355] - Locate third-party vendors offering API and FIX CTCI solutions.

[356] - Find third-party, institutional-caliber research providers and access research directly through Trader Workstation (TWS).

[357] [Find Services](https://ndcdyn.interactivebrokers.com/aces/Marketplace/InvestorsMarketplace)

### Award Winning Platform & Services

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/2026/awards-2026-stockbrokers-professionaltrading.svg (alternative text: StockBrokers.com 2026 rated #1 for Professional Trading))

[358] #1 Professional Trading #1 International Trading

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/INV_broker-advanced_vt-green.svg (alternative text: Nerdwallet Award))

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/INV_broker-advanced_vt-white.svg (alternative text: Nerdwallet Award))

[359] Best Online Broker, for Advanced Traders

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/best-online-broker-2026-badges-d.png (alternative text: BrokerChooser 2026 Award - Best Online Broker))

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/best-online-broker-2026-badges.png (alternative text: BrokerChooser 2026 Award - Best Online Broker))

[360] Best Online Broker

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/award-2026-investing-in-the-web.png (alternative text: Investing in the Web 2026 Award - Best Global Broker Overall))

[361] Best Global Broker Overall

(Image: https://www.interactivebrokers.co.uk/images/dam/logos/awards/logo-2026-kiplinger.svg (alternative text: Kiplinger: IBKR Rated #1 Overall Online Broker))

[362] #1 Overall Online Broker

[363] [See All Awards](https://www.interactivebrokers.co.uk/en/general/awards.php)

### Individual, Joint and Trust Account Structures

#### Account Types: Traders or Investors

[364] - INDIVIDUAL: Account owned and used by a single person.

[365] - JOINT: Account owned and used by two people.

[366] Add up to five optional Power of Attorney users.

[367] - Individual User

[368] - Optional 2nd User

[369] - Individual Account

[370] - Primary User

[371] - Secondary User

[372] - Joint Account

#### Account Information

[373] We offer many client account structures that are designed to meet the specific needs of individual traders and investors, including Individual, Joint and Trust accounts.

[374] Accounts are accepted from citizens or residents of all countries except citizens or residents of those countries or regions that are on the sanction list of the US Office of Foreign Asset Controls or similar lists, or other countries determined to be higher risk. [See all available countries](https://www.interactivebrokers.co.uk/en/accounts/open_account_country_list.php).

[375] Minimum Age Requirements:

[376] - Margin Account: 21 years of age

[377] - Cash Account: 18 years of age

### Open an Individual, Joint or Trust Account

[378] For information regarding your account, [contact Interactive Brokers](https://www.interactivebrokers.co.uk/en/support/customer-service.php).

[379] For information on SIPC coverage on your account, visit [www.sipc.org](http://www.sipc.org) or call SIPC at (202) 371-8300.

[380] Looking for a different account type? Visit our website for information about the [Family Account](https://www.interactivebrokers.co.uk/en/accounts/family-account.php), [ Individual Savings Account (ISA) ](https://www.interactivebrokers.co.uk/en/trading/isa-accounts.php), or [ Self-Invested Personal Pension (SIPP)](https://www.interactivebrokers.co.uk/en/accounts/individuals/sippAccount.php).

[381] [Start Application](https://www.interactivebrokers.co.uk/Universal/Application)

[382] [Finish an Application](https://www.interactivebrokers.co.uk/sso/Login?c=t)

#### Guides

[383] [What You Need](https://www.interactivebrokers.co.uk/en/general/what-you-need-inv.php)

[384] [Choosing the Right Account](https://www.interactivebrokers.co.uk/en/accounts/account-guide.php)

#### Trust Account

[385] [Start Trust Application](https://www.interactivebrokers.co.uk/Universal/Application)

#### Get Started

[386] [Welcome Center](https://www.interactivebrokers.co.uk/en/accounts/welcome-individuals.php)

[387] Disclosures

[388] - According to StockBrokers.com Interactive Brokers Review: [Read the full article](https://www.stockbrokers.com/review/interactivebrokers) Online Broker Reviews, January 28, 2026. "The industry’s cost leader: Interactive Brokers continues to set the benchmark for cost efficiency, offering margin rates and high yields on idle cash that consistently outperform the competition." View our [margin rates](https://www.interactivebrokers.co.uk/en/whyib/low_cost.php) for more information.

[389] - Restrictions apply. See additional information on [interest rates](https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php). Credit interest rate as of November 13, 2026.

[390] - Low trading fees according to BrokerChooser Online Broker Survey 2026: [Read the full article](https://brokerchooser.com/broker-reviews/interactive-brokers-review) Online Broker Reviews, December 2025. "Interactive Brokers has low trading fees and one of the best margin rates in the industry. IB currently pays interest (up to 3.38% for USD) on cash balances if you have a $100k account (net asset value)."

[391] - ** Regulations require securities and commodities activities to be conducted in separate accounts. Universal Account refers to the consolidation of these accounts for display purposes only, enabling clients the ability to use a single platform to conduct trading activity and view consolidated activity and position information for all products and services offered.

[392] - Subject to any applicable legal or regulatory requirements.

[393] - Available currencies vary by Interactive Brokers affiliate.

[394] - Any discussion or mention of an ETF is not to be construed as a recommendation, promotion or solicitation. All investors should review and consider associated investment risks, charges and expenses of the investment company or fund prior to investing. Before acting on this material, you should consider whether it is suitable for your particular circumstances and, as necessary, seek professional advice.

[395] - For additional information and the latest quarterly metrics for Interactive Brokers Group and its affiliates, visit [Quarterly Earnings on Investor Relations](https://investors.interactivebrokers.com/en/general/about/quarterly-earnings.php). The number of client accounts displayed includes all account types across all IBG affiliates.

# Part 9. Commissions & Fees | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/pricing/commissions-home.php
- Text taken from: the page's `main` element
- Paragraphs 396–472

## Commissions & Fees

(Image: https://www.interactivebrokers.co.uk/images/dam/commissions/commissions-overview-hero-bg.jpg)

[396] COMMISSIONS

### Trade More for Less With Clear, Low Commissions.1

[397] IBKR charges commissions to deliver professional execution, not hidden costs. Trade global markets with low commissions2 that help you keep more of your performance. We offer the tools, data and execution quality serious investors rely on as they advance.

[398] - Low commissions available for US stocks and ETFs

[399] - Low margin rates and high interest paid on uninvested cash

[400] - No added spreads, account minimums, or hidden fees

[401] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

#### Stocks/ETFs

[402] [Stocks/ETFs Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php?region=americas)

[403] TIERED

[404] USD 0.0005 - 0.0035 per share

[405] FIXED

[406] USD 0.005 per share

#### Options

[407] [Options Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-options.php?region=americas)

[408] TIERED

[409] USD 0.15 - 0.65 per contract

[410] FIXED

[411] USD 0.65 per contract

#### Futures

[412] [Futures Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-futures.php?region=americas)

[413] TIERED

[414] USD 0.25 - 0.85 per contract

[415] FIXED

[416] USD 0.85 per contract

#### Spot Currencies

[417] [Spot Currencies Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-spot-currencies.php?region=americas)

[418] 0.08 - 0.20 bps x Trade Value

[419] Spreads as narrow as 1/10 PIP

#### Bonds

[420] [Bonds Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-bonds.php?region=americas)

[421] 10 bps x Face Value

#### Mutual Funds

[422] [Mutual Funds Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-mutual-funds.php?region=americas)

[423] 3% (max USD 14.95) x Trade Value

[424] No Fee Funds: $0 per transaction

[425] View commissions for global markets and products, including cryptocurrencies, metals, CFDs, and the IBKR Global Outsourced Trading Desk.

[426] [See All Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php?region=americas)

### Choose Your Pricing Plan

[427] We offer flexible pricing plans tailored to your trading style, volume and frequency.

[428] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

#### Fixed Pricing

[429] Designed for Active Traders.

[430] USD 0.005

[431] US stocks and ETFs per share (min)

[432] - Single per-share rate that covers all transaction costs

[433] - Access IB SmartRoutingSM system

[434] - Predictable cost structure with fixed rate simplicity

[435] - Minimum per order: USD 1.00

[436] - Maximum per order: 1 percent of trade value

[437] Why choose Fixed Pricing?

[438] All-inclusive pricing that includes all exchange, clearing and regulatory fees.

#### Tiered Pricing

[439] Designed for High Volume Traders.

[440] USD 0.0005 to USD 0.0035

[441] US stocks and ETFs per share

[442] - Rates fall as monthly volume rises

[443] - Exchange rebates passed through

[444] - Access IB SmartRoutingSM system

[445] - Low minimum per order: USD 0.35

[446] - Full transparency on execution costs

[447] Why choose Tiered Pricing?

[448] Lower rates for higher volume. Direct pass-through of exchange, regulatory, and clearing fees.

[449] Exchange, clearing and regulatory fees apply. Minimum order fees apply.

[450] [See All Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php?region=americas)[Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

### "Interactive Brokers continues to set the benchmark for cost efficiency, offering margin rates and high yields on idle cash that consistently outperform the competition. For the active trader, these are not just perks — they are material contributors to the bottom line."

[451] [

#### - StockBrokers.com | May 04, 2026

### More Than Low Commissions

[452] IBKR pricing helps you keep costs down and support stronger long-term performance.

#### Best Execution

[453] Our smart routing technology searches for the best available price for your order at the time of execution, potentially saving you more than the commission cost.

[454] [Learn About BestXSM](https://www.interactivebrokers.co.uk/en/trading/smart-routing.php)

#### Financial Strength

[455] Trade with confidence knowing you're with a broker that maintains significant excess capital and automated risk controls.

[456] [IBKR Protection](https://www.interactivebrokers.co.uk/en/general/financial-strength.php)

#### Low Margin Rates1

[457] Access margin rates amongst the lowest in the industry, allowing you to leverage your portfolio more efficiently.

[458] [See Margin Rates](https://www.interactivebrokers.co.uk/en/trading/margin-rates.php)

### Get Started

[459] Trade with a broker built for investors who look beyond free trades.

[460] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

### Frequently Asked Questions

[461] It's the central overview of Interactive Brokers' published commission schedules and pricing plans. It summarizes typical market commission rates across product types and links to full schedules, disclosures, and plan comparisons.

[462] Fixed pricing uses a single published rate per share or per contract (with stated minimums/maximums) for predictable costs. Tiered pricing offers lower base rates that can decline as your monthly trading volume increases, with exchange, regulatory, and clearing costs (and potential rebates) passed through.

[463] Fractional share trades generally follow the same commission schedule as whole-share trades for the applicable plan, unless otherwise specified in the commission disclosures.

[464] Yes. IBKR generally publishes minimum per order and maximum (often expressed as a percentage of trade value) depending on product and pricing plan. Always review the detailed schedule for your market and product.

[465] The commissions overview emphasizes transparent pricing and states there are no added spreads, platform fees, or account minimums on the commissions overview page, but investors should still review product-specific third-party fees and disclosures.

[466] Yes. IBKR states that commission rates may change and can vary by program, arrangement, region, and client type. For the most accurate number, consult the current commissions schedule.

[467] IBKR Pro with Tiered pricing is designed for higher-volume traders who want declining base rates and pass-through rebates/fees, plus access to advanced trading technology and global market access.

[468] Disclosures

[469] - Low trading fees according to BrokerChooser Online Broker Survey 2026: [Read the full article](https://brokerchooser.com/broker-reviews/interactive-brokers-review) Online Broker Reviews, December 2025. "Interactive Brokers has low trading fees and one of the best margin rates in the industry. IB currently pays interest (up to 3.38% for USD) on cash balances if you have a $100k account (net asset value)."

[470] - Low commissions do not eliminate the risks associated with trading. All investments involve risk, including the possible loss of principal, and investors should carefully consider their investment objectives and risk tolerance before trading.

[471] - 1 basis point=0.0001.

[472] - IBKR may change these rates at any time in its sole discretion. Commission rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker or managed by an advisor may pay additional commissions set by their introducing broker or advisor. Clients should contact their introducing broker or advisor about the rates that will apply to their account.

# Part 10. Commissions Stocks | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php
- Text taken from: the page's `main` element
- Paragraphs 473–1481

## Commissions Stocks

(Image: https://www.interactivebrokers.co.uk/images/dam/commissions/commissions-overview-hero-bg.jpg)

[473] COMMISSIONS

### Stocks, ETFs, Warrants and Structured Products

[474] Minimize Your Costs to Maximize Your Returns*. Low commissions with no added spreads, ticket charges, platform fees, or account minimums.

[475] - Americas

[476] - Europe

[477] - Middle East

[478] - Asia Pacific

#### UNITED STATES

[479] Monthly Volume (shares)1,5 | Tiered | Fixed

[480] ≤ 300,000 | USD 0.0035 | USD 0.005

[481] 300,001 - 3,000,000 | USD 0.0020

[482] 3,000,001 - 20,000,000 | USD 0.0015

[483] 20,000,001 - 100,000,000 | USD 0.0010

[484] > 100,000,000 | USD 0.0005

[485] Minimum per order (shares) | USD 0.35 11 | USD 1.00 11

[486] Maximum per order | 1% of Trade Value2,6 | 1% of Trade Value2,6

[487] IB SmartRoutingSM

[488] Eligibility | All | All

[489] Third Party Fees

[490] - Regulatory Fees

[491] - Exchange Fees

[492] - Clearing Fees

[493] - Pass-Through Fees

[494] |

[495] - Regulatory Fees

[496] Fractional Shares 10,11 | Commissions charged for fractional share trades and whole share trades are the same unless otherwise noted.

###### United States - Fees

#### Regulatory Fees

[497] SEC Transaction Fee: USD 0.0000206 * Value of Aggregate Sales

[498] FINRA Trading Activity Fee: USD 0.00 * Quantity Sold3

[499] FINRA Consolidated Audit Trail Fees: USD 0.000003 * Quantity 9

#### Exchange Fees

[500] [AMEX](https://www.interactivebrokers.co.uk/en/accounts/fees/AMEXstkfee.php?nhf=T) [ARCA](https://www.interactivebrokers.co.uk/en/accounts/fees/ARCAstkfee.php?nhf=T) [ARCAEDGE](https://www.interactivebrokers.co.uk/en/accounts/fees/ARCAEDGEstkfee.php?nhf=T) [BATS](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSstkfee.php?nhf=T) [BLUEOCEAN](https://www.interactivebrokers.co.uk/en/accounts/fees/blueocean_ats.php?nhf=T) [BYX](https://www.interactivebrokers.co.uk/en/accounts/fees/BYXstkfee.php?nhf=T) [CBOE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOEoptfee.php?nhf=T) [CHX](https://www.interactivebrokers.co.uk/en/accounts/fees/CHXstkfee.php?nhf=T) | [Direct Edge](https://www.interactivebrokers.co.uk/en/accounts/fees/DIRECTEDGEstkfee.php?nhf=T) [EDGEA](https://www.interactivebrokers.co.uk/en/accounts/fees/EDGEAstkfee.php?nhf=T) [EDGX](https://www.interactivebrokers.co.uk/en/accounts/fees/EDGXoptfee.php?nhf=T) [FOX RIVER Algo](https://www.interactivebrokers.co.uk/en/accounts/fees/FOXRIVERALGOstkfee.php?nhf=T) [IBEOS](https://www.interactivebrokers.co.uk/en/accounts/fees/IBEOSstkfee.php?nhf=T) [IBKRATS](https://www.interactivebrokers.co.uk/en/accounts/fees/IBKRATSFees.php?nhf=T) [IEX](https://www.interactivebrokers.co.uk/en/accounts/fees/IEXstkfee.php?nhf=T) [ISE](https://www.interactivebrokers.co.uk/en/accounts/fees/ISEoptfee.php?nhf=T#iseStk) | [JEFFALGO](https://www.interactivebrokers.co.uk/en/accounts/fees/JEFFALGOstkfees.php?nhf=T) [LTSE](https://www.interactivebrokers.co.uk/en/accounts/fees/LTSEstkfee.php?nhf=T) [MEMX](https://www.interactivebrokers.co.uk/en/accounts/fees/MEMXstkfee.php?nhf=T) [MIAX - PEARL](https://www.interactivebrokers.co.uk/en/accounts/fees/MIAXstkfee.php?nhf=T) [NASDAQ/Island](https://www.interactivebrokers.co.uk/en/accounts/fees/INETstkfee.php?nhf=T) [NASDAQ BX](https://www.interactivebrokers.co.uk/en/accounts/fees/BEXstkfee.php?nhf=T) [NASDAQ PSX](https://www.interactivebrokers.co.uk/en/accounts/fees/NasdaqPSXstkfee.php?nhf=T) [NASDAQRLP](https://www.interactivebrokers.co.uk/en/accounts/fees/NASDAQRLPFees.php?nhf=T) | [NYSE](https://www.interactivebrokers.co.uk/en/accounts/fees/NYSEstkfee.php?nhf=T) [NYSENAT](https://www.interactivebrokers.co.uk/en/accounts/fees/NYSENATstkfee.php?nhf=T) [NYSERLP](https://www.interactivebrokers.co.uk/en/accounts/fees/NYSERLPFees.php?nhf=T) [OTC LINK ECN](https://www.interactivebrokers.co.uk/en/accounts/fees/otc-link-ecn-fees.php?nhf=T)

[501] [TXSE](https://www.interactivebrokers.co.uk/en/accounts/fees/TXSEstkfee.php?nhf=T)

[502] [24X National Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/24X_National_Exchange.php?nhf=T)

#### Clearing Fees

[503] NSCC, DTC Fees: USD 0.00020 per share4

#### Pass Through Fees

[504] NYSE Pass Through Fees: Commissions * 0.000175

[505] FINRA Pass Through Fees: Commissions * 0.000563

[506] [No Transaction Fee ETFs](https://www.interactivebrokers.co.uk/en/trading/commission-free-etfs-mkt.php)

#### Alternate Exchange Commissions:

[507] [API Direct Routed Orders, DARK, IBKRATS, and ALGOS](https://www.interactivebrokers.co.uk/en/accounts/fees/alternate-exchange-commissions.php?nhf=T)

#### Fixed Examples:

[508] 100 Shares @ USD 25 Share Price = USD 1.00 1,000 Shares @ USD 25 Share Price = USD 5.00 1,000 Shares @ USD 0.25 Share Price = USD 2.50

[509] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/stocksPricing2.php?nhf=T)

[510] [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### CANADA

[511] - [CAD Denominated](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-canada-cad)

[512] - [USD Denominated](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-canada-usd)

[513] Monthly Volume (shares)1,5 | Tiered | Fixed

[514] ≤ 300,000 | CAD 0.008 | CAD 0.01

[515] 300,001 - 3,000,000 | CAD 0.005

[516] 3,000,001 - 20,000,000 | CAD 0.004

[517] 20,000,000 | CAD 0.003

[518] Minimum per order | CAD 1.00 | CAD 1.00

[519] Maximum per order | 0.5% of Trade Value2,7 | 0.5% of Trade Value2,7

[520] IB SmartRoutingSM

[521] Third Party Fees

[522] - Exchange Fees

[523] - Clearing Fees

[524] - Regulatory Fees

[525] |

[526] None

[527] Monthly Volume (shares)1,5 | Tiered8 | Fixed8

[528] ≤ 300,000 | USD 0.006 | USD 0.008

[529] 300,001 - 3,000,000 | USD 0.004

[530] 3,000,001 - 20,000,000 | USD 0.003

[531] 20,000,000 | USD 0.002

[532] Minimum per order | USD 0.80 | USD 0.80

[533] Maximum per order | 0.4% of Trade Value2,7 | 0.4% of Trade Value2,7

[534] IB SmartRoutingSM

[535] Third Party Fees

[536] - Exchange Fees

[537] - Clearing Fees

[538] - Regulatory Fees

[539] |

[540] None

###### Canada - Fees

#### Exchange Fees

[541] [Aequitas NEO](https://www.interactivebrokers.co.uk/en/accounts/fees/AequitasNEOstkfee.php?nhf=T) [Aequitas NEO Lit](https://www.interactivebrokers.co.uk/en/accounts/fees/AequitasNEOLITstkfee.php?nhf=T) [ALPHA](https://www.interactivebrokers.co.uk/en/accounts/fees/ALPHAstkfee.php?nhf=T) [Canadian Securities Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/PUREstkfee.php?nhf=T) [CHI-X ECN](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIX-CAstkfee.php?nhf=T) [CHI-X2 ECN](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIX-X2.php?nhf=T) [CSE2](https://www.interactivebrokers.co.uk/en/accounts/fees/CSE2.php?nhf=T) | [LYNX](https://www.interactivebrokers.co.uk/en/accounts/fees/LYNXstkfee.php?nhf=T) [Match Now](https://www.interactivebrokers.co.uk/en/accounts/fees/TRIACTstkfee.php?nhf=T) [NASDAQCXD](https://www.interactivebrokers.co.uk/en/accounts/fees/NASDAQCXD.php?nhf=T) [NEOD](https://www.interactivebrokers.co.uk/en/accounts/fees/NEOD.php?nhf=T) [Omega ECN](https://www.interactivebrokers.co.uk/en/accounts/fees/Omegastkfee.php?nhf=T) [TSX and TXS Venture](https://www.interactivebrokers.co.uk/en/accounts/fees/TSXstkfee.php?nhf=T)

#### Clearing Fees

[542] All not listed below: CAD 0.00017 per share/capped at CAD 2.00 per order

[543] VENTURE: CAD 0.00010 per share/capped at CAD 2.00 per order

#### Regulatory Fees

[544] SEC Transaction Fee: CAD 0.00011 per share/capped at CAD 3.30 per trade (not per order)

#### Fixed Example:

[545] 100 Shares @ CAD 25 Share Price = CAD 1.00

#### MEXICO

[546] Monthly Volume (shares) | Tiered | Fixed

[547] All | N/A | MXN 0.1% * trade value

[548] Minimum per order | N/A | MXN 60.00

[549] IB SmartRoutingSM | N/A

[550] Third Party Fees | N/A

[551] None

###### Mexico - Example

#### Fixed Example:

[552] 700 Shares @ MXN 100 Share Price = MXN 70.00

#### Brazil

[553] Monthly Trade Value (BRL)1,2 | Tiered | Fixed

[554] ≤ 300,000,000 | 0.07% of Trade Value | N/A

[555] 300,000,000.01 – 500,000,000 | 0.05% of Trade Value

[556] > 500,000,000 | 0.03% of Trade Value

[557] Minimum per order | N/A | N/A

[558] IB SmartRoutingSM | | N/A

[559] Third Party Fees

[560] - Exchange Fees

[561] - Clearing Fees

[562] - Regulatory Fees

[563] |

[564] None

###### Brazil - Fees

#### Exchange, Clearing and Regulatory Fees

[565] [B3 Brazil](https://www.interactivebrokers.co.uk/en/accounts/fees/B3Brazilstkfee.php?nhf=T)

[566] Disclosures

[567] - Volume tiers are applied based on monthly cumulative trade volume summed across all US and Canadian stock and ETF shares at the time of the trade. Only shares that are traded while under the Tiered pricing structure will count towards the monthly volume. Share volumes for advisor, institutions, and broker accounts are summed across all accounts for the purpose of determining volume breaks. These fees are applied on a marginal basis for a given calendar month. If for example, you execute 500,000 US shares in a month, your IB Tiered fees would be:

[568] - 300,000 shares at USD 0.0035

[569] - 200,000 shares at USD 0.002

[570] - Plus the applicable exchange, ECN and/or specialist fees based on execution venue.

[571] - Fee Holiday of Trading Activity Fee for trades from Oct 1, 2026 through Dec 31, 2026.

[572] - Maximum 0.5% of trade value.

[573] - Orders where the commission cap is applied do not count towards the monthly volume tiers.

[574] - In the event the calculated maximum per order is less than the minimum per order, the maximum per order will be assessed. For example, a purchase to buy 10 shares of a $0.20 stock will be charged $0.02 (10 shares x 0.005/share = 0.05 commission, minimum 1.00 per Order, capped at 10 shares x 0.20 x 1% = 0.02).

[575] - For orders that are immediately executed against an existing bid or offer on the exchange's order book, an exchange liquidity removing fee will be added. See the Tiered North America section for details of the exchange fees.

[576] - For TSX USD denominated stocks only.

[577] - The fees include Prospective CAT Fees (on-going fee) as well as Historical CAT Assessment Fee that will expire once the historical cost is collected. Note that FINRA CAT will reevaluate the Prospective CAT Fees twice a year to reflect actual CAT costs.

[578] - Fractional share trades are subject to the same commission rates as whole share trades, with a minimum commission of USD 0.01. For each fractional share trade, you will be charged the greater of 1% of the trade value or USD 0.01. Examples:

[579] - When buying 50% of a share at a full share price of USD 10.00 (USD 5.00 trade value): Commission = USD 0.05

[580] - When buying 5% of a share at a full share price of USD 15.00 (USD 0.75 trade value): Commission = USD 0.01

[581] - Dividend Reinvestment shares for Tiered are subject to a minimum commission lesser of 0.35 USD or 0.1% of Trade Value per Order. Dividend Reinvestment shares for Fixed are subject to a minimum commission lesser of 1 USD or 0.1% of Trade Value per Order.

[582] - Commissions apply to all order types.

[583] - Tiered commissions will be capped at 0.5% of trade value

[584] - When using IB SmartRoutingSM, clients should be aware that IB may route the order to an exchange with a better quoted price but with substantially higher fees. In particular, clients should understand the ECN charges for removing liquidity when sending marketable orders for low priced stocks (under USD 2.50).

[585] - Our Tiered commission schedules (which cover commissions plus external venue fees/rebates) are not intended to be a direct pass-through of exchange and third-party fees and rebates. Costs passed on to clients in IBKR's Tiered commission schedule may be greater than the costs paid to the relevant exchange or third party by the IBKR entity responsible for execution (Executing Broker), subject to applicable laws. For example, the Executing Broker may pay lower fees than the fees paid by clients to IBKR; likewise, rebates passed on to clients by IBKR may be less than the rebates the Executing Broker receives from the relevant exchange or third party. For example, if the Executing Broker receives higher rebates (or pays lower fees) for exceeding volume thresholds on a particular exchange / third party, it typically will not pass these volume-based incremental rebates/fee discounts directly to clients.

[586] - Please note that directed API orders cannot use the Tiered fee structure. SmartRouted API orders can use either the Tiered or Fixed structure.

[587] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

[588] - Modified orders will be treated as the cancellation and replacement of an existing order with a new order. On certain exchanges, this may have the effect of subjecting modified orders to commission minimums as if they were new orders. For example, if an order for 200 shares is submitted and 100 shares execute, then you modify the order and another 100 shares execute, a commission minimum would be applied to both 100 share orders. Orders that persist overnight will be considered a new order for the purposes of determining order minimums.

[589] - If IBKR receives a rebate payment for a pink sheet or other OTC stock execution, this rebate is not passed to the client.

[590] - IBKR may change these rates at any time in its sole discretion. Commission rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker or managed by an advisor may pay additional commissions set by their introducing broker or advisor. Clients should contact their introducing broker or advisor about the rates that will apply to their account.

[591] * Lower investment costs will increase your overall return on investment, but lower costs do not guarantee that your investment will be profitable.

#### Austria

[592] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[593] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.1% of Trade Value

[594] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[595] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[596] > 500,000,000 | 0.015% of Trade Value

[597] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[598] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[599] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[600] Maximum per order (shares) | EUR 29.00

[601] None

[602] |

[603] None

[604] Maximum per order (fractional shares)

[605] None

[606] | |

[607] IB SmartRoutingSM

[608] Third Party Fees2

[609] - Exchange Fees

[610] - Clearing Fees

[611] - Regulatory Fees

[612] |

[613] None3

[614] |

[615] None

###### Austria - Fees

###### Exchange, Clearing and Regulatory Fees

[616] [AQUIS (AQEUAT)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [Turquoise (TGHEAT)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T) [CBOE EU (DXEAT)](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T ) [VSE](https://www.interactivebrokers.co.uk/en/accounts/fees/VSEStkFees.php?nhf=T)

###### Fixed Examples:

[617] 100 Shares @ EUR 40 Share Price = EUR 4.00

[618] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Baltic Region (Estonia, Latvia, Lithuania)

[619] Monthly Trade Value (EUR)1 | Tiered | Fixed

[620] ≤ 50,000,000 | 0.05% of Trade Value | 0.2% of Trade Value

[621] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[622] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[623] > 500,000,000 | 0.015% of Trade Value

[624] Minimum per order | EUR 1.25 | EUR 10.00

[625] Maximum per order | EUR 29.00 | None

[626] IB SmartRoutingSM

[627] Third Party Fees2

[628] - Exchange Fees

[629] - Clearing Fees

[630] |

[631] None

###### Baltic Region (Estonia, Latvia, Lithuania) - Fees

###### Exchange, Clearing and Regulatory Fees

[632] [NASDAQ Baltic - Estonia (N.TALLINN)](https://www.interactivebrokers.co.uk/en/accounts/fees/baltic-fees.php?nhf=T) [NASDAQ Baltic - Latvia (N.RIGA)](https://www.interactivebrokers.co.uk/en/accounts/fees/baltic-fees.php?nhf=T) [NASDAQ Baltic - Lithuania (N.VILNIUS)](https://www.interactivebrokers.co.uk/en/accounts/fees/baltic-fees.php?nhf=T)

###### Fixed Examples:

[633] 100 Shares @ EUR 50 Share Price = EUR 10.00

[634] 250 Shares @ EUR 25 Share Price = EUR 12.50

[635] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Belgium

[636] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[637] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[638] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[639] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[640] > 500,000,000 | 0.015% of Trade Value

[641] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[642] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[643] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[644] Maximum per order (shares) | EUR 29.00

[645] None

[646] |

[647] None

[648] Maximum per order (fractional shares)

[649] None

[650] | |

[651] IB SmartRoutingSM

[652] Third Party Fees2

[653] - Exchange Fees

[654] - Clearing Fees

[655] |

[656] None3

[657] |

[658] None

###### Belgium - Fees

###### Exchange and Clearing Fees

[659] [AQUIS (AQEUEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [BATS Europe (BATEEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CBOE EU/ DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T) [CHIX (CHIXEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [ENEXT.BE](https://www.interactivebrokers.co.uk/en/accounts/fees/combinedEurStkFees.php?nhf=T) [Turquoise (TRQXEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed - Smart Routed Example:

[660] 75 Shares @ EUR 80 Share Price = EUR 3.00

###### Fixed - Direct Routed Examples:

[661] 100 Shares @ EUR 40 Share Price = EUR 4.00 250 Shares @ EUR 25 Share Price = EUR 6.25

[662] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Czech Republic

[663] Monthly Trade Value (EUR)1 | Tiered | Fixed

[664] ≤ 50,000,000 | N/A | 0.15% of Trade Value

[665] 50,000,000.01 - 100,000,000 | N/A

[666] 100,000,000.01 - 500,000,000 | N/A

[667] > 500,000,000 | N/A

[668] Minimum per order | N/A | CZK 70

[669] Maximum per order | N/A | None

[670] IB SmartRoutingSM

[671] Third Party Fees2 | N/A

[672] Third Party Pass Through Fees

###### Czech Republic - Fees

###### Exchange, Clearing and Regulatory Fees

[673] [PRA](https://www.interactivebrokers.co.uk/en/accounts/fees/PRAStkFees.php?nhf=T)

###### Fixed Example:

[674] 100 Shares @ CZK 500 Share Price = CZK 75

[675] 1000 Shares @ CZK 1000 Share Price = CZK 1500

#### Denmark

[676] Monthly Trade Value (DKK)1 | Tiered | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[677] ≤ 400,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[678] 400,000,000.01 - 800,000,000 | 0.03% of Trade Value

[679] 800,000,000.01 - 4,000,000,000 | 0.02% of Trade Value

[680] > 4,000,000,000 | 0.015% of Trade Value

[681] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[682] Minimum per order (shares) | DKK 10.00 | DKK 49.00 | DKK 65.00

[683] Minimum per order (fractional shares) | DKK 10.00 | DKK 10.00

[684] Maximum per order (shares)

[685] None

[686] |

[687] None

[688] |

[689] None

[690] Maximum per order (fractional shares)

[691] IB SmartRoutingSM

[692] Third Party Fees2

[693] - Exchange Fees

[694] - Clearing Fees

[695] - Regulatory Fees

[696] |

[697] None

[698] |

[699] None

###### Denmark - Fees

###### Exchange, Clearing and Regulatory Fees

[700] [CPH](https://www.interactivebrokers.co.uk/en/accounts/fees/copenhagen-stock-exchange-cph.php?nhf=T) [AQUIS (AQEUDK)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [CBOE EU/ DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T) | [CHIX (CHIXDK)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [Turquoise (TGHEDK)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed Example:

[701] 100 Shares @ DKK 50 Share Price = DKK 49

#### France

[702] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6

[703] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[704] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[705] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[706] > 500,000,000 | 0.015% of Trade Value

[707] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[708] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[709] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[710] Maximum per order (shares) | EUR 29.00

[711] None

[712] |

[713] None

[714] Maximum per order (fractional shares)

[715] None

[716] | |

[717] IB SmartRoutingSM

[718] Third Party Fees2

[719] - Exchange Fees

[720] - Clearing Fees

[721] |

[722] None3

[723] |

[724] None

###### France - Fees

###### Exchange and Clearing Fees

[725] [BATS Europe (BATEEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CBOE EU/ DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T) [CHIX (CHIXEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [SBF](https://www.interactivebrokers.co.uk/en/accounts/fees/combinedEurStkFees.php?nhf=T) [Turquoise (TRQXEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed - Smart Routed Example:

[726] 75 Shares @ EUR 80 Share Price = EUR 3.00

###### Fixed - Direct Routed Examples:

[727] 100 Shares @ EUR 40 Share Price = EUR 4.00 250 Shares @ EUR 25 Share Price = EUR 6.25 200 Shares @ EUR 30 Share Price = EUR 6.00

[728] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Germany

[729] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6 | Fixed - Direct Routing (SWB)6 | Fixed - Direct Routing (GETTEX)6

[730] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value | 0.12% of Trade Value | 0.05% of Trade Value

[731] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[732] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[733] > 500,000,000 | 0.015% of Trade Value

[734] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[735] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00 | EUR 6.00 | EUR 3.00

[736] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[737] Maximum per order (shares) | EUR 29.00

[738] None

[739] |

[740] None

[741] |

[742] None

[743] |

[744] None

[745] Maximum per order (fractional shares)

[746] None

[747] | | | |

[748] IB SmartRoutingSM

[749] Third Party Fees2

[750] - Exchange Fees

[751] - Clearing Fees

[752] - Regulatory Fees

[753] |

[754] None

[755] |

[756] None

[757] |

[758] None

[759] |

[760] None

###### Germany - Fees

###### Exchange, Clearing and Regulatory Fees

[761] [AQUIS (AQEUDE)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [BATS Europe (BATEDE)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CBOE EU/ DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T) [CHIX (CHIXCH)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [FWB](https://www.interactivebrokers.co.uk/en/accounts/fees/FWBStkFees.php?nhf=T) | [GETTEX](https://www.interactivebrokers.co.uk/en/accounts/fees/GETTEXStkFees.php?nhf=T) [SWB](https://www.interactivebrokers.co.uk/en/accounts/fees/SWBStkFees.php?nhf=T) [Tradegate](https://www.interactivebrokers.co.uk/en/accounts/fees/TRADEGATEStkFees.php?nhf=T) [Turquoise (TRQXDE)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T) [Xetra (IBIS)](https://www.interactivebrokers.co.uk/en/accounts/fees/IBIS-StkFees.php?nhf=T)

###### Fixed - Smart Routed Example:

[762] 75 Shares @ EUR 80 Share Price = EUR 3.00

###### Fixed - Direct Routed Examples:

[763] SWB:

[764] 100 Shares @ EUR 50 Share Price = EUR 6.00 400 Shares @ EUR 15 Share Price = EUR 7.20

[765] GETTEX - Stocks and Warrants:

[766] 500 Shares @ EUR 12 Share Price = EUR 3.00

[767] All Other Direct Routed:

[768] 100 Shares @ EUR 40 Share Price = EUR 4.00

[769] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Hungary

[770] - HUF Denominated

[771] - EUR Denominated

[772] Monthly Trade Value (EUR)1 | Tiered | Fixed

[773] ≤ 50,000,000 | 0.05% of Trade Value | Buys: 0.55% of Trade Value4 Sells: 0.1% of Trade Value

[774] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[775] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[776] > 500,000,000 | 0.015% of Trade Value

[777] Minimum per order | HUF 200.00 | HUF 200.00

[778] IB SmartRoutingSM

[779] Third Party Fees2

[780] - Exchange Fees

[781] - Clearing Fees

[782] - Regulatory Fees

[783] - Third Party Pass-Through Fees

[784] |

[785] Third Party Pass-Through Fees

[786] Monthly Trade Value (EUR)1 | Tiered | Fixed

[787] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value

[788] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[789] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[790] > 500,000,000 | 0.015% of Trade Value

[791] Minimum per order | EUR 1.25 | EUR 3.00

[792] Maximum per order | EUR 29.00 | None

[793] IB SmartRoutingSM

[794] Third Party Fees2

[795] - Exchange Fees

[796] - Clearing Fees

[797] - Regulatory Fees

[798] - Third Party Pass-Through Fees

[799] |

[800] Third Party Pass-Through Fees

###### Hungary - Fees

###### Exchange, Clearing and Regulatory Fees

[801] [BUX](https://www.interactivebrokers.co.uk/en/accounts/fees/BUXStkFees.php?nhf=T)

###### Fixed Examples:

[802] 800 Shares @ HUF 250 Share Price = HUF 200.00

[803] 1,000 Shares @ HUF 300 Share Price = HUF 300.00

#### Italy

[804] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6

[805] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[806] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[807] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[808] > 500,000,000 | 0.015% of Trade Value

[809] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[810] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[811] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[812] Maximum per order (shares) | EUR 29.00

[813] None

[814] |

[815] None

[816] Maximum per order (fractional shares)

[817] None

[818] | |

[819] IB SmartRoutingSM

[820] Third Party Fees2

[821] - Exchange Fees

[822] - Clearing Fees

[823] - Regulatory Fees

[824] |

[825] None

[826] |

[827] None

###### Italy - Fees

###### Exchange, Clearing and Regulatory Fees

[828] [AQUIS (AQEUIT)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [BVME](https://www.interactivebrokers.co.uk/en/accounts/fees/BVMEStkFees.php?nhf=T) [BATS Europe (BATEIT)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) | [CBOE EU/ DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T) [CHIX (CHIXIT)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [Turquoise (TGHEIT)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed - Smart Routed Example:

[829] 75 Shares @ EUR 80 Share Price = EUR 3.00

###### Fixed - Direct Routed Examples:

[830] Warrants & Structured Products:

[831] 120 Shares @ EUR 50 Share Price = EUR 6.00 150 Shares @ EUR 60 Share Price = EUR 9.00

[832] All Other Direct Routed:

[833] 100 Shares @ EUR 40 Share Price = EUR 4.00

[834] 250 Shares @ EUR 30 Share Price = EUR 7.50

[835] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Netherlands

[836] - [EUR Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-netherlands-eur)

[837] - [USD Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-netherlands-usd)

[838] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[839] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[840] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[841] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[842] > 500,000,000 | 0.015% of Trade Value

[843] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[844] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[845] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[846] Maximum per order (shares) | EUR 29.00

[847] None

[848] |

[849] None

[850] Maximum per order (fractional shares)

[851] None

[852] | |

[853] IB SmartRoutingSM

[854] Third Party Fees2

[855] - Exchange Fees

[856] - Clearing Fees

[857] - Regulatory Fees

[858] |

[859] None3

[860] |

[861] None

[862] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[863] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[864] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[865] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[866] > 500,000,000 | 0.015% of Trade Value

[867] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[868] Minimum per order (shares) | USD 1.70 | USD 4.00 | USD 6.00

[869] Minimum per order (fractional shares) | USD 1.70 | USD 1.70

[870] Maximum per order (shares) | USD 39.00

[871] None

[872] |

[873] None

[874] Maximum per order (fractional shares) | USD 39.00

[875] None

[876] |

[877] IB SmartRoutingSM

[878] Third Party Fees2

[879] - Exchange Fees

[880] - Clearing Fees

[881] - Regulatory Fees

[882] |

[883] None

[884] |

[885] None

###### Netherlands - Fees

###### Exchange Fees

[886] [AEB](https://www.interactivebrokers.co.uk/en/accounts/fees/combinedEurStkFees.php?nhf=T) [BATS Europe (BATEEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CBOE EU/ DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T) [CHIX (CHIXEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [Turquoise (TRQXEN)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed - Smart Routed Example:

[887] 75 Shares @ EUR 80 Share Price = EUR 3.00

###### Fixed - Direct Routed Examples:

[888] 100 Shares @ EUR 40 Share Price = EUR 4.00 250 Shares @ EUR 25 Share Price = EUR 6.25 120 Shares @ EUR 50 Share Price = EUR 6.00

[889] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Norway

[890] Monthly Trade Value (NOK) | Tiered | Fixed

[891] ≤ 400,000,000 | 0.05% of Trade Value | 0.05% of Trade Value

[892] 400,000,000.01 - 800,000,000 | 0.03% of Trade Value

[893] 800,000,000.01 - 4,000,000,000 | 0.02% of Trade Value

[894] > 4,000,000,000 | 0.015% of Trade Value

[895] Minimum per order | NOK 10.00 | NOK 49.00

[896] IB SmartRoutingSM

[897] Third Party Fees2

[898] - Exchange Fees

[899] - Clearing Fees

[900] - Regulatory Fees

[901] |

[902] None

###### Norway - Fees

###### Exchange, Clearing and Regulatory Fees

[903] [AQUIS (AQEUNO)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [OMXNO](https://www.interactivebrokers.co.uk/en/accounts/fees/OMXNOStkFees.php?nhf=T)

###### Fixed Examples:

[904] 100 Shares @ NOK 50 Share Price = NOK 49.00 1,000 Shares @ NOK 150 Share Price = NOK 75.00

#### Poland

[905] Monthly Trade Value (EUR)1 | Tiered | Fixed

[906] ≤ 50,000,000 | 0.05% of Trade Value | 0.1% of Trade Value

[907] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[908] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[909] > 500,000,000 | 0.015% of Trade Value

[910] Minimum per order | PLN 5.00 | PLN 15.00

[911] Maximum per order | PLN 125.00 | None

[912] IB SmartRoutingSM

[913] Third Party Fees2

[914] - Exchange Fees

[915] - Clearing Fees

[916] - Regulatory Fees

[917] - Third Party Pass-Through Fees

[918] |

[919] Third Party Pass-Through Fees

###### Poland - Fees

###### Exchange, Clearing and Regulatory Fees

[920] [WSE](https://www.interactivebrokers.co.uk/en/accounts/fees/WSEstkfees.php?nhf=T)

###### Fixed Examples:

[921] 200 Shares @ PLN 75 Share Price = PLN 15.00 500 Shares @ PLN 55 Share Price = PLN 27.50

#### Portugal

[922] Monthly Trade Value (EUR)1 | Tiered | Fixed

[923] ≤ 50,000,000 | 0.05% of Trade Value | 0.15% of Trade Value

[924] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[925] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[926] > 500,000,000 | 0.015% of Trade Value

[927] Minimum per order | EUR 1.25 | EUR 6.00

[928] Maximum per order | EUR 29.00 | None

[929] IB SmartRoutingSM

[930] Third Party Fees2

[931] - Exchange Fees

[932] |

[933] None

###### Portugal - Fees

###### Exchange Fees

[934] [BVL](https://www.interactivebrokers.co.uk/en/accounts/fees/bvl.php?nhf=T)

###### Fixed Examples:

[935] 100 Shares @ EUR 50 Share Price = EUR 7.50

[936] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Romania

[937] Monthly Trade Value (EUR)1 | Tiered | Fixed

[938] ≤ 50,000,000 | N/A | 0.28% of Trade Value

[939] 50,000,000.01 - 100,000,000 | N/A

[940] 100,000,000.01 - 500,000,000 | N/A

[941] > 500,000,000 | N/A

[942] Minimum per order | N/A | RON 10.00

[943] Maximum per order | N/A | None

[944] IB SmartRoutingSM

[945] Third Party Fees2 | N/A | N/A

###### Romania - Examples

###### Fixed Example:

[946] 100 Shares @ RON 500 Share Price = RON 140

[947] 1000 Shares @ RON 1000 Share Price = RON 2800

#### Slovenia

[948] Monthly Trade Value (EUR)1 | Tiered | Fixed

[949] ≤ 50,000,000 | N/A | 0.35% of Trade Value

[950] 50,000,000.01 - 100,000,000 | N/A

[951] 100,000,000.01 - 500,000,000 | N/A

[952] > 500,000,000 | N/A

[953] Minimum per order | N/A | EUR 3.00

[954] Maximum per order | N/A | None

[955] IB SmartRoutingSM

[956] Third Party Fees2 | N/A

[957] Third Party Pass Through Fees

###### Slovenia - Fees

###### Exchange, Clearing and Regulatory Fees

[958] [LJSE](https://www.interactivebrokers.co.uk/en/accounts/fees/LJSEStkFees.php?nhf=T)

###### Fixed Example:

[959] 100 Shares @ EUR 50 Share Price = EUR 17.50

#### Spain

[960] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[961] ≤ 50,000,000 | N/A | 0.05% of Trade Value | 0.10% of Trade Value

[962] 50,000,000.01 - 100,000,000 | N/A

[963] 100,000,000.01 - 500,000,000 | N/A

[964] > 500,000,000 | N/A

[965] Fractional Shares | N/A | 0.05% of Trade Value

[966] Minimum per order (shares) | N/A | EUR 3.00 | EUR 4.00

[967] Minimum per order (fractional shares) | N/A | EUR 1.25

[968] Maximum per order (shares) | N/A

[969] None

[970] |

[971] None

[972] Maximum per order (fractional shares)

[973] None

[974] | |

[975] IB SmartRoutingSM | N/A

[976] Third Party Fees2 | N/A

[977] None

[978] |

[979] None

###### Spain - Fees

###### Exchange, Clearing and Regulatory Fees

[980] [AQUIS (AQEUES)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [BATS Europe (BATEES)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CBOE EU/DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php) | [CHIX (CHIXES)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [Turquoise (TGHEES)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed - Smart Routed Example:

[981] 75 Shares @ EUR 80 Share Price = EUR 3.00

###### Fixed - Direct Routed Example:

[982] 100 Shares @ EUR 40 Share Price = EUR 4.00

[983] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### Sweden

[984] - [SEK Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-sweden-sek)

[985] - [EUR Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-sweden-eur)

[986] Monthly Trade Value (SEK)1 | Tiered5 | Fixed

[987] ≤ 400,000,000 | 0.05% of Trade Value | 0.05% of Trade Value

[988] 400,000,000.01 - 800,000,000 | 0.03% of Trade Value

[989] 800,000,000.01 - 4,000,000,000 | 0.02% of Trade Value

[990] > 4,000,000,000 | 0.015% of Trade Value

[991] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[992] Minimum per order (shares) | SEK 10.00 | SEK 49.00

[993] Minimum per order (fractional shares) | SEK 10.00 | SEK 10.00

[994] Maximum per order (shares)

[995] None

[996] |

[997] None

[998] Maximum per order (fractional shares)

[999] IB SmartRoutingSM

[1000] Third Party Fees2

[1001] - Exchange Fees

[1002] |

[1003] None

[1004] Monthly Trade Value (EUR)1 | Tiered5 | Fixed

[1005] ≤ 50,000,000 | 0.05% of Trade Value | 0.10% of Trade Value

[1006] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1007] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1008] > 500,000,000 | 0.015% of Trade Value

[1009] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1010] Minimum per order (shares) | EUR 1.25 | EUR 4.00

[1011] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[1012] Maximum per order (shares) | EUR 29.00

[1013] None

[1014] Maximum per order (fractional shares) | EUR 29.00

[1015] None

[1016] IB SmartRoutingSM

[1017] Third Party Fees2

[1018] - Exchange Fees

[1019] - Clearing Fees

[1020] - Regulatory Fees

[1021] |

[1022] None

###### Sweden - Fees

###### Exchange Fees

[1023] [AQUIS (AQEUSE)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [Swedish Stock Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/SFBStkFees.php?nhf=T) [CBOE EU/DXE](https://www.interactivebrokers.co.uk/en/accounts/fees/CBOE-EU-DXE-Fees.php?nhf=T)

###### Fixed Example:

[1024] 100 Shares @ SEK 50 Share Price = SEK 49.00

#### Switzerland

[1025] - [CHF Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-switzerland-chf)

[1026] - [EUR Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-switzerland-eur)

[1027] - [GBP Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-switzerland-gbp)

[1028] - [USD Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-switzerland-usd)

[1029] - JPY Denominated

[1030] Monthly Trade Value (CHF)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6

[1031] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1032] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1033] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1034] > 500,000,000 | 0.015% of Trade Value

[1035] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1036] Minimum per order (shares) | CHF 1.50 | CHF 5.00 | CHF 6.00

[1037] Minimum per order (fractional shares) | CHF 1.50 | CHF 1.50

[1038] Maximum per order (shares) | CHF 49.00

[1039] None

[1040] |

[1041] None

[1042] Maximum per order (fractional shares)

[1043] None

[1044] | |

[1045] IB SmartRoutingSM

[1046] Third Party Fees2

[1047] - Exchange Fees

[1048] - Clearing Fees

[1049] - Regulatory Fees

[1050] |

[1051] None

[1052] |

[1053] None

[1054] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6

[1055] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1056] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1057] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1058] > 500,000,000 | 0.015% of Trade Value

[1059] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1060] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[1061] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[1062] Maximum per order (shares) | EUR 29.00

[1063] None

[1064] |

[1065] None

[1066] Maximum per order (fractional shares) | EUR 29.00

[1067] None

[1068] |

[1069] IB SmartRoutingSM

[1070] Third Party Fees2

[1071] - Exchange Fees

[1072] - Clearing Fees

[1073] - Regulatory Fees

[1074] |

[1075] None

[1076] |

[1077] None

[1078] Monthly Trade Value (GBP)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6

[1079] ≤ 40,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1080] 40,000,000.01 - 80,000,000 | 0.03% of Trade Value

[1081] 80,000,000.01 - 400,000,000 | 0.02% of Trade Value

[1082] > 400,000,000 | 0.015% of Trade Value

[1083] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1084] Minimum per order (shares) | GBP 1.00 | GBP 3.00 | GBP 6.00

[1085] Minimum per order (fractional shares) | GBP 1.00 | GBP 1.00

[1086] IB SmartRoutingSM

[1087] Third Party Fees2

[1088] - Exchange Fees

[1089] - Clearing Fees

[1090] - Regulatory Fees

[1091] |

[1092] None

[1093] |

[1094] None

[1095] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing6

[1096] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1097] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1098] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1099] > 500,000,000 | 0.015% of Trade Value

[1100] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1101] Minimum per order (shares) | USD 1.70 | USD 4.00 | USD 6.00

[1102] Minimum per order (fractional shares) | USD 1.70 | USD 1.70

[1103] Maximum per order (shares) | USD 39.00

[1104] None

[1105] |

[1106] None

[1107] Maximum per order (fractional shares) | USD 39.00

[1108] None

[1109] |

[1110] IB SmartRoutingSM

[1111] Third Party Fees2

[1112] - Exchange Fees

[1113] - Clearing Fees

[1114] - Regulatory Fees

[1115] |

[1116] None

[1117] |

[1118] None

[1119] Monthly Trade Value (JPY)1 | Tiered5 | Fixed

[1120] ≤ 150,000,000 | Tier I - 0.05% of Trade Value | 0.08% of Trade Value

[1121] 150,000,000.01 - 3,000,000,000 | Tier II - 0.04% of Trade Value

[1122] 3,000,000,000.01 - 9,000,000,000 | Tier III - 0.03% of Trade Value

[1123] 9,000,000,000.01 - 20,000,000,000 | Tier IV - 0.02% of Trade Value

[1124] 20,000,000,000.01 - 100,000,000,000 | Tier V - 0.015% of Trade Value

[1125] > 100,000,000,000 | Tier VI - 0.01% of Trade Value

[1126] Minimum per order | Tier I - JPY 80.00 Tier II - JPY 70.00 Tier III - JPY 60.00 Tier IV - JPY 40.00 Tier V - JPY 30.00 Tier VI - JPY 20.00 | JPY 80.00

[1127] IB SmartRoutingSM

[1128] Third Party Fees2

[1129] - Exchange Fees

[1130] - Clearing Fees

[1131] |

[1132] None

###### Switzerland - Fees

###### Exchange Fees

[1133] [AQUIS (AQXECH)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [BATS Europe (BATECH)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CHIX (CHIXCH)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [EBS](https://www.interactivebrokers.co.uk/en/accounts/fees/EBS-StkeEtfFees.php?nhf=T) [Turquoise TRQXCH](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed Examples:

[1134] 75 Shares @ EUR 80 Share Price = EUR 3.00

[1135] 150 Shares @ GBP 40 Share Price = GBP 3.00

[1136] 200 Shares @ CHF 50 Share Price = CHF 5.00

[1137] 250 Shares @ USD 32 Share Price = USD 4.00

[1138] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

#### United Kingdom

[1139] - [GBP Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-home)

[1140] - [EUR Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-profile)

[1141] - [USD Denominated ](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-contact)

[1142] Monthly Trade Value (GBP)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[1143] ≤ 40,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1144] 40,000,000.01 - 80,000,000 | 0.03% of Trade Value

[1145] 80,000,000.01 - 400,000,000 | 0.02% of Trade Value

[1146] > 400,000,000 | 0.015% of Trade Value

[1147] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1148] Minimum per order (shares) | GBP 1.00 | GBP 3.00 | GBP 4.00

[1149] Minimum per order (fractional shares) | GBP 1.00 | GBP 1.00

[1150] Maximum per order (shares)

[1151] None

[1152] |

[1153] None

[1154] |

[1155] None

[1156] Maximum per order (fractional shares)

[1157] IB SmartRoutingSM

[1158] Third Party Fees2

[1159] - Regulatory Fees

[1160] - Exchange Fees

[1161] - Clearing Fees

[1162] |

[1163] None

[1164] |

[1165] None

[1166] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[1167] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1168] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1169] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1170] > 500,000,000 | 0.015% of Trade Value

[1171] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1172] Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00

[1173] Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25

[1174] Maximum per order (shares) | EUR 29.00

[1175] None

[1176] |

[1177] None

[1178] Maximum per order (fractional shares) | EUR 29.00

[1179] None

[1180] |

[1181] IB SmartRoutingSM

[1182] Third Party Fees2

[1183] - Regulatory Fees

[1184] - Exchange Fees

[1185] - Clearing Fees

[1186] |

[1187] None

[1188] |

[1189] None

[1190] Monthly Trade Value (EUR)1 | Tiered5 | Fixed - IB SmartRoutingSM | Fixed - Direct Routing

[1191] ≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value

[1192] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1193] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1194] > 500,000,000 | 0.015% of Trade Value

[1195] Fractional Shares | Tiered Pricing | 0.05% of Trade Value

[1196] Minimum per order (shares) | USD 1.70 | USD 4.00 | USD 6.00

[1197] Minimum per order (fractional shares) | USD 1.70 | USD 1.70

[1198] Maximum per order (shares) | USD 39.00

[1199] None

[1200] |

[1201] None

[1202] Maximum per order (fractional shares) | USD 39.00

[1203] None

[1204] |

[1205] IB SmartRoutingSM

[1206] Third Party Fees2

[1207] - Exchange Fees

[1208] - Clearing Fees

[1209] |

[1210] None

[1211] |

[1212] None

###### United Kingdom - Fees

###### Exchange Fees

[1213] [AQUIS (AQXEUK)](https://www.interactivebrokers.co.uk/en/accounts/fees/AQUISStkFees.php?nhf=T) [BATS Europe (BATEUK)](https://www.interactivebrokers.co.uk/en/accounts/fees/BATSEurStkFees.php?nhf=T) [CHIX (CHIXUK)](https://www.interactivebrokers.co.uk/en/accounts/fees/CHIXStkFees.php?nhf=T) [Stock Exchange (LSE, LSEETF and LSEIOB1) 2](https://www.interactivebrokers.co.uk/en/accounts/fees/LSEstkfees.php?nhf=T) [Turquoise (TRQXUK)](https://www.interactivebrokers.co.uk/en/accounts/fees/TRQXStkFees.php?nhf=T)

###### Fixed Examples:

[1214] 75 Shares @ EUR 80 Share Price = EUR 3.00

[1215] 150 Shares @ GBP 40 Share Price = GBP 3.00

[1216] 250 Shares @ USD 32 Share Price = USD 4.00

[1217] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/euroStockBundlUnbund.php?nhf=T) [Cost and Charge Illustration](https://www.interactivebrokers.co.uk/en/accounts/fees/commissionExamples.php?nhf=T#example1)

[1218] Disclosures

[1219] - For more information on how the monthly tiers are calculated, please see the IBKR [Knowledge Base](https://www.ibkrguides.com/kb/article-1197.htm).

[1220] - For more information on [Third Party Transaction Fees](https://ibkr.info/article/4017), please see the IBKR Knowledge Base.

[1221] - Euronext (FR/NL/BE) – EUR 0.75 per execution exchange fee passed through on ETF products only.

[1222] - To a maximum value of HUF 4,444,444 thereafter .1%

[1223] - View tiered - direct routing commission pricing on the [EUIBSI exchange](https://www.interactivebrokers.co.uk/en/pricing/euibsi-direct-routing.php).

[1224] - IB SmartRoutingSM is not available for Warrants and Structured products. Warrants and Structured Products can use Direct Routing only.

[1225] - Commissions apply to all order types.

[1226] - Commissions on Western European stocks is just £3/€3 per trade for typical trade sizes. For larger trades (those over £6000/€6000) the cost is .05% of trade value.

[1227] - UK stamp duty will be applied to all UK share purchases.

[1228] - Value tiers are applied based on monthly cumulative trade volume summed across all stock, warrants and ETF shares. This is calculated once daily, not at the time of the trade. As such, execution reductions will start the next trading day after the threshold has been exceeded. Only shares that are traded while under the Tiered pricing structure will count towards the monthly volume. Share volumes for advisor, institution, and broker accounts are summed across all accounts for the purpose of determining volume breaks. These fees are applied on a marginal basis for a given calendar month.

[1229] - Our Tiered commission schedules (which cover commissions plus external venue fees/rebates) are not intended to be a direct pass-through of exchange and third-party fees and rebates. Costs passed on to clients in IBKR’s Tiered commission schedule may be greater than the costs paid to the relevant exchange or third party by the IBKR entity responsible for execution (Executing Broker), subject to applicable laws. For example, the Executing Broker may pay lower fees than the fees paid by clients to IBKR; likewise, rebates passed on to clients by IBKR may be less than the rebates the Executing Broker receives from the relevant exchange or third party. For example, if the Executing Broker receives higher rebates (or pays lower fees) for exceeding volume thresholds on a particular exchange / third party, it typically will not pass these volume-based incremental rebates/fee discounts directly to clients.

[1230] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

[1231] - Modified orders will be treated as the cancellation and replacement of an existing order with a new order. On certain exchanges, this may have the effect of subjecting modified orders to commission minimums as if they were new orders. For example, if an order for 200 shares is submitted and 100 shares execute, then you modify the order and another 100 shares execute, a commission minimum would be applied to both 100 share orders. Orders that persist overnight will be considered a new order for the purposes of determining order minimums.

[1232] - Please note that directed API orders cannot use the Tiered fee structure. SmartRouted API orders can use either the Tiered or Fixed structure.

[1233] - For European stock Algo orders, IB will apply the commission cap as follows: For EUR-denominated stocks every EUR 75,000 of executed value a new per order cap will be applied For CHF-denominated stocks every CHF 100,000 of executed value a new per order cap will be applied For GBP-denominated stocks every GBP 65,000 of executed value a new per order cap will be applied

[1234] - IBKR may change these rates at any time in its sole discretion. Commission rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker or managed by an advisor may pay additional commissions set by their introducing broker or advisor. Clients should contact their introducing broker or advisor about the rates that will apply to their account.

[1235] - The Panel on Takeovers and Mergers (PTM) Levy is a regulatory charge applicable to buy and sell trades in securities of eligible companies. This flat-rate levy of 1.50 GBP per qualifying trade applies conditionally. [See conditions](https://www.interactivebrokers.co.uk/en/includes/disclosures/eu-stk-ptm-levy.php?nhf=T).

[1236] * Lower investment costs will increase your overall return on investment, but lower costs do not guarantee that your investment will be profitable.

#### Israel

[1237] Monthly Trade Value (EUR)1 | Tiered | Fixed

[1238] ≤ 50,000,000 | 0.05% of Trade Value | 0.1% of Trade Value

[1239] 50,000,000.01 - 100,000,000 | 0.03% of Trade Value

[1240] 100,000,000.01 - 500,000,000 | 0.02% of Trade Value

[1241] > 500,000,000 | 0.015% of Trade Value

[1242] Minimum per order | ILS 5.25 | ILS 15.00

[1243] Maximum per order | ILS 120.00 | None

[1244] IB SmartRoutingSM

[1245] Third Party Fees2

[1246] - Clearing Fees

[1247] |

###### Israel - Fees

###### Clearing Fees

[1248] [Tel Aviv Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/TelAvivStkFees.php?nhf=T)

###### Fixed Example:

[1249] 200 Shares @ ILS 75 Share Price = ILS 15.00

#### Saudi Arabia

[1250] Monthly Trade Value (SAR)1 | Tiered | Fixed

[1251] ≤ 200,000,000 | 0.05% of Trade Value | 0.10% of Trade Value

[1252] 200,000,000.01 - 400,000,000 | 0.04% of Trade Value

[1253] > 400,000,000 | 0.03% of Trade Value

[1254] IB SmartRoutingSM

[1255] Third Party Fees2

[1256] Regulatory Fees

[1257] Exchange Fees

[1258] |

###### Saudi Arabia - Fees

###### Exchange, Clearing and Regulatory Fees

[1259] [TADAWUL](https://www.interactivebrokers.co.uk/en/accounts/fees/TADAWULStkFees.php)

#### United Arab Emirates

###### ADX

[1260] Monthly Trade Value 1 | Tiered | Fixed

[1261] All | 0.10% of Trade Value | 0.10% of Trade Value

[1262] Minimum Per Order | 5 AED | 5 AED

[1263] IB SmartRoutingSM

[1264] Third Party Fees2 | Exchange Fees | Exchange Fees

###### DFM

[1265] Monthly Trade Value 1 | Tiered | Fixed

[1266] All | 0.25% of Trade Value | 0.25% of Trade Value

[1267] Minimum Per Order | 5 AED | 5 AED

[1268] IB SmartRoutingSM

[1269] Third Party Fees2 | Exchange Fees | Exchange Fees

###### United Arab Emirates - Fees

###### Exchange Fees

[1270] [ADX](https://www.interactivebrokers.co.uk/en/accounts/fees/adx.php?nhf=T) | [DFM](https://www.interactivebrokers.co.uk/en/accounts/fees/dfm.php?nhf=T)

[1271] Disclosures

[1272] - For more information on [how the monthly tiers are calculated](https://www.ibkrguides.com/kb/article-1197.htm), please see the IBKR Knowledge Base.

[1273] - For more information on [Third Party Transaction Fees](https://www.ibkrguides.com/kb/article-4017.htm), please see the IBKR Knowledge Base.

[1274] - Commissions apply to all order types.

[1275] - Value tiers are applied based on monthly cumulative trade volume summed across all stock, warrants and ETF shares. This is calculated once daily, not at the time of the trade. As such, execution reductions will start the next trading day after the threshold has been exceeded. Only shares that are traded while under the Tiered pricing structure will count towards the monthly volume. Share volumes for advisor, institution, and broker accounts are summed across all accounts for the purpose of determining volume breaks. These fees are applied on a marginal basis for a given calendar month.

[1276] - IBKR's Tiered (i.e., commission plus external venue fees/rebates) commission models are not intended to be a direct pass-through of exchange and third-party fees and rebates. Costs passed on to clients in IBKR's Tiered commission schedule may be greater than the costs paid by IBKR to the relevant exchange, regulator, clearinghouse or third party. For example, IBKR may receive volume discounts that are not passed on to clients. Likewise, rebates passed on to clients by IBKR may be less than the rebates IBKR receives from the relevant market. For example, IBKR may receive enhanced rebate payments for exceeding volume thresholds on particular markets, but typically will not pass these enhancements directly to clients. In certain circumstances, IBKR may receive discounts with respect to third party fees, including exchange and/or clearing fees, that may not pass-through to clients.

[1277] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

[1278] - Modified orders will be treated as the cancellation and replacement of an existing order with a new order. On certain exchanges, this may have the effect of subjecting modified orders to commission minimums as if they were new orders. For example, if an order for 200 shares is submitted and 100 shares execute, then you modify the order and another 100 shares execute, a commission minimum would be applied to both 100 share orders. Orders that persist overnight will be considered a new order for the purposes of determining order minimums.

[1279] - Please note that directed API orders cannot use the Tiered fee structure. SmartRouted API orders can use either the Tiered or Fixed structure.

[1280] - IBKR may change these rates at any time in its sole discretion. Commission rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker or managed by an advisor may pay additional commissions set by their introducing broker or advisor. Clients should contact their introducing broker or advisor about the rates that will apply to their account.

[1281] * Lower investment costs will increase your overall return on investment, but lower costs do not guarantee that your investment will be profitable.

#### Australia

[1282] Monthly Trade Value (AUD)1,2 | Tiered | Fixed

[1283] ≤ 3,000,000 | Tier I - 0.08% of Trade Value | 0.08% of Trade Value

[1284] 3,000,000.01 - 30,000,000 | Tier II - 0.05% of Trade Value

[1285] 30,000,000.01 - 100,000,000 | Tier III - 0.03% of Trade Value

[1286] 100,000,000.01 - 300,000,000 | Tier IV - 0.025% of Trade Value

[1287] > 300,000,000 | Tier V - 0.015% of Trade Value

[1288] Minimum per order | Tier I - AUD 5.00 Tier II - AUD 4.00 Tier III - AUD 3.00 Tier IV - AUD 2.00 Tier V - AUD 1.00 | AUD 6.00

[1289] IB SmartRoutingSM

[1290] Third Party Fees

[1291] - Exchange Fees

[1292] - Clearing Fees

[1293] |

[1294] None

###### Australia - Fees

###### Exchange, Clearing and Regulatory Fees

[1295] [ASX](https://www.interactivebrokers.co.uk/en/accounts/fees/ASX-Fees.php) [ASXCEN](https://www.interactivebrokers.co.uk/en/accounts/fees/ASXCENFees.php) [Cboe Australia](https://www.interactivebrokers.co.uk/en/accounts/fees/Cboe-Australia-StkFees.php)

###### Fixed Example:

[1296] 400 Shares @ AUD 50 Share Price = AUD 16.00

#### Hong Kong

[1297] - HKD Denominated

[1298] - [USD Denominated](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php#pills-usd)

[1299] - CNH Denominated

[1300] Monthly Trade Value (HKD)1 | Tiered | Fixed

[1301] ≤ 15,000,000 | Tier I - 0.05% of Trade Value | 0.08% of Trade Value

[1302] 15,000,000.01 - 300,000,000 | Tier II - 0.05% of Trade Value

[1303] 300,000,000.01 - 900,000,000 | Tier III - 0.03% of Trade Value

[1304] 900,000,000.01 - 2,000,000,000 | Tier IV - 0.02% of Trade Value

[1305] > 2,000,000,000 | Tier V - 0.015% of Trade Value

[1306] Minimum per order SEHK Stocks | Tier I - HKD 18.00 Tier II - HKD 12.00 Tier III - HKD 8.00 Tier IV - HKD 6.00 Tier V - HKD 4.00 | HKD 18.00

[1307] Minimum per order SEHK Warrants, Structred Products | Tier I - HKD 12.00 Tier II - HKD 10.00 Tier III - HKD 8.00 Tier IV - HKD 6.00 Tier V - HKD 4.00 | HKD 10.00

[1308] IB SmartRoutingSM

[1309] Third Party Fees

[1310] - Exchange Fees

[1311] - Clearing Fees

[1312] - Regulatory Fees

[1313] |

[1314] Regulatory Fees

[1315] Monthly Trade Value (HKD)1 | Tiered | Fixed

[1316] ≤ 15,000,000 | Tier I - 0.05% of Trade Value | 0.08 of Trade Value

[1317] 15,000,000.01 - 300,000,000 | Tier II - 0.05% of Trade Value

[1318] 300,000,000.01 - 900,000,000 | Tier III - 0.03% of Trade Value

[1319] 900,000,000.01 - 2,000,000,000 | Tier IV - 0.02% of Trade Value

[1320] > 2,000,000,000 | Tier V - 0.015% of Trade Value

[1321] Minimum per order | Tier I - USD 2.25 Tier II - USD 1.50 Tier III - USD 1.00 Tier IV - USD 0.75 Tier V - USD 0.50 | USD 2.25

[1322] IB SmartRoutingSM

[1323] Third Party Fees

[1324] - Exchange Fees

[1325] - Clearing Fees

[1326] - Regulatory Fees

[1327] |

[1328] Regulatory Fees

[1329] Monthly Trade Value (HKD)1 | Tiered | Fixed

[1330] ≤ 15,000,000 | Tier I - 0.05% of Trade Value | 0.08% of Trade Value

[1331] 15,000,000.01 - 300,000,000 | Tier II - 0.05% of Trade Value

[1332] 300,000,000.01 - 900,000,000 | Tier III - 0.03% of Trade Value

[1333] 900,000,000.01 - 2,000,000,000 | Tier IV - 0.02% of Trade Value

[1334] > 2,000,000,000 | Tier V - 0.015% of Trade Value

[1335] Minimum per order | Tier I - CNH 15.00 Tier II - CNH 10.00 Tier III - CNH 7.00 Tier IV - CNH 5.00 Tier V - CNH 3.00 | CNH 15.00

[1336] IB SmartRoutingSM

[1337] Third Party Fees

[1338] - Exchange Fees

[1339] - Clearing Fees

[1340] - Regulatory Fees

[1341] |

[1342] Regulatory Fees

###### Hong Kong - Fees

###### Exchange, Clearing and Regulatory Fees

[1343] [Hong Kong Stock Exchange (SEHK)](https://www.interactivebrokers.co.uk/en/accounts/fees/SEHK-StkFees.php?nhf=T) [Shanghai-Hong Kong Stock Connect Northbound Trading Link (SEHK NTL) and Shenzhen-Hong Kong Stock Connect](https://www.interactivebrokers.co.uk/en/accounts/fees/SEHKNTL-Fees.php?nhf=T)

###### Fixed Example:

[1344] 400 Shares @ HKD 70 Share Price = HKD 22.40

[1345] [Tiered Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/asianStockBundlUnbund.php?nhf=T)

#### India

[1346] Monthly Trade Volume | Tiered | Fixed

[1347] All3,4 | N/A | 1 bps

[1348] Minimum per order | N/A | INR 6.00

[1349] Maximum per order | N/A | INR 20.00

[1350] IB SmartRoutingSM | N/A

[1351] Third Party Fees | N/A

[1352] - Exchange Fees

[1353] - Regulatory Fees

###### India - Fees

###### Securities Transaction Tax, Exchange Charges, Statutory Tax and GST, and Regulatory Fees

[1354] [NSE](https://www.interactivebrokers.co.uk/en/accounts/fees/indiaStockExchangeFees.php?nhf=T)

#### Japan

[1355] Monthly Trade Value (JPY)1 | Tiered | Fixed

[1356] ≤ 150,000,000 | Tier I - 0.05% of Trade Value | 0.08% of Trade Value

[1357] 150,000,000.01 - 3,000,000,000 | Tier II - 0.04% of Trade Value

[1358] 3,000,000,000.01 - 9,000,000,000 | Tier III - 0.03% of Trade Value

[1359] 9,000,000,000.01 - 20,000,000,000 | Tier IV - 0.02% of Trade Value

[1360] 20,000,000,000.01 - 100,000,000,000 | Tier V - 0.015% of Trade Value

[1361] > 100,000,000,000 | Tier VI - 0.01% of Trade Value

[1362] Minimum per order | Tier I - JPY 80.00 Tier II - JPY 70.00 Tier III - JPY 60.00 Tier IV - JPY 40.00 Tier V - JPY 30.00 Tier VI - JPY 20.00 | JPY 80.00

[1363] IB SmartRoutingSM

[1364] Third Party Fees

[1365] - Exchange Fees

[1366] - Clearing Fees

[1367] |

[1368] None

###### Japan - Fees

###### Exchange and Clearing Fees

[1369] [JapanNext](https://www.interactivebrokers.co.uk/en/accounts/fees/JapanNext-StkFees.php?nhf=T) [Tokyo Stock Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/TSE-JP-StkFees.php?nhf=T)

###### Fixed Example:

[1370] 100 Shares @ JPY 10,000 Share Price = JPY 800

#### Malaysia

[1371] Monthly Trade Value (MYR)1 | Tiered | Fixed

[1372] ≤ 10,000,000 | Tier I - 0.08% of Trade Value | N/A

[1373] 10,000,000.01 - 200,000,000 | Tier II - 0.06% of Trade Value

[1374] 200,000,000.01 - 500,000,000 | Tier III - 0.05% of Trade Value

[1375] > 500,000,000 | Tier IV - 0.03% of Trade Value

[1376] Minimum per order | Tier I - MYR 12.00 Tier II - MYR 10.00 Tier III - MYR 9.00 Tier IV - MYR 8.00 | N/A

[1377] IB SmartRoutingSM

[1378] Third Party Fees

[1379] - Third Party Pass Through Fees

[1380] |

[1381] None

###### Malaysia - Fees

###### Exchange, Clearing and Regulatory Fees

[1382] [Malaysia Stock Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/MALAYSIA-StkFees.php)

#### Singapore

[1383] - SGD Denominated

[1384] - USD Denominated

[1385] - GBP Denominated

[1386] - HKD Denominated

[1387] - EUR Denominated

[1388] Monthly Trade Value (SGD)1 | Tiered | Fixed

[1389] ≤ 2,500,000 | Tier I - 0.08% of Trade Value | 0.08% of Trade Value

[1390] 2,500,000.01 - 50,000,000 | Tier II - 0.05% of Trade Value

[1391] 50,000,000.01 - 150,000,000 | Tier III - 0.03% of Trade Value

[1392] > 150,000,000 | Tier IV - 0.02% of Trade Value

[1393] Minimum per order | Tier I - SGD 2.50 Tier II - SGD 1.60 Tier III - SGD 1.20 Tier IV - SGD 0.90 | SGD 2.50

[1394] IB SmartRoutingSM

[1395] Third Party Fees

[1396] - Exchange Fees

[1397] |

[1398] None

[1399] Monthly Trade Value (SGD)1 | Tiered | Fixed

[1400] ≤ 2,500,000 | Tier I - 0.08% of Trade Value | 0.08% of Trade Value

[1401] 2,500,000.01 - 50,000,000 | Tier II - 0.05% of Trade Value

[1402] 50,000,000.01 - 150,000,000 | Tier III - 0.03% of Trade Value

[1403] > 150,000,000 | Tier IV - 0.02% of Trade Value

[1404] Minimum per order | Tier I - USD 2.00 Tier II - USD 1.30 Tier III - USD 1.00 Tier IV - USD 0.70 | USD 2.00

[1405] IB SmartRoutingSM

[1406] Third Party Fees

[1407] - Exchange Fees

[1408] |

[1409] None

[1410] Monthly Trade Value (SGD)1 | Tiered | Fixed

[1411] ≤ 2,500,000 | Tier I - 0.08% of Trade Value | 0.08% of Trade Value

[1412] 2,500,000.01 - 50,000,000 | Tier II - 0.05% of Trade Value

[1413] 50,000,000.01 - 150,000,000 | Tier III - 0.03% of Trade Value

[1414] > 150,000,000 | Tier IV - 0.02% of Trade Value

[1415] Minimum per order | Tier I - GBP 1.40 Tier II - GBP 0.90 Tier III - GBP 0.70 Tier IV - GBP 0.50 | GBP 1.40

[1416] IB SmartRoutingSM

[1417] Third Party Fees

[1418] - Exchange Fees

[1419] |

[1420] None

[1421] Monthly Trade Value (SGD)1 | Tiered | Fixed

[1422] ≤ 2,500,000 | Tier I - 0.08% of Trade Value | 0.08% of Trade Value

[1423] 2,500,000.01 - 50,000,000 | Tier II - 0.05% of Trade Value

[1424] 50,000,000.01 - 150,000,000 | Tier III - 0.03% of Trade Value

[1425] > 150,000,000 | Tier IV - 0.02% of Trade Value

[1426] Minimum per order | Tier I - HKD 14.50 Tier II - HKD 9.50 Tier III - HKD 7.00 Tier IV - HKD 6.00 | HKD 14.50

[1427] IB SmartRoutingSM

[1428] Third Party Fees

[1429] - Exchange Fees

[1430] |

[1431] None

[1432] Monthly Trade Value (SGD)1 | Tiered | Fixed

[1433] ≤ 2,500,000 | Tier I - 0.08% of Trade Value | 0.08% of Trade Value

[1434] 2,500,000.01 - 50,000,000 | Tier II - 0.05% of Trade Value

[1435] 50,000,000.01 - 150,000,000 | Tier III - 0.03% of Trade Value

[1436] > 150,000,000 | Tier IV - 0.02% of Trade Value

[1437] Minimum per order | Tier I - EUR 2.00 Tier II - EUR 1.30 Tier III - EUR 1.00 Tier IV - EUR 0.70 | EUR 2.00

[1438] IB SmartRoutingSM

[1439] Third Party Fees

[1440] - Exchange Fees

[1441] |

[1442] None

###### Singapore - Fees

###### Exchange and Clearing Fees

[1443] [Singapore Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/SGX-StkFees.php?nhf=T)

###### Fixed Example:

[1444] 100 Shares @ SGD 50 Share Price = SGD 4.00

#### South Korea

[1445] Monthly Trade Value (KRW)1 | Tiered | Fixed

[1446] ≤ 2,250,000,000 | Tier I - 0.06% of Trade Value | N/A

[1447] 2,250,000,001 - 45,000,000,000 | Tier II - 0.05% of Trade Value

[1448] 45,000,000,001 - 135,000,000,000 | Tier III - 0.04% of Trade Value

[1449] > 135,000,000,000 | Tier IV - 0.03% of Trade Value

[1450] Minimum per order | Tier I - KRW 4000 Tier II - KRW 3400 Tier III - KRW 3000 Tier IV - KRW 2700 | N/A

[1451] IB SmartRoutingSM

[1452] Third Party Fees

[1453] - Third Party Pass Through Fees

[1454] |

[1455] None

###### South Korea - Fees

###### Exchange, Clearing and Regulatory Fees

[1456] [Korea Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/KOREA-StkFees.php) [NXT Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/NXT-StkFees.php)

#### Taiwan

[1457] Monthly Trade Value (TWD)1 | Tiered | Fixed

[1458] ≤ 50,000,000 | Tier I - 0.08% of Trade Value | N/A

[1459] 50,000,000.01 - 1,000,000,000 | Tier II - 0.06% of Trade Value

[1460] 1,000,000,000.01 - 3,000,000,000 | Tier III - 0.05% of Trade Value

[1461] > 3,000,000,000 | Tier IV - 0.03% of Trade Value

[1462] Minimum per order | Tier I - TWD 80.00 Tier II - TWD 60.00 Tier III - TWD 30.00 Tier IV - TWD 30.00 | N/A

[1463] IB SmartRoutingSM

[1464] Third Party Fees

[1465] - Third Party Pass Through Fees

[1466] |

[1467] None

###### Taiwan - Fees

###### Exchange, Clearing and Regulatory Fees

[1468] [Taipei Stock Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/TPEx-StkFees.php) [Taiwan Stock Exchange](https://www.interactivebrokers.co.uk/en/accounts/fees/TAIWAN-StkFees.php?nhf=T)

[1469] Disclosures

[1470] - For more information on how the monthly tiers are calculated, please see the IBKR [Knowledge Base](https://www.ibkrguides.com/kb/article-1197.htm).

[1471] - For all products which are exclusively traded on Cboe Australia IBKR will not monitor and provide clients with notice respecting changes to the underlying instrument throughout its lifecycle, including but not limited to, potential stop loss or strike events. The client has full responsibility for monitoring for changes to any such underlying instruments and for making independent investment decisions in response. In addition, IBKR will not review any documentation relating to any of these products, and it is the responsibility of the client to fully understand the operational impact of these products and their behavior. Clients should obtain their own professional legal or financial advice, if required.

[1472] - Stocks on the NSE are only available to Indian residents.

[1473] - Up to per order value of INR 1,000,000. Portion of order above INR 1,000,000 will be charged 2 bps.

[1474] - Commissions apply to all order types.

[1475] - Value tiers are applied based on monthly cumulative trade volume summed across all stock, warrants and ETF shares. This is calculated once daily, not at the time of the trade. As such, execution reductions will start the next trading day after the threshold has been exceeded. Only shares that are traded while under the Tiered pricing structure will count towards the monthly volume. Share volumes for advisor, institution, and broker accounts are summed across all accounts for the purpose of determining volume breaks. These fees are applied on a marginal basis for a given calendar month.

[1476] - Our Tiered commission schedules (which cover commissions plus external venue fees/rebates) are not intended to be a direct pass-through of exchange and third-party fees and rebates. Costs passed on to clients in IBKR’s Tiered commission schedule may be greater than the costs paid to the relevant exchange or third party by the IBKR entity responsible for execution (Executing Broker), subject to applicable laws. For example, the Executing Broker may pay lower fees than the fees paid by clients to IBKR; likewise, rebates passed on to clients by IBKR may be less than the rebates the Executing Broker receives from the relevant exchange or third party. For example, if the Executing Broker receives higher rebates (or pays lower fees) for exceeding volume thresholds on a particular exchange / third party, it typically will not pass these volume-based incremental rebates/fee discounts directly to clients.

[1477] - Please note that directed API orders cannot use the Tiered fee structure. Smart-routed API orders can use either the Tiered or Fixed structure.

[1478] - Modified orders will be treated as the cancellation and replacement of an existing order with a new order. On certain exchanges, this may have the effect of subjecting modified orders to commission minimums as if they were new orders. For example, if an order for 200 shares is submitted and 100 shares execute, then you modify the order and another 100 shares execute, a commission minimum would be applied to both 100 share orders. Orders that persist overnight will be considered a new order for the purposes of determining order minimums.

[1479] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

[1480] - IBKR may change these rates at any time in its sole discretion. Commission rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker or managed by an advisor may pay additional commissions set by their introducing broker or advisor. Clients should contact their introducing broker or advisor about the rates that will apply to their account.

[1481] * Lower investment costs will increase your overall return on investment, but lower costs do not guarantee that your investment will be profitable.

# Part 11. Commissions Spot Currencies | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/pricing/commissions-spot-currencies.php
- Text taken from: the page's `main` element
- Paragraphs 1482–1502

## Commissions Spot Currencies

(Image: https://www.interactivebrokers.co.uk/images/dam/commissions/commissions-overview-hero-bg.jpg)

[1482] COMMISSIONS

### Spot Currencies

[1483] Transparent low commissions with no mark-ups on quotes, tight spreads as narrow as 1/10 PIP, and deep liquidity from 17 of the world's largest FX dealers.

[1484] Our tight spreads and substantial liquidity are a result of combining quotation streams from 17 of the world's largest foreign exchange dealers which constitute more than 60%1 of the market share in the global interbank market. This results in displayed quotes as small as 0.1 PIP. IBKR passes through the prices that it receives and charges a separate low commission. We do this in the interest of providing a transparent pricing structure instead of marking up our quotes and charging nothing in commissions as is the practice with many currency brokers. Tiers are based on the combined Monthly Trade Value of Currency CFD and Spot Currency trades.

[1485] Monthly Trade Value (USD)2 | Tiered

[1486] ≤ 1,000,000,000 | 0.20 basis point 3 * Trade Value 4

[1487] 1,000,000,000.01 - 2,000,000,000 | 0.15 basis point 3 * Trade Value 4

[1488] 2,000,000,000.01 - 5,000,000,000 | 0.10 basis point 3 * Trade Value 4

[1489] > 5,000,000,000 | 0.08 basis point 3 * Trade Value 4

[1490] Minimum per order 2 | Tier I - USD 2.00 Tier II - USD 1.50 Tier III - USD 1.25 Tier IV - USD 1.00

[1491] Disclosures

[1492] - Source: Euromoney FX survey [FX Poll](https://www.euromoney.com/article/b18bzd2g51lqkn/fx-survey-2018-overall-results) 2018: The Euromoney FX survey is the largest global poll of foreign exchange service providers.

[1493] - Or USD currency equivalent

[1494] - 1 basis point=0.0001.

[1495] - Commissions for spot currency trades are calculated off the trade value and then converted and charged to the base currency of the account.

[1496] - Commissions apply to all order types.

[1497] - All exchange and regulatory fees included.

[1498] - Our Tiered commission schedules (which cover commissions plus external venue fees/rebates) are not intended to be a direct pass-through of exchange and third-party fees and rebates. Costs passed on to clients in IBKR’s Tiered commission schedule may be greater than the costs paid to the relevant exchange or third party by the IBKR entity responsible for execution (Executing Broker), subject to applicable laws. For example, the Executing Broker may pay lower fees than the fees paid by clients to IBKR; likewise, rebates passed on to clients by IBKR may be less than the rebates the Executing Broker receives from the relevant exchange or third party. For example, if the Executing Broker receives higher rebates (or pays lower fees) for exceeding volume thresholds on a particular exchange / third party, it typically will not pass these volume-based incremental rebates/fee discounts directly to clients.

[1499] - Modified orders will be treated as the cancellation and replacement of an existing order with a new order. On certain exchanges, this may have the effect of subjecting modified orders to commission minimums as if they were new orders. For example, if an order for 200 shares is submitted and 100 shares execute, then you modify the order and another 100 shares execute, a commission minimum would be applied to both 100 share orders. Orders that persist overnight will be considered a new order for the purposes of determining order minimums.

[1500] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

[1501] - For currency trades executed under the auto currency conversion service, IB will typically add or subtract (at its discretion) 0.03% to the exchange rate that would otherwise apply. Please note that IB does not separately charge a commission on these auto-conversion trades.

[1502] - IBKR may change these rates at any time in its sole discretion. Commission rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker or managed by an advisor may pay additional commissions set by their introducing broker or advisor. Clients should contact their introducing broker or advisor about the rates that will apply to their account.

# Part 12. Other Fees | Interactive Brokers U.K. LimitedCorporate Actions & Dividend ProcessingTradingWithdrawals & Physical DepositsSecurity Transfer FeesPrime BrokerageStock LoanExposure Fee for High Risk AccountsAccount Maintenance and Reporting FeesPass-Through Custody & Maintenance Fees

- URL: https://www.interactivebrokers.co.uk/en/pricing/other-fees.php
- Text taken from: the page's `main` element
- Paragraphs 1503–1913

## Other Fees

[1503] [ Corporate Actions & Dividend Processing ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#universal-corporate) [ Trading ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#trading-related-fees) [ Withdrawals & Physical Deposits ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#cash-movement) [ Security Transfer Fees ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#security-transfer-fees) [ Prime Brokerage ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#universal-prime-broker) [ Stock Loan ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#stock-loan) [ Exposure Fee for High Risk Accounts ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#universal-exposure) [ Account Maintenance and Reporting Fees ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#acct-maintenance) [ Pass-Through Custody & Maintenance Fees ](https://www.interactivebrokers.co.uk/en/pricing/other-fees.php#custody-fees)

### Corporate Actions & Dividend Processing

[1504] The following represents fees charged by IBKR for the processing of Corporate Actions affecting securities in your portfolio.

[1505] Universal

[1506] Type | Fees

[1507] Requests to exercise Dissenter or Appraisal Rights | USD 500 + external costs

[1508] Hong Kong Stock Tenders for Cash | 0.1% Stamp Duty

[1509] AU Corporate Actions (Tenders, Share Purchase Plan, Warrant, etc) | Free (First Submission)1,2

[1510] AU Proxy Vote Submission | AUD 333

[1511] Physical Attendance - AU Proxy Vote | AUD 5005

[1512] KR Proxy Vote Submission | USD 15

[1513] Physical Attendance - KR Proxy Vote | USD 50

[1514] UAE Proxy Vote Submission | USD 10

[1515] SG Proxy Vote Submission | SGD 50

[1516] Physical Attendance - SG Proxy Vote | SGD 125

[1517] All Other (Mandatory, Voluntary, With Options, etc) | Free

[1518] Europe Middle East Africa (EMEA)

[1519] Withholding Tax Voucher Request for Dividends Paid On: | Fees

[1520] Austrian stocks | EUR 0 per line4

[1521] Belgian stocks | EUR 0 per line4

[1522] Danish stocks | DKK 0 per line4

[1523] Finnish stocks | EUR 15 per line

[1524] German stocks "Einzelsteuerbescheinigung" | EUR 30 per line4

[1525] Norwegian stocks | NOK 0 per line4

[1526] Swedish stocks | SEK 0 per line4

[1527] Swiss stocks | CHF 0 per line4

[1528] United Kingdom stocks | GBP 0 per line4

[1529] Withholding Tax Reclaim Request for Dividends Paid On: | Fees

[1530] French stocks "Form 5000/5001" | EUR 125 per line

[1531] Spanish stocks | EUR 50 per line

[1532] Notes:

[1533] - IBKR imposes a submission deadline for corporate actions, after which we do not guarantee to accept your request. If we do accept your request after the submission deadline has passed, you will be charged a fee of AUD 100 for each such request, regardless of the outcome of the corporate action. As with all corporate actions, the issuer has the sole discretion to accept, reduce or reject your request. Please [click here](https://www.interactivebrokers.co.uk/en/trading/delivery-exercise-actions.php) to view the submission deadlines and other relevant information.

[1534] - First submission is free of charge. Any subsequent submissions / amendments / cancellation for AU corporate action which will incur a nonrefundable fee of 100 AUD per submission. Please also note that most AU corporate action events are non-revocable and cannot be canceled.

[1535] - Please provide your instructions at least 4 business days prior to the meeting for IBKR Australia and our agent to have sufficient time for processing. [Click here](https://www.interactivebrokers.co.uk/en/trading/delivery-exercise-actions.php) for more information.

[1536] - Only Tax Voucher requests made via the Client Portal will be processed. Any ticket requests submitted to client services for Tax Vouchers are not accepted.

[1537] - Please provide your instruction for Physical Attendance (AU Proxy votes) at least 6 business days prior to the meeting for IBKR Australia and our agents to process the request.

### Trading Related Fees (non commission related)

#### Exercise and Assignment 1

[1538] Universal

[1539] Product | Transaction Fees

[1540] Stock Options | No fees

[1541] Non-US Index Options | Charged standard option commissions on exercise or assignment. No charges on lapsed/expired contracts.

[1542] Futures / Futures Options | Charged the standard futures or futures options commission at expiration of the contract.

[1543] United States

[1544] Product | Transaction Fees

[1545] Stock Options 2

[1546] SEC Transaction Fee: USD 0.00 * Value of Aggregate Sales

[1547] FINRA Trading Activity Fee: USD 0.000166 * Quantity Sold3

[1548] US Index Options | No fees

[1549] Futures / Futures Options | Charged the standard futures or futures options commission at expiration of the contract.

[1550] Notes:

[1551] - IBKR does not charge an option exercise or assignment fee. Certain transactions are subject to the standard commissions for the applicable product.

[1552] - The transaction fees listed represent allocations of costs charged to IBKR by third-parties. IBKR does not assess a separate option exercise/assignment fee.

[1553] - Please note that the stated Consolidated Audit Trail ("CAT") fee will be charged for all executions of shares on Eligible Securities, including instances in which a third-party broker is used for execution and such third-party broker does not pass along the CAT fee to IBKR.

#### Cancel/Modify Orders

[1554] United States

[1555] Asset/Order Origin | Routing Venue | Fee per Order 1 | Execution Credit 2

[1556] API/CTCI Smart | N/A | None | N/A

[1557] TWS Directed and Smart | All | None | N/A

[1558] API/CTCI Directed | All | USD 0.01 | USD 0.25 per API/CTCI Directed execution

[1559] Orders with a time in force that specifies an expiration time, such as GTC, will be assessed cancel fees according to the above schedule.

[1560] [Click here](https://www.interactivebrokers.co.uk/en/accounts/fees/cancelModifyExamples.php) for cancel/modify fee examples.

[1561] Europe Middle East Africa (EMEA)

[1562] Asset/Order Origin | Routing Venue | Fee per Order 1 | Execution Credit 2

[1563] Direct Routed Order | TGATE | EUR 0.50 | EUR 2.50 per TRADEGATE execution in the same product on the same day

[1564] Notes:

[1565] - Unless otherwise specified, the per-order fee applies to both order cancellations and modifications.

[1566] - Execution credits are applied against cancel or modify fees for the day. Execution credits cannot exceed cancel/modify fees.

#### Cancel/Modify Futures/Options Orders

[1567] Europe Middle East Africa (EMEA)

[1568] Asset/Order Origin | Routing Venue | Fee per Order 1 | Execution Credit 2 3

[1569] TWS | DTB, SOFFEX | None | N/A

[1570] API/CTCI | DTB, SOFFEX | EUR 0.25 | EUR 2.50 per Eurex execution in the same product on the same day.

[1571] Orders with a time in force that specifies an expiration time, such as GTC, will be assessed cancel fees according to the above schedule.

[1572] [Click here](https://www.interactivebrokers.co.uk/en/accounts/fees/cancelModifyExamples.php) for more cancel/modify fee examples.

[1573] Notes:

[1574] - Unless otherwise specified, the per-order fee applies to both order cancellations and modifications.

[1575] - Execution credits are applied against cancel or modify fees for the day. Execution credits cannot exceed cancel/modify fees.

[1576] - For options, credit is the lesser of (1/3 of commissions paid on those contracts that count towards credit) and (Execution Credit).

#### Trade Bust/Adjustments

[1577] If an exchange or other market center charges Interactive Brokers a trade bust, trade cancel fee or trade adjust fee because of an order placed by an IBKR customer, or because of a customer bust or adjust request, the customer is fully responsible for the fee and the fee will be deducted from the customer's account.

[1578] In addition to fees charged by exchanges (and in cases where exchanges do not charge a fee), IBKR will charge the following fees for requests to have trades busted:

[1579] - First bust request in calendar month will be processed without a fee.

[1580] - USD 100 for any subsequent bust requests in same calendar month.

[1581] The above fees are subject to change.

[1582] For more information about IBKR’s trade bust request policies, please see [IBKR's Bust Policy and Procedures](https://www.interactivebrokers.co.uk/en/support/customer-service.php?p=bust)

[1583] United States

[1584] Exchange | Fees | Additional Info

[1585] CME Group (ECBOT, Globex, NYMEX) | USD 1,000.00 | When GCC 1 busts a trade, the party responsible for entering the order into the electronic trading system that gave rise to the trade bust/adjustment shall pay an administrative fee to the Exchange in the amount of USD 1,000 for each occurrence. If a non-member customer responsible for entering an order that results in a trade bust fails to pay the fee in accordance with this section, the clearing member carrying the customer's account shall be responsible for payment of the fee. For additional information click the following links: [CME Group Rulebooks](http://www.cmegroup.com/rulebook/CME/), [Rule 588](http://www.cmegroup.com/rulebook/CME/I/5/5.pdf), [Rule 622](http://www.cmegroup.com/rulebook/CME/I/6/6.pdf).

[1586] NASDAQ | USD 250.00 | If an appeal is requested on a ruling that was previously made and that appeal upholds the original decision, Nasdaq will assess a fine for the appeal. Additional information regarding this policy can be found on this [page](http://www.nasdaqtrader.com/Trader.aspx?id=ClearlyErroneous). Clearly Erroneous Rule changes effective October 5, 2009, can be found [here](http://www.nasdaqtrader.com/TraderNews.aspx?id=ERA2009-19). For a list of fees, [click here](http://www.nasdaqtrader.com/Trader.aspx?id=PriceListTrading2#cc).

[1587] Germany and Sweden

[1588] Exchange | Fees | Additional Info

[1589] EUREX | EUR 500.00 | N/A

[1590] EUR SFB | SEK 700.00 | N/A

[1591] Hong Kong

[1592] Exchange | Fees | Additional Info

[1593] HKFE | HKD 3000.00 | N/A

[1594] Notes:

[1595] - GCC is the group at the CME that is responsible for reviewing ECBOT, Globex, and NYMEX executions.

#### Telephone orders closing positions

[1596] America

[1597] Currency | Telephone Orders

[1598] USD | USD 30.00 per order

[1599] CAD | CAD 40.00 per order

[1600] MXN | MXN 550.00

[1601] Europe Middle East Africa (EMEA)

[1602] Currency | Telephone Orders

[1603] CHF | CHF 30.00 per order

[1604] DKK | DKK 200.00 per order

[1605] EUR | EUR 30.00 per order

[1606] GBP | GBP 25.00 per order

[1607] NOK | NOK 250.00

[1608] PLN | PLN 110.00 per order

[1609] SEK | SEK 250.00 per order

[1610] Asia-Pacific

[1611] Currency | Telephone Orders

[1612] AUD | AUD 40.00 per order

[1613] HKD | HKD 230.00 per order

[1614] INR 1 | INR 2,000.00

[1615] JPY | JPY 3,000.00 per order (For IB-JP customers: JPY 3,300 incl. tax)

[1616] KRW | KRW 35,000.00 per order

[1617] NZD | NZD 40.00

[1618] SGD | SGD 40.00 per order

[1619] Notes:

[1620] - Telephone orders are only allowed for closing orders, and the stated fee is in addition to all regular commission fees. Fees will be waived in the case of IBKR technology problems.

[1621] - Demat charges of INR 4.5 per stock, irrespective of quantity, are applicable in the following cases:

[1622] - Sale of shares.

[1623] - Transfer from client beneficiary account to personal demat account and vice versa.

[1624] - Transfer from personal demat account to demat account held with another broker.

### Withdrawals & Physical Deposits

#### Withdrawals

[1625] IBKR allows two free withdrawal requests per calendar month. After the second withdrawal (of any kind), IBKR will charge the fees listed below for any subsequent withdrawal.

[1626] Note: Withdrawal request time is not based on local time but on EST time zone (New York time).

[1627] America

[1628] Currency | Bank Wire/Transfer | Checks | BACS/GIRO/ACH/EFT/SEPA

[1629] USD | 10.00 | 4.00 | 1.00

[1630] CAD | 12.00 | N/A | 2.00

[1631] MXN | 100.00 | N/A | N/A

[1632] Europe Middle East Africa (EMEA)

[1633] Currency | Bank Transfer | Checks | BACS/GIRO/ACH/EFT/SEPA

[1634] AED | 18.00 | N/A | N/A

[1635] CHF | 10.00 | N/A | N/A

[1636] CZK | 300 | N/A | N/A

[1637] DKK | 30.00 | N/A | N/A

[1638] EUR | 8.00 | N/A | 1.00

[1639] GBP | 7.00 | N/A | 1.00

[1640] HUF | 6,000.00 | N/A | N/A

[1641] ILS | 30.00 | N/A | N/A

[1642] NOK | 50.00 | N/A | N/A

[1643] PLN | 40.00 | N/A | N/A

[1644] RUB | 330.00 | N/A | N/A

[1645] SEK | 50.00 | N/A | N/A

[1646] TRY | 120.00 | N/A | N/A

[1647] ZAR | 200.00 | N/A | N/A

[1648] Asia-Pacific

[1649] Currency | Bank Transfer/Electronic Funds Transfer | Checks | BACS/GIRO/ACH/EFT/SEPA

[1650] AUD | 15.00 | N/A | N/A

[1651] CNH | 60.00 | N/A | 7.00

[1652] HKD | 95.00 | N/A | 8.00

[1653] JPY | 1,600.00 (For IB-JP customers: 1,760) incl. tax) | N/A | N/A

[1654] NZD | 15.00 | N/A | 1.00

[1655] SGD | 15.00 | N/A | 1.00

[1656] Notes:

[1657] - IBKR withdrawal fees do not cover third-party fees. The account holder will be solely responsible for any fees assessed by a beneficiary or correspondent bank. In addition, processing fees charged by your bank or its correspondent bank, which are not included in IBKR withdrawal fees, may be deducted from bank transfer proceeds.

#### Deposits - Mexico Only

[1658] Fees are determined on a monthly basis. The first deposit of each month is free. Subsequent deposits will be charged a portion of the third-party fees that are charged to IBKR, as follows:

[1659] Mexico

[1660] Base Currency | Bank Transer

[1661] MXN | 100.00

#### Returned Check Fee

[1662] United States

[1663] Currency | Returned Check Fee

[1664] USD | USD 25.00

[1665] Hong Kong

[1666] Currency | Returned Check Fee

[1667] HKD | HKD 50.00

#### Pay Cash on Counter at Bank1

[1668] Notes:

[1669] - Please be aware that it is against Interactive Brokers policy to accept physical currency (cash) deposits. Please make all deposits to your IBKR account by bank transfer, check, direct bank transfer (ACH), or via one of the other methods described in the [Funding Reference](https://www.interactivebrokers.co.uk/en/?f=funding) page. Should Interactive Broker's bank not block a direct deposit of physical currency a special handling fee of 1% of the deposit amount (minimum USD 50 fee) will be charged to the account upon receipt.

#### Depository/Trading Currency Changes

[1670] Action | Fee

[1671] Each request to change the trading currency or depository location of a multi-listed security held in your account. | USD 10.00

### Security Transfer Fees

#### ADR / GDR (American or Global Depository Receipt) and CDI (Australian CHESS Depositary Interests) Fees

[1672] Various Central Securities Depositories such as the Depository Trust Company (DTC), Euroclear or Clearstream collect custody fees on behalf of ADR/GDR/CDI agents for DRs which do not pay periodic dividends. The fees are deducted by the applicable depository in standard billing and will be passed to accounts which held the ADR/GDR/CDI on the record date.

[1673] For additional information on the fee IBKR recommends that you consult the ADR/GDR/CDI prospectus.

[1674] Type | Fee

[1675] ADR/GDR/CDI Fee | Pass through fee of 0.05 per share.

[1676] Voluntary Conversion | USD 500

[1677] Voluntary Conversion Tied to Program Termination:

[1678] Up to delisting date One to 30 days following delisting 30+ days following delisting | USD 500 USD 0 USD 500

#### DTC Position Transfers

[1679] Universal

[1680] Transfer Method | Type | Fee

[1681] ACATS | Deposit or Withdrawal | None1

[1682] DWAC | Deposit or Withdrawal | USD 100 per settled transaction

[1683] DRS | Deposit | Starting at USD 25 per settled transaction2; USD 100 per rejected transaction3

[1684] DRS | Withdrawal | USD 5 per settled transaction; no fee for rejected transaction

[1685] Canadian DRS | Deposit or Withdrawal | The exact settlement or rejection fee charged by the agent plus CAD 30 per transaction4

[1686] Notes:

[1687] - While IBKR does not charge for incoming or outgoing ACATS transfers, customers should consult with their sending or receiving firm to determine if there will be any applicable fees for the transfers.

[1688] - DRS deposit fees above USD 25 represent a higher fee from select transfer agents that are passed through IBKR to the client.

[1689] - Settlement is dependent upon successful DTC processing and Transfer Agent acceptance of shares.

[1690] - CAD 300 minimum required to cover potential rejection fees.

#### United States and Canada Northbound/Southbound Fees

[1691] Transfer Method | Fee

[1692] Northbound Transfer | USD 10.00 per ISIN

[1693] Southbound Transfer | USD 10.00 per ISIN

#### Hong Kong Physical Certificate Deposit

[1694] Hong Kong1,2,3,4

[1695] Certificate size | Processing Fee

[1696] HKD 500,000 or above (Full Service) | Free

[1697] Less than HKD 500,000 (Full Service) | HKD 300.00/first stock certificate per day HKD 100.00/each additional stock per day

[1698] Less than HKD 500,000 (Self Service) | HKD 200.00/first stock certificate per day HKD 20.00/each additional stock per day

[1699] Notes:

[1700] - In addition to the above, there is also a fee of HKD 5 stamp tax per transfer form. Cash cannot be accepted. Please prepare a cheque for HKD 5 per transfer form payable to "The Stock Exchange of Hong Kong Limited".

[1701] - Please visit [KB4077](https://ibkr.info/node/4077) for details.

[1702] - Additional fees may be imposed for submitting large volumes that are time consuming to process, please contact Client Services via a [web ticket](https://www.interactivebrokers.com/sso/resolver?action=NEW_TICKET) for more information.

[1703] - A rejection fee of HKD 1,000 will be charged for any transaction rejected by the share registry.

#### Singapore Central Depository Position Transfers

[1704] Singapore

[1705] Transfer Type | Processing Fee

[1706] Inbound position transfer | SGD 10.90 (inclusive of GST) per transfer counter

[1707] Outbound position transfer | SGD 10.90 (inclusive of GST) per transfer counter

#### Asset Transfer (Out)1

[1708] Asia-Pacific

[1709] Currency | Asset Transfer (Out)

[1710] AUD | AUD 50.00 minimum2

[1711] HKD | HKD 400.00

[1712] JPY | JPY 4,000.00 (For IB-JP customers: 4,400.00 incl. tax)

[1713] SGD | SGD 50.00

[1714] Notes:

[1715] - When transferring Asian positions from your IBKR account, there is a charge of 50.00 USD for each request or the amount listed in the above table.

[1716] - For transfers with total asset value under AUD 10,000, fee is AUD 10 per asset, otherwise AUD 5 per asset, both with minimum of AUD 50 per request.

### Prime Brokerage

#### Take-up/Trade Away fees

[1717] IBKR Prime Services allows clients to execute with their away broker(s) for settlement and custody through IBKR. To qualify for Portfolio Margin, your account balance must exceed USD 6.0 million at all times. To qualify for Margin or Cash, your account balance must exceed USD 1.0 million at all times.

[1718] Please note that if your Prime and Portfolio Margin account falls below USD 6.0 million in account equity, no margin increasing trades will be allowed in the account. In addition, only closing or margin-reducing trades will be permitted until the account meets its minimum equity requirements.

[1719] The following fees apply:

##### Executing Broker Setup Fee

[1720] Each executing broker setup carries a USD 100 processing fee.

##### Trade Break Fee

[1721] A USD 100 fee per day that there are trade breaks (where client or broker reporting is either missing or not matching).

[1722] United States - Stocks 1,2,4,5

[1723] Volume (per month) | Commission per Share

[1724] US Stocks, ETFs, ETPs and Warrants | Minimum per Trade | Maximum per Trade

[1725] 0 - 20,000,000 Shares | USD 0.0015 | USD 0.35 | 1.0% of trade value

[1726] 20,000,001 - 100,000,000 Shares | USD 0.001 | USD 0.35 | 1.0% of trade value

[1727] > 100,000,000 Shares | USD 0.0005 | USD 0.35 | 1.0% of trade value

[1728] United States - Options

[1729] Volume (per month) | Commission per Contract

[1730] Commissions | Minimum per Trade

[1731] 0 - 100,000 Monthly Contracts | USD 0.25 per contract | USD 1.00

[1732] > 100,000 Monthly Contracts | USD 0.15 per contract | USD 1.00

[1733] - External clearing fees + regulatory fees are USD 0.075/contract.

[1734] United States - Corporate Bonds 8

[1735] Commissions | Minimum per Trade | Maximum per Trade

[1736] First USD 10,000 in Face Value | 0.1% * Face Value (10 bps) | USD 1.00 per Order | The smaller of USD 250 or 1.0% of Trade Value

[1737] Additional Face Value > USD 10,000 | 0.025% * Face Value (2.5 bps) | None | The smaller of USD 250 or 1.0% of Trade Value

[1738] United States - Municipal Bonds 8

[1739] Commissions | Minimum per Trade | Maximum per Trade

[1740] First USD 10,000 in Face Value | 0.05% * Face Value (5 bps) | USD 1.00 | The smaller of USD 125 or 1% of Trade Value

[1741] Additional Face Value > USD 10,000 | 0.0125% * Face Value (1.25 bps) | None | The smaller of USD 125 or 1% of Trade Value

[1742] United States - Futures 4,6,7

[1743] Volume (per month) | USD | EUR | GBP | CAD | CHF | HKD | AUD | SEK | SGD | JPY | CNH

[1744] 0 - 20,000 Contracts | 0.45 | 0.40 | 0.30 | 0.45 | 0.55 | 4.00 | 0.55 | 3.75 | 0.65 | 45.00 | 3.00

[1745] > 20,000 Contracts | 0.25 | 0.20 | 0.15 | 0.25 | 0.30 | 2.00 | 0.30 | 2.00 | 0.35 | 25.00 | 2.00

[1746] - Interactive Brokers does not accept away executions in Bitcoin futures, however they can be traded through Interactive Brokers directly.

[1747] - Unsupported exchanges: CFE, and IPE.

[1748] - ICEUS FUT only.

[1749] United States - Globex FX E-mini and E-micro Products 7

[1750] E-mini FX Futures | E-micro FX Futures

[1751] Volume (per month) | USD | USD

[1752] 0 - 20,000 Contracts | 0.30 | 0.08

[1753] > 20,000 Contracts | 0.15 | 0.05

[1754] Canada - Stocks 1,2,4

[1755] Volume (per month) | Commission per Share

[1756] Canada Stocks, ETFs, and Warrants | Minimum per Trade | Maximum per Trade

[1757] 0 - 20,000,000 Shares | CAD 0.004 | CAD 1.00 | 0.5% of trade value

[1758] 20,000,001 - 100,000,000 Shares | CAD 0.003 | CAD 1.00 | 0.5% of trade value

[1759] > 100,000,000 Shares | CAD 0.003 | CAD 1.00 | 0.5% of trade value

[1760] - Canadian stocks are only supported for settlement in their exchange denominated currency.

[1761] Hong Kong - Stocks 3,4

[1762] Monthly Trade Value (HKD) 5 | Fee per Trade Value | Minimum per Trade

[1763] 0 - 900,000,000 | 0.030% | HKD 8.00

[1764] 900,000,001 – 2,000,000,000 | 0.020% | HKD 6.00

[1765] > 2,000,000,000 | 0.015% | HKD 4.00

[1766] - External clearing fee of 0.2 bps of trade value, with a minimum of HKD 2 and maximum of HKD 100 per trade. In addition, a HKD 1.50 per Trade fee will be passed through which represents CCASS fees.

[1767] Europe Middle East Africa (EMEA) - Stocks 3,4

[1768] Monthly Trade Value (EUR) | Fee per Trade Value | EUR-Denominated Products

[1769] Minimum per Trade | Maximum per Trade

[1770] 0 - 500,000,000 | 0.020% | EUR 1.25 | EUR 29.00

[1771] > 500,000,000 | 0.015% | EUR 1.25 | EUR 29.00

[1772] - Supported Euroclear countries are Belgium, France, Netherlands and Portugal. No Clearstream.

[1773] - Settlement is only supported in the product's "local" currency.

[1774] Europe Middle East Africa (EMEA) - Bond 8

[1775] Commissions | Minimum per Trade | Maximum per Trade

[1776] Trade Value > 0 | 0.015% * Trade Value (1.5 bps) | EUR 2.00 | None

[1777] - Euroclear only, no Clearstream.

[1778] - Settlement is only supported in the product's "local" currency.

[1779] Sweden - Stocks 3,4

[1780] Monthly Trade Value (SEK) | Fee per Trade Value | SEK-Denominated Products

[1781] Minimum per Trade | Maximum per Trade

[1782] 0 - 500,000,000 | 0.020% | SEK 10 | N/A

[1783] > 500,000,000 | 0.015% | SEK 10 | N/A

[1784] - Settlement is only supported in the product's "local" currency.

[1785] Switzerland - Stocks 3,4

[1786] Monthly Trade Value (CHF) | Fee per Trade Value | CHF-Denominated Products

[1787] Minimum per Trade | Maximum per Trade

[1788] 0 - 500,000,000 | 0.020% | CHF 1.50 | CHF 49.00

[1789] > 500,000,000 | 0.015% | CHF 1.50 | CHF 49.00

[1790] - Settlement is only supported in the product's "local" currency.

[1791] United Kingdom - Stocks 3,4

[1792] Monthly Trade Value (GBP) | Fee per Trade Value | GBP-Denominated Products

[1793] Minimum per Trade | Maximum per Trade

[1794] 0 - 40,000,000 | 0.050% | GBP 1.00 | N/A

[1795] 40,000,001 – 80,000,000 | 0.030% | GBP 1.00 | N/A

[1796] 80,000,001 – 400,000,000 | 0.020% | GBP 1.00 | N/A

[1797] > 400,000,000 | 0.015% | GBP 1.00 | N/A

[1798] VOLUME (Per Month) | Fee per Share | USD-Denominated Products

[1799] Minimum per Trade | Maximum per Trade

[1800] 0 - 20,000,000 shares | USD 0.0015 | USD 0.35 | 1% of trade value

[1801] 20,000,001 - 100,000,000 shares | USD 0.001 | USD 0.35 | 1% of trade value

[1802] > 100,000,000 shares | USD 0.0005 | USD 0.35 | 1% of trade value

[1803] Monthly Trade Value (EUR) | Fee per Trade Value | EUR-Denominated Products

[1804] Minimum per Trade | Maximum per Trade

[1805] 0 - 500,000,000 | 0.020% | EUR 1.25 | EUR 29 per order

[1806] > 500,000,000 | 0.015% | EUR 1.25 | EUR 29 per order

[1807] - Settlement is only supported in the product's "local" currency.

[1808] - LSEIOB1 stocks are not supported.

[1809] Notes:

[1810] - Volume tiers are applied based on monthly cumulative prime brokerage trade volume summed across all US and Canadian stock and ETF shares at the time of the trade.

[1811] - Trades where the commission cap is applied do not count towards the monthly volume tiers.

[1812] - Value tiers are applied based on monthly cumulative prime brokerage trade volume summed across all stock, warrants and ETF shares. This is calculated once daily, not at the time of the trade. As such, execution reductions will start the next trading day after the threshold has been exceeded.

[1813] - Share or contract volumes for advisor, institution, and broker accounts are summed across all accounts for the purpose of determining volume breaks. These fees are applied on a marginal basis for a given calendar month.

[1814] - Certain restrictions apply to Prime activity for US Microcap stocks. For more details see the IBKR [Knowledge Base](https://www.ibkrguides.com/kb/article-2892.htm).

[1815] - Volume tiers are applied based on monthly cumulative prime brokerage trade volume summed across all futures and futures options contracts, regardless of the exchange on which they trade, at the time of the trade.

[1816] - Commissions for US FUT and FOP are per contract. In addition to the commission charge, applicable Exchange Fees and Regulatory Fees will apply.

[1817] - Baby or fractional bonds are not supported.

### Stock Loan

#### Pre-Borrows

###### Universal

[1818] For information on our Pre-borrow program, please click [here](https://www.interactivebrokers.com/en/software/tws/usersguidebook/specializedorderentry/about_pre-borrows.htm).

[1819] Product | Fees

[1820] Stock | USD 20.00 Ticket Fee

### Exposure Fee for High Risk Margin Accounts

[1821] For information on this fee, please click [here](https://www.interactivebrokers.co.uk/en/trading/margin-requirements.php#universal-exposure).

### Account Maintenance and/or Reporting Fees

#### LEI

[1822] For customers subject to the European Markets and Infrastructure Regulations (EMIR) or markets in Financial Instruments Regulation (MiFIR), should you request that IBKR apply for a Legal Entity Identifier (LEI) on your behalf, your account will be assessed a one-time fee for the application as well as an annual maintenance fee assessed on or shortly after the yearly anniversary date of your LEI application. The costs are reflected below.

[1823] Type | Fee

[1824] Application Fee | USD 60 1, 2

[1825] Renewal Fee | USD 40 1, 2

[1826] For more information on EMIR and the LEI, please refer to [https://guides.interactivebrokers.com/am/Default.htm#am/manageaccount/emirandleiinformation.htm ](https://guides.interactivebrokers.com/am/Default.htm#am/manageaccount/emirandleiinformation.htm)

[1827] For more information on MIFIR and the LEI, please refer to [http://ibkb.interactivebrokers.com/article/2974](http://ibkb.interactivebrokers.com/article/2974)

[1828] Notes:

[1829] - Charged in the base currency of the account.

[1830] - The above fee includes a USD 11 surcharge paid to the Global Entity Identifier Foundation (GLEIF).

#### Archived Statements

[1831] America

[1832] Currency | Archived Statements1

[1833] USD | USD 25.00/first statement, USD 5.00/each additional statement.

[1834] CAD | CAD 25.00/first statement, CAD 5.00/each additional statement.

[1835] MXN | MXN 300.00/first statement, MXN 60.00/each additional statement.

[1836] Europe Middle East Africa (EMEA)

[1837] Currency | Archived Statements1

[1838] CHF | CHF 25.00/first statement, CHF 5.00/each additional statement.

[1839] EUR | EUR 20.00/first statement, EUR 5.00/each additional statement.

[1840] GBP | GBP 15.00/first statement, GBP 3.00/each additional statement.

[1841] SEK | SEK 165.00/first statement, SEK 35.00/each additional statement.

[1842] Asia-Pacific

[1843] Currency | Archived Statements1

[1844] AUD | AUD 25.00/first statement, AUD 5.00/each additional statement.

[1845] HKD | HKD 200.00/first statement, HKD 40.00/each additional statement.

[1846] JPY | JPY 2,200.00/first statement (For IB-JP customers: JPY 2,420 / first statement) JPY 450.00 each additional statement. (For IB-JP customers: JPY 495.00 incl. tax for each additional statement)

[1847] SGD | SGD 25.00/first statement, SGD 5.00/each additional statement.

[1848] Notes:

[1849] - A processing fee of EUR 30.00 per request is charged for any Withholding Tax Voucher request for dividends paid on German stocks.

[1850] - A processing fee of EUR 50.00 per request is charged for any Withholding Tax Voucher requests for dividends paid on French stocks.

[1851] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

[1852] - The prior 7 years of statements are available. For additional information on availability of Daily and Monthly statements [click here](https://www.interactivebrokers.co.uk/en/accounts/statementArchive.php).

### Pass-Through Custody & Maintenance Fees

[1853] Brazil

[1854] Exchange | Fee Type | Product Group | Rate

[1855] B3 Stock Exchange | Maintenance Fee | BRL denominated stocks | [B3 Maintenance Fee](https://www.b3.com.br/en_us/products-and-services/fee-schedules/central-depositary-services/custody-services-fees/)

[1856] B3 Stock Exchange | Custody Fee (Retail Investors) 3 | BRL denominated stocks | USD 5.00

[1857] B3 Stock Exchange | Custody Fee (Institutional Investors) 4 | BRL denominated stocks | USD 100.00

[1858] Exchange | Fee Type | BRL Denominated Stocks

[1859] Notional of Trade Monthly (BRL) | % Flat Monthly Fee

[1860] B3 Stock Exchange | Volume Fee (Institutional Investors) | 0 - 500,000,000 | 0.0012%

[1861] 500,000,000.01 - 1,000,000,000 | 0.0010%

[1862] 1,000,000,000.01 - 2,000,000,000 | 0.0008%

[1863] 2,000,000,000.01 - 3,000,000,000 | 0.0006%

[1864] 3,000,000,000.01 - 5,000,000,000 | 0.0006%

[1865] 5,000,000,000 + | 0.0003%

[1866] Exchange | Fee Type | BRL Denominated Stocks

[1867] Net Asset Value (BRL) | Incremental Fee (% Per Year)

[1868] B3 Stock Exchange | Portfolio Position Fee (Institutional Investors) | < 20,000,000 | 0.1%

[1869] 20,000,000.01 - 50,000,000 | 0.08%

[1870] 50,000,000.01 - 100,000,000 | 0.06%

[1871] 100,000,000.01 - 300,000,000 | 0.04%

[1872] 300,000,000 + | 0.02%

[1873] Czech Republic

[1874] Exchange | Fee Type | Product Group | Rate

[1875] Prague Stock Exchange | Custody Fee 1 | CZK denominated stock | 0.05%

[1876] Germany

[1877] Exchange | Fee Type | Product Group | Rate

[1878] XETRA-GOLD | Maintenance Fee 1 | EUR denominated XETRA GOLD ISIN DE000A0S9GB0) | 0.30%

[1879] Greece (offered in Germany)

[1880] Exchange | Fee Type | Product Group | Rate

[1881] Athens Stock Exchange | Custody Fee 1,5 | EUR denominated stocks | 0.38%

[1882] Hungary

[1883] Exchange | Fee Type | Product Group | Rate

[1884] Budapest Stock Exchange | Custody Fee 1 | HUF and EUR denominated stocks | 0.03%

[1885] Israel

[1886] Exchange | Fee Type | Product Group | Rate

[1887] Tel Aviv Exchange | Custody Fee 1 | ILS denominated stocks | 0.08%

[1888] Malaysia

[1889] Exchange | Fee Type | Product Group | Rate

[1890] Bursa Malaysia | Custody Fee 1 | MYR denominated stock | 0.015%

[1891] Poland

[1892] Exchange | Fee Type | Product Group | Rate

[1893] Warsaw Stock Exchange | Custody Fee 1 | PLN denominated stocks | 0.03%

[1894] Romania

[1895] Exchange | Fee Type | Product Group | Rate

[1896] Bucharest Stock Exchange | Custody Fee 1 | RON denominated stocks | 0.1%

[1897] Slovenia

[1898] Exchange | Fee Type | Product Group | Rate

[1899] Ljubljana Stock Exchnage | Custody Fee 1 | EUR denominated stocks | 0.05%

[1900] South Korea

[1901] Exchange | Fee Type | Product Group | Rate

[1902] Korea Stock Exchange | Custody Fee 1 | KRW denominated stocks | 0.019%

[1903] Taiwan

[1904] Exchange | Fee Type | Product Group | Rate

[1905] Taipei Stock Exchange | Custody Fee 1 | TWD denominated stock | 0.01425%

[1906] Taiwan Stock Exchange | Custody Fee 1 | TWD denominated stock | 0.01425%

[1907] Taiwan Stock Exchange - Depository (TDCC) Fee | Custody Fee 1 | TWD denominated stock | TWD 1.8 per round lot2

[1908] Notes:

[1909] - Annual rate applied to value of portfolio (applicable securities) computed and charged on a daily basis in the trading denomination of the securities.

[1910] - Taiwan Depository & Clearing Corporation depository fees computed based on number of round lots (1000 shares) held during the monthly period.

[1911] - Flat monthly custody fee charged to retail accounts with activity or open positions during the month.

[1912] - Flat monthly custody fee charged to institutional accounts with activity during the month.

[1913] - Trading of Greek stocks via German exchanges and settlement through Clearstream Bank.

# Part 13. Market Data Pricing | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/pricing/market-data-pricing.php
- Text taken from: the page's `main` element
- Paragraphs 1914–2329

## Market Data Pricing

(Image: https://www.interactivebrokers.co.uk/images/web/hero-research-and-news.jpg (alternative text: Market Data))

### Market Data

[1914] - [Overview](https://www.interactivebrokers.co.uk/en/pricing/market-data-pricing.php#mdoverview)

[1915] - [Market Data Pricing](https://www.interactivebrokers.co.uk/en/pricing/market-data-pricing.php#mdpricing)

(Image: https://www.interactivebrokers.co.uk/images/web/bright-candlesticks-sm.jpg (alternative text: market data candlestick chart))

### Market Data Included With Your Account

[1916] - Free Streaming Data on US-listed Stocks and ETFs – IBKR clients receive free real-time streaming market data on all US-listed stocks and ETFs from Cboe One and IEX. (Non-consolidated)

[1917] - Free Delayed Market Data – IBKR clients receive free delayed market data on other products where available.

[1918] - Free Snapshot quotes – IBKR clients receive up to 100 free snapshot quotes per month. A snapshot quote is a static, non-streaming, real-time quote that is displayed at each point of order entry.

#### Market Data Pricing and Subscription Details

[1919] Consolidated data shows the NBBO (National Best Bid and Offer) and combines information from all exchanges to show the highest bid and lowest ask prices across the market, providing a comprehensive view of the best available prices. For US-listed equities and ETFs, the Consolidated Tapes A, B, and C provide the NBBO.

[1920] Non-consolidated real-time data only provides data from some exchanges and does not show the NBBO. The free real-time streaming market data on all US-listed stocks and ETFs from Cboe One and IEX is non-consolidated.

[1921] Market data subscription fees start from the day of subscription and are billed within the first three business days of each subsequent month as long as the service remains active. Fees are based on the number of users per account, with multiple charges for multiple users. IBKR retains 5% - 10% of market data fees to cover administrative costs, with the remaining amount paid to the data vendor. Additional fees apply for Snapshot quotes.

[1922] How Market Data is Allocated

[1923] In order to receive real-time market data, customers must be a subscriber to market data. All clients initially receive 100 concurrent lines of real-time market data (which can be displayed in TWS or via the API) and always have a minimum of 100 lines of data. After the first month of trading, the quantity of market data is allocated using the greater value of:

[1924] - USD monthly commissions divided by 8

[1925] - USD equity multiplied by 100 divided by $1,000,000 (rounded down to the nearest integer)

[1926] - 100

[1927] - Example 1: In month two, your account shows the following values: USD Monthly Commissions: $16, USD Equity: $950,000 Using the calculations above, you would still receive the minimum 100 lines of data, since: $16/8 = 2 $950,000 x 100 / $1,000,000 = 95

[1928] - Example 2: In month three, your account shows the following values: USD Monthly Commissions: $500, USD Equity: $1,245,000 Using the calculations above, you would receive 124 lines of data, since: $500/8 = 62.5 $1,245,000 x 100 / $1,000,000 = 124.5, rounded down to 124.

[1929] Deep Data Allotment

[1930] The number of symbols that can be viewed simultaneously via the TWS deep book windows (including BookTrader, Market Depth and ISW) is determined as follows: one unique symbol for every 100 allowed lines of market data, with a minimum of three and a maximum of 60. For example, a client with the default allowance of 100 lines of data will be able to simultaneously view deep data for three different symbols. Note that multiple deep book windows for the same symbol can be opened without impacting market data limits. Continuing this example, this client could open the symbol IBKR in BookTrader, Market Depth and ISW and still be able to view deep data for two more symbols. A client who, based on commissions, equity or other criteria, is allowed 500 tickers will be able to simultaneously view deep data for five unique symbols. Note that this number may change month to month if the number of allowed tickers for your account changes.

[1931] The following minimums are required to subscribe and maintain market data and research subscriptions. This does not include the cost of the service.

[1932] Account Type | Minimum Equity Balance USD or Non-USD Equivalent

[1933] Individual (unless listed below) | USD 500.00

[1934] Financial Advisor Clients | USD 500.00

[1935] Institutional and/or Organizational | USD 500.00

[1936] Financial Advisor | USD 500.00

[1937] Family Advisor | USD 200.00

[1938] Introducing Broker Clients | USD 200.00

[1939] Indian residents 1 trading with an IB India account | USD 100.00

[1940] The minimum requirements plus the cost of the subscription are required to have the data activated.

[1941] - Indian resident is an individual who resides in India for more than 182 days per year.

[1942] Market data services that are eligible for commission waivers are listed below. When the commission threshold is met for each service, the market data subscription fees are waived. Calculations for waivers are not cumulative and are applied first to the highest priced service.

[1943] For example, if you subscribe to waiver-enabled services with the following thresholds,

[1944] Subscription | Fee | Commissions Waiver

[1945] US Securities Snapshot and Futures Value Bundle | USD 10.00 | USD 30.00

[1946] OPRA Top of Book (L1)(US Option Exchanges) | USD 1.50 | USD 20.00

[1947] Shanghai Stock Exchange 5 Second Snapshot (via HKEx) | USD 1.00 | USD 5.00

[1948] Shenzhen Stock Exchange 3 Second Snapshot (via HKEx) | USD 1.00 | USD 5.00

[1949] then waivers would be applied in descending order based on the commissions waiver.

[1950] Subscription Waived

[1951] Commissions Generated | US Securities Snapshot and Futures Value Bundle | OPRA Top of Book (L1) (US Option Exchanges) | Shanghai Stock Exchange 5 Second Snapshot (via HKEx) | Shenzhen Stock Exchange 3 Second Snapshot (via HKEx)

[1952] USD 60.00 | Yes | Yes | Yes | Yes

[1953] USD 30.00 | Yes | No | No | No

[1954] USD 25.00 | No | Yes | Either

[1955] USD 10.00 - 20.00 | No | No | Yes | Yes

[1956] USD 5.00 - 10.00 | No | No | Either

[1957] Most exchanges and data vendors classify market data subscribers as either non-professional or professional based on usage and registration status:

[1958] - Professional Subscriber: Includes organizations (corporations, LLCs, partnerships) and individuals using data for business purposes. Also includes registered securities or investment advisors, financial services employees, and similar roles.

[1959] - Non-Professional Subscriber: Any individual not registered with financial regulatory bodies, not acting as an investment advisor, and not employed by financial institutions performing registration-exempt functions.

[1960] For detailed qualifications, refer to the [Guidelines on Market Data Subscriber Classifications](https://ibkrguides.com/kb/guidelines-on-market-data-subscriber-classifications.htm).

[1961] Snapshot Quotes: A Snapshot quote is a static, non-streaming market data quote that is available at each point of order entry. The snapshot quote can be updated or refreshed by requesting an updated quote. The quote is not refreshed automatically. Snapshot quotes are an alternative to streaming quotes and are charged per quote requested instead of a monthly subscription.

[1962] US-listed equities and ETFs are USD 0.01 per request, and all other instruments are USD 0.03. All IBKR accounts receive a USD 1.00 monthly waiver for snapshot quotes. If a client's snapshot quote fees within a month equal the cost of the real-time streaming service, they will automatically be upgraded to the real-time streaming service for that month.

[1963] Snapshot data for US-listed equities and ETFs provides the size, quantity, and market identifications for the National Best Bid and Offer (NBBO) and Last Sale from the Consolidated Tapes A, B, and C.

[1964] [Learn More About Snapshot Quotes](https://www.ibkrguides.com/kb/snapshot-market-data.htm)

[1965] - Level 1 Market Data: Provides market information on the top of the order book, showing only the best available prices for buyers and sellers, including the best bid (highest price a buyer is willing to pay), ask (lowest price a seller is willing to accept), last traded price, and trading volume.

[1966] - Level 2 Market Data: Provides more comprehensive by displaying the full depth of the order book. This includes multiple bid and ask prices at different levels, not just the best available prices. It provides a clearer view of market liquidity and the supply-demand dynamics at various price points.

[1967] Simultaneous Level 2/Depth of Book Quotes: The number of symbols you can view simultaneously in TWS Level 2/Depth of Book windows (such as BookTrader, Market Depth, and the Integrated Stock Window (ISW)) depends on your market data allowance. For every 100 lines of market data you are allowed, you can view Level 2/Depth of Book data for one unique symbol, with a minimum of 3 and a maximum of 60 symbols at a time.

[1968] For example, if you have the default allowance of 100 lines of market data, you can view Level 2/Depth of Book data for 3 symbols. You can open multiple Level 2/Depth of Book windows for the same symbol without affecting your limit. For instance, you could view NVDA in several windows and still have space for two more symbols.

[1969] If your account allows 500 lines of data, you can view Level 2/Depth of Book data for five unique symbols. This number may change monthly based on the number of allowed tickers for your account.

[1970] Quote Booster: You can increase your allowance of simultaneous quotes windows by purchasing monthly Quote Booster packs at USD 30.00 per pack.

[1971] - Each booster pack provides 100 simultaneous Level I quotes and 1 additional simultaneous Level 2/Depth of Book quote. Booster Pack quotes are additional to your monthly quote allotment from all sources, including commissions.

[1972] - Booster pack quotes are available for use in the desktop systems and in the API.

[1973] - Once subscribed, quotes are available immediately and will display the next time you log into the system.

[1974] - Data from a cancelled booster pack subscription remains available through the end of the current billing cycle.

[1975] - Limit of 10 Quote Booster packs per account.

[1976] Exchanges and market data vendors usually offer both real-time and delayed data. Real-time market data is disseminated as soon as the information is publicly available. Delayed market data is on a time lag that is usually 10-20 minutes behind real-time quotes. The tables below list the delay period for the exchanges that provide delayed market data.

[1977] Please Note:

[1978] - Delayed quotes should be used for indicative purposes and not necessarily for trading. The times mentioned may be subject to further delays without notice.

[1979] - In accordance with regulatory requirements, IBKR no longer offers delayed quotation information on U.S. equities to Interactive Brokers LLC clients.

[1980] Americas

[1981] External Exchange Name | IB Exchange Name | Delay Period | Real Time Subscription

[1982] CBOT | CBOT | 10 minutes | CBOT Real-Time

[1983] CBOE Futures Exchange | CFE | 10 minutes | CFE Enhanced

[1984] Market Data Express (MDX) | CBOE | 10 minutes | CBOE Market Data Express Indices

[1985] CME | CME | 10 minutes | CME Real-Time

[1986] COMEX | COMEX | 10 minutes | COMEX Real-Time

[1987] ICE US | NYBOT | 10 minutes | ICE Futures U.S. (NYBOT)

[1988] Mexican Derivatives Exchange | MEXDER | 15 minutes | Mexican Derivatives Exchange

[1989] Mexican Stock Exchange | MEXI | 20 minutes | Mexican Stock Exchange

[1990] Montreal Exchange | CDE | 15 minutes | Montreal Exchange

[1991] NYMEX | NYMEX | 10 minutes | NYMEX Real-Time

[1992] NYSE GIF | NYSE | 15 minutes | NYSE Global Index Feed

[1993] One Chicago | ONE | 10 minutes | OneChicago

[1994] OPRA | OPRA | 15 minutes | OPRA Top of Book (L1)(US Option Exchanges)

[1995] OTC Markets | PINK | 15 minutes | OTC Markets

[1996] Toronto Stock Exchange | TSE | 15 minutes | Toronto Stock Exchange

[1997] Venture Exchange | VENTURE | 15 minutes | TSX Venture Exchange

[1998] Europe/Middle East

[1999] External Exchange Name | IB Exchange Name | Delay Period | Real Time Subscription

[2000] BATS Europe | BATE/CHIX | 15 minutes | European (BATS/Chi-X) Equities

[2001] Boerse Stuttgart | SWB | 15 minutes | Stuttgart Boerse incl. Euwax (SWB)

[2002] Bolsa de Madrid | BM | 15 minutes | Bolsa de Madrid

[2003] Borsa Italiana | BVME/IDEM | 15 minutes | Borsa Italiana (BVME stock / SEDEX / IDEM deriv)

[2004] Bucharest Stock Exchange | BVB | 15 minutes | Bucharest Stock Exchange

[2005] Budapest Stock Exchange | BUX | 15 minutes | Budapest Stock Exchange

[2006] Eurex | EUREX | 15 minutes | Eurex Real-Time Information

[2007] Euronext | AEB/SBF/MATIF/BELFOX | 15 minutes | Euronext Cash

[2008] Euronext | AEB/SBF/MATIF/BELFOX | 15 minutes | Euronext Data Bundle

[2009] Frankfurt Stock Exchange and XETRA | FWB/IBIS/XETRA | 15 minutes | Spot Market Germany (Frankfurt/Xetra)

[2010] ICE Futures Europe (Commodities) | IPE | 10 minutes | ICE Futures E.U. - Commodities (IPE)

[2011] ICE Futures Europe (Financials) | ICEEU | 10 minutes | ICE Futures E.U. – Financials (LIFFE)

[2012] Ljubljana Stock Exchange | LJSE | 15 minutes | Ljubljana Stock Exchange

[2013] LSE | LSE | 15 minutes | LSE UK

[2014] LSEIOB | LSEIOB | 15 minutes | LSE International

[2015] MEFF | MEFF | 15 minutes | BME (MEFF)

[2016] NASDAQ OMX Nordic Derivatives | OMS | 15 minutes | Nordic Derivatives

[2017] Prague Stock Exchange | PRA | 15 minutes | Prague Stock Exchange Cash Market

[2018] SWISS Exchange | EBS/VIRTX | 15 minutes | SIX Swiss Exchange

[2019] Tel Aviv Stock Exchange | TASE | 15 minutes | Tel Aviv Stock Exchange

[2020] Turquoise ECN | TRQXCH/TRQXDE/TRQXEN | 15 minutes | Turquoise ECNs

[2021] Warsaw Stock Exchange | WSE | 15 minutes | Warsaw Stock Exchange

[2022] Asia-Pacific

[2023] External Exchange Name | IB Exchange Name | Delay Period | Real Time Subscription

[2024] Australian Stock Exchange | ASX | 20 minutes | ASX Total

[2025] Hang Seng Indices | HKFE-IND | 15 minutes | Hang Seng Indexes

[2026] Hong Kong Futures Exchange | HKFE | 15 minutes | Hong Kong Derivatives (Fut & Opt)

[2027] Hong Kong Stock Exchange | SEHK | 15 minutes | Hong Kong Securities Exchange (Stocks, Warrants & Bonds)

[2028] Korea Stock Exchange | KSE | 20 minutes | Korea Stock Exchange

[2029] National Stock Exchange of India | NSE | 15 minutes | National Stock Exchange of India, Capital Market Segment

[2030] Osaka Securities Exchange | OSE.JPN | 20 minutes | Osaka Exchange

[2031] SGX Derivatives | SGX | 10 minutes | Singapore Exchange (SGX) - Derivatives

[2032] Shanghai Stock Exchange | SEHKNTL | 15 minutes | Shanghai Stock Exchange

[2033] Shanghai Stock Exchange STAR Market | SEHKSTAR | 15 minutes | Shanghai Stock Exchange

[2034] Shenzhen Stock Exchange | SEHKSZSE | 15 minutes | Shenzhen Stock Exchange

[2035] Singapore Stock Exchange | SGX | 10 minutes | Singapore Exchange (SGX) - Stocks

[2036] Sydney Futures Exchange | SNFE | 10 minutes | ASX24 Commodities and Futures

[2037] Tokyo Stock Exchange | TSEJ | 20 minutes | Tokyo Stock Exchange

[2038] The sample market data subscriptions in the following table below can help you choose the right subscriptions for your trading needs.

[2039] Market Data Desired | Non-Professional subscription(s) needed | Professional subscription(s) needed

[2040] AMEX-, ARCA-, BATS-listed top-of-order book (NBBO) streaming quotes | NYSE American, BATS, ARCA, IEX and Regional Exchanges (Network B) OR US Securities Snapshot and Futures Value Bundle AND US Equity and Options Add-On Streaming Bundle | NYSE American, BATS, ARCA, IEX and Regional Exchanges (Network B) OR Professional US Securities Snapshot Bundle AND US Equity and Options Add-On Streaming Bundle

[2041] NASDAQ-listed (ex: MSFT) top-of-order book (NBBO) streaming quotes | NASDAQ (Network C/UTP) OR US Securities Snapshot and Futures Value Bundle AND US Equity and Options Add-On Streaming Bundle | NASDAQ (Network C/UTP) OR Professional US Securities Snapshot Bundle AND US Equity and Options Add-On Streaming Bundle

[2042] NYSE-listed (ex: IBM) top-of-order book (NBBO) streaming quotes | NYSE (Network A/CTA) OR US Securities Snapshot and Futures Value Bundle AND US Equity and Options Add-On Streaming Bundle | NYSE (Network A/CTA) OR Professional US Securities Snapshot Bundle AND US Equity and Options Add-On Streaming Bundle

[2043] Notes:

[2044] - Market data subscription costs will not be pro-rated. Users who subscribe to or unsubscribe from data mid-month will be charged at the full month rate.

[2045] - Due to regulatory restrictions, your account may be ineligible to trade certain products. Such a restriction does not prohibit you from subscribing to and receiving market data. Should you wish to obtain market data, even for those products you may be ineligible to trade, your account will be subject to the applicable subscription fees.

### Streaming Market Data Pricing

[2046] Use the filters below to find the available market data packages.

[2047] L1 L2 Snapshot Equities Bonds Currencies Futures Indicies Options Warrants Metals All

[2048] Found: 0 Data Type: All Asset Class: All

[2049] Pro / Non-Pro Non-Professional Professional Region All Global Americas EMEA APAC Data Type [Data Type ](https://www.interactivebrokers.co.uk/en/pricing/market-data-pricing.php)

[2050] - Level 1 - Top of Book

[2051] - Level 2 - Depth of Book

[2052] - Snapshot Quotes

[2053] Asset Class [Asset Class ](https://www.interactivebrokers.co.uk/en/pricing/market-data-pricing.php)

[2054] - Equities

[2055] - Bonds

[2056] - Currencies

[2057] - Futures

[2058] - Indicies

[2059] - Options

[2060] - Warrants

[2061] - Metals

[2062] Market Data Package | Country | Non-Pro Fees/month | Pro Fees/month

[2063] US Overnight Equities & ETF Trading | United States | Complimentary - No Subscription Required | Complimentary - No Subscription Required

[2064] US Real-Time Non Consolidated Streaming Quotes | United States | Complimentary - No Subscription Required | Complimentary - No Subscription Required

[2065] US Securities Snapshot and Futures Value Bundle 1, 2, 3, 4, 23, 24 | United States | USD 10.00 Base Waived for Activity + USD 0.01 per Snapshot

[2066] Professional US Securities Snapshot Bundle 1, 4, 23, 24 | United States | | USD 10.00 Base Waived for Activity + USD 0.01 per Snapshot

[2067] IBKR FX | Global | Fee Waived | Fee Waived

[2068] UK Physical Metals and Commodities | Global | Fee Waived | Fee Waived

[2069] US Futures Value Bundle PLUS 5 | United States | USD 5.00 | N/A

[2070] US Equity and Options Add-On Streaming Bundle 25, 26 | United States | USD 4.50 | USD 125.00

[2071] Bond Ratings | United States | USD 3.00 | USD 3.00

[2072] Cboe BZX (L1, L2) 13 | United States | USD 8.00 | USD 47.00

[2073] Cboe MSCI Indexes (L1) | United States | USD 4.50 | USD 4.50

[2074] Cboe One (L1) | United States | USD 1.00 | USD 5.00

[2075] Cboe One Add-On Bundle (L1) 27, 28, 29 | United States | USD 1.00 | USD 5.00

[2076] Cboe Streaming Market Indexes | United States | USD 3.50 | USD 3.50

[2077] CBOT Real-Time (L1, L2) 3 | United States | USD 145.00

[2078] CBOT Real-Time (L2) 3, 14 | United States | USD 12.10

[2079] CBOT Real-Time (L1) 14 | United States | USD 1.55 | N/A

[2080] CFE Enhanced (L1) | United States | USD 4.50 | USD 12.00

[2081] CFE Enhanced (L2) | United States | USD 7.00 | USD 18.50

[2082] CME Real-Time (L1, L2) 3, 14 | United States | USD 145.00

[2083] CME Real-Time (L2) 3, 14 | United States | USD 12.10

[2084] CME Real-Time (L1) 14 | United States | USD 1.55 | N/A

[2085] CME S&P Indexes | United States | USD 6.50 | USD 6.50

[2086] COMEX Real-Time (L1, L2) 3 | United States | USD 145.00

[2087] COMEX Real-Time (L2) 3, 14 | United States | USD 12.10

[2088] COMEX Real-Time (L1) 14 | United States | USD 1.55 | N/A

[2089] CUSIP | United States | USD 1.00 | USD 2.00

[2090] Dow Jones Global Indices | United States | USD 2.50 | USD 4.50

[2091] ICE Endex (L1, L2) | United States | USD 155.00 | USD 155.00

[2092] ICE Futures U.S. (NYBOT)(L1, L2) 11 | United States | USD 142.00 | USD 142.00

[2093] ICE Futures US Canadian Grain (L1, L2) | United States | USD 44.00 | USD 44.00

[2094] ICE Futures US - Digital Asset Futures (L1, L2) | United States | Fee Waived | Fee Waived

[2095] ISE Options (L1, L2) | United States | USD 11.50 | USD 60.00

[2096] NASDAQ BX TotalView (L1, L2) 13 | United States | USD 3.50 | USD 48.00

[2097] NASDAQ Global Index Data Service 21 | United States | USD 3.50 | USD 12.00

[2098] NASDAQ Options Market (L1, L2) | United States | USD 11.50 | USD 62.50

[2099] NASDAQ TotalView-OpenView (L1, L2) 13 | United States | USD 16.50 | USD 90.00

[2100] NASDAQ TotalView-OpenView EDS (L1, L2) 22 | United States | USD 1.00 | USD 10.00

[2101] NYSE (Network A/CTA)(L1) - Billed by Broker | United States | USD 1.50 | USD 45.00

[2102] NYSE (Network A/CTA)(L1) - Billed by NYSE | United States | N/A | USD 45.00

[2103] NYSE American, BATS, ARCA, IEX and Regional Exchanges (Network B)(L1) 7 | United States | USD 1.50 | USD 25.00

[2104] NASDAQ (Network C/UTP)(L1) | United States | USD 1.50 | USD 25.00

[2105] OTC Global Equities (L1, L2) | United States | USD 1.50 | USD 69.00

[2106] Global OTC and OTC Markets (L1, L2) | United States | USD 23.00 | USD 176.00

[2107] NYMEX Real-Time (L1, L2) 3 | United States | USD 145.00

[2108] NYMEX Real-Time (L2) 3, 14 | United States | USD 12.10

[2109] NYMEX Real-Time (L1) 14 | United States | USD 1.55 | N/A

[2110] NYSE AMEX Options (L1, L2) | United States | USD 11.50 | USD 62.50

[2111] NYSE Arca Options (L1, L2) | United States | USD 11.50 | USD 62.50

[2112] NYSE Arca Order Imbalances | United States | USD 1.00 | USD 1.00

[2113] NYSE ArcaBook (L1, L2) 13, 8 | United States | USD 11.00 | USD 65.00

[2114] NYSE Global Index Feed | United States | USD 2.00 | USD 19.50

[2115] NYSE MKT Order Imbalances | United States | USD 1.00 | USD 1.00

[2116] NYSE OpenBook (L2) 13 | United States | USD 25.00 | USD 64.50

[2117] NYSE Order Imbalances | United States | USD 1.00 | USD 1.00

[2118] OPRA (US Option Exchanges)(L1) 15, 16 | United States | USD 1.50 | USD 32.75

[2119] OTC Markets (L1) | United States | USD 8.00 | USD 50.00

[2120] OTC Markets (L2) | United States | USD 20.00 | USD 100.00

[2121] RussellTick Indices Real-Time | United States | USD 2.00 | USD 15.00

[2122] TRACE (BTDS) Corporate Bond Data | United States | N/A | USD 65.00

[2123] US Mutual Funds 21 | United States | Fee Waived | Fee Waived

[2124] US Bond Real-Time Data 12 | United States | Fee Waived | Fee Waived

[2125] Canadian Exchange Group (TSX/TSXV)(L1) 32 | Canada | USD 20.00 | USD 74.50

[2126] Canadian Securities Exchange (CSE)(L1) 20 | Canada | USD 2.50 | USD 12.00

[2127] Toronto Stock Exchange (L1) 33 | Canada | CAD 9.00 | CAD 37.50

[2128] Toronto Market by Price (L2) 18, 20 | Canada | USD 14.00 | USD 53.50

[2129] TSX Venture Exchange (L1) 33 | Canada | CAD 9.00 | CAD 28.50

[2130] TSX Venture Market by Price (L2) 20 | Canada | USD 21.50 | USD 26.50

[2131] Montreal Exchange (L1)(CDE) 20 | Canada | USD 7.00 | USD 52.00

[2132] Montreal Exchange (L2)(CDE) 20 | Canada | USD 10.50 | USD 66.50

[2133] NEO Exchange (L1) | Canada | USD 1.00 | USD 13.50

[2134] Mexican Futures Derivatives (L1) | Mexico | USD 29.00 | USD 29.00

[2135] Mexican Options Derivatives (L1) | Mexico | USD 29.00 | USD 29.00

[2136] Mexican Stock Exchange (L1) | Mexico | USD 21.50 | USD 53.50

[2137] B3 Brazil Equities (L1) - Clients residing outside Brazil | Brazil | USD 5.00 | USD 104.50

[2138] B3 Brazil Equities (L1) - Clients residing inside Brazil | Brazil | USD 1.00 | USD 29.50

[2139] B3 Brazil Futures (L1) | Brazil | USD 1.00 | USD 104.00

[2140] Alternative European Equities (L1) | Alternative European Exchanges | Fee Waived | N/A

[2141] Europe Equity and Derivative Display Value Bundle 8 | Alternative European Exchanges | EUR 12.50 Base Waived for Activity | N/A

[2142] Cboe EU Equities (L2) 2, 6 | Alternative European Exchanges | Fee Waived | GBP 82.50

[2143] Cboe EU Equities (L1) | Alternative European Exchanges | Fee Waived | GBP 39.00

[2144] Turquoise ECNs and Gettex (L1) | Alternative European Exchanges | GBP 7.00 | GBP 19.30

[2145] Turquoise ECNs and Gettex (L2) | Alternative European Exchanges | GBP 13.00 | GBP 32.00

[2146] Aquis Exchange - MTF (L1) | Alternative European Exchanges | Fee Waived | GBP 64.50

[2147] Aquis Stock Exchange - AQSE (L1) | Alternative European Exchanges | Fee Waived | GBP N/A

[2148] Euronext Cash (L1) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 91.50

[2149] Euronext Cash (L2) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 134.50

[2150] Euronext Commodity Derivatives (L1, L2) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 20.50 | EUR 20.50

[2151] Euronext Currency Derivatives (L2) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 3.00 | EUR 3.00

[2152] Euronext Group Equity & Index Derivatives - (L2) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 45.50

[2153] Euronext Group Retail Derivatives (L1) | Euronext (Belgium, France, Netherlands, Portugal) | Fee Waived

[2154] Euronext Group Retail Derivatives (L2) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 1.00

[2155] Euronext Indices (L1) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 25.00

[2156] Euronext Legacy Retail Cash & Indices (L2) | Euronext (Belgium, France, Netherlands, Portugal) | EUR 3.00

[2157] Vienna Stock Exchange Indices Available as Vienna Stock Exchange Level 1 + Indices | Austria | N/A | EUR 16.00

[2158] Vienna Stock Exchange Cash Market (L1) Available as Vienna Stock Exchange Level 1 + Indices | Austria | N/A | EUR 42.00

[2159] Vienna Stock Exchange Cash Market - (L2) Available as Vienna Stock Exchange Level 2 + Indices | Austria | N/A | EUR 54.00

[2160] Vienna Stock Exchange Cash Market - (L1) + Indices Available as Vienna Stock Exchange Level 1 plus Vienna Stock Exchange Indices | Austria | EUR 5.00 | N/A

[2161] Vienna Stock Exchange Cash Market - (L2) + Indices Available as Vienna Stock Exchange Level 2 plus Vienna Stock Exchange Indices | Austria | EUR 9.00 | N/A

[2162] Baltic Equity (L1) | Baltic (Estonia, Latvia, Lithuania) | EUR 1.25 | EUR 21.50

[2163] Baltic Equity (L2) | Baltic (Estonia, Latvia, Lithuania) | EUR 2.50 | EUR 34.00

[2164] Prague Stock Exchange Cash Market (L1) | Czech Republic | EUR 5.00 | EUR 19.00

[2165] Prague Stock Exchange Cash Market (L2) | Czech Republic | EUR 12.00 | EUR 31.00

[2166] Deutsche Boerse Indices | Germany | EUR 1.25 | EUR 13.50

[2167] Deutsche Boerse ETFs | Germany | Fee Waived | EUR 5.50

[2168] Eurex Retail Europe (L1) | Germany | Fee Waived | N/A

[2169] Eurex Core (L1) 3 | Germany | Fee Waived | N/A

[2170] Eurex Core (L2) 4 | Germany | EUR 13.00 | EUR 67.50

[2171] Spot Market Germany (Frankfurt/Xetra) (L1) | Germany | EUR 16.25 | EUR 78.50

[2172] Spot Market Germany (Frankfurt/Xetra) (L2) 1 | Germany | EUR 21.75 | EUR 98.00

[2173] STOXX© Index Data Real-Time | Germany | EUR 3.00 | EUR 19.00

[2174] Stuttgart Boerse incl. Euwax (SWB) (L1) | Germany | EUR 6.50 | EUR 11.50

[2175] STOXX DAX Volatility Index | Germany | EUR 6.00 | EUR 6.00

[2176] Budapest Stock Exchange (L1) | Hungary | EUR 1.25 | EUR 22.50

[2177] Tel Aviv Stock Exchange (L1) - clients residing in Israel | Israel | ILS 5.10 | ILS 226.00

[2178] Tel Aviv Stock Exchange (L1) - clients residing outside Israel | Israel | USD 2.50 | USD 61.00

[2179] Euronext Milan Equities, Warrants and Certificates (L1) | Italy | EUR 22.50

[2180] Euronext Milan Equities, Warrants and Certificates (L2) | Italy | EUR 48.50

[2181] Euronext Milan Retail Cash (L1) | Italy | EUR 1.00

[2182] Euronext Milan Retail Cash (L2) | Italy | EUR 2.00

[2183] Nordic Derivatives (L1)6 (L1) Data not Available to Professional Subscribers | Nordic (Denmark, Finland, Norway, Sweden) | EUR 4.00 | Not Available

[2184] Nordic Derivatives (L2) 6 | Nordic (Denmark, Finland, Norway, Sweden) | EUR 6.00 | N/A

[2185] Nordic Derivatives (L1, L2) 6 | Nordic (Denmark, Finland, Norway, Sweden) | N/A | EUR 40.50

[2186] Nordic Equity (L1) 6 | Nordic (Denmark, Finland, Norway, Sweden) | EUR 2.00 | EUR 40.50

[2187] Nordic Equity (L2) 6 | Nordic (Denmark, Finland, Norway, Sweden) | EUR 6.50 | EUR 76.00

[2188] Oslo Bors (L1, L2) | Nordic (Denmark, Finland, Norway, Sweden) | EUR 40.50

[2189] Turquoise Derivatives (Nordic) (L1) | Nordic (Denmark, Finland, Norway, Sweden) | NOK 5.00 | NOK 5.00

[2190] Warsaw Stock Exchange (L1) | Poland | PLN 11.00

[2191] Warsaw Stock Exchange (L1, L2) | Poland | PLN 136.00

[2192] Warsaw Stock Exchange (L2) | Poland | PLN 51.50

[2193] Bucharest Stock Exchange (L1) | Romania | EUR 2.50 | EUR 22.50

[2194] Saudi Arabia (L1) | Saudi Arabia | USD 8.75 | USD 14.50

[2195] Ljubljana Stock Exchange Cash Market (L1) | Slovenia | EUR 2.00 | EUR 15.00

[2196] Bolsa de Madrid Plus (L1) | Spain | EUR 7.00 | EUR 40.00

[2197] Bolsa de Madrid (L2) | Spain | EUR 18.00 | EUR 70.00

[2198] IBEX and LATIBEX Indices (L1) | Spain | EUR 11.00 | EUR 11.00

[2199] BME (MEFF) (L1) | Spain | EUR 3.75 | EUR 19.00

[2200] BME (MEFF) (L2) | Spain | EUR 6.00 | EUR 29.00

[2201] SIX Structured Basic Access (L1) | Switzerland | CHF 6.50 | CHF 16.50

[2202] SIX Structured Advanced Access (L2) | Switzerland | CHF 8.75 | CHF 23.50

[2203] SIX Swiss Exchange (L1) | Switzerland | CHF 6.50 | CHF 34.50

[2204] SIX Swiss Exchange Indices | Switzerland | CHF 7.00 | CHF 7.00

[2205] SIX Swiss Exchange (L2) | Switzerland | CHF 9.00 | CHF 105.00

[2206] Abu Dhabi Exchange (L1) | United Arab Emirates | Fee Waived | USD 11.00

[2207] Dubai Financial Market (L1) | United Arab Emirates | Fee Waived | Fee Waived

[2208] ICE Futures E.U. - Commodities (IPE) (L1, L2) 5 | United Kingdom | USD 155.00 | USD 155.00

[2209] ICE Futures E.U. – Financials (LIFFE) (L1, L2) 5 | United Kingdom | USD 132.00 | USD 132.00

[2210] LSE International (L1) | United Kingdom | GBP 1.00 | GBP 31.00

[2211] LSE UK (L1) | United Kingdom | GBP 1.00 | GBP 56.00

[2212] LSE International (L2) | United Kingdom | GBP 6.00 | N/A

[2213] LSE UK (L2) | United Kingdom | GBP 7.00 | N/A

[2214] Johannesburg Stock Exchange (L1) | South Africa | USD 15.50 | USD 60.00

[2215] ASX Total (L1, L2) | Australia | AUD 25.00 | AUD 152.00

[2216] Cboe Australia (L1) 2, 12 | Australia | USD 11.00 | USD 74.00

[2217] ASX24 Commodities and Futures (L1, L2) | Australia | AUD 21.50 | AUD 152.00

[2218] TMX Australia (L1) 27, 36 31, 40 | Australia | USD 11.00 | USD 74.00

[2219] Shanghai Stock Exchange 5 Second Snapshot (via HKEx) 3, 8 | China | USD 1.00 | USD 1.00

[2220] Shanghai Stock Exchange 5 Second Snapshot via HKEx Alternative Display 3, 8 | China | USD 5.00 | USD 5.00

[2221] Shanghai Stock Exchange (L1)(non-Mainland China residents) 4, 6 | China | USD 26.50 | USD 30.00

[2222] Shanghai Stock Exchange Alternative Display (L1) 4 | China | USD 20.00 | N/A

[2223] Shanghai Stock Exchange (L2)(non-Mainland China residents) 5, 6 | China | USD 35.00 | USD 35.00

[2224] Shanghai Stock Exchange Levels 1 & 2 (Mainland China residents) 5, 7 | China | USD 5.00 | USD 5.00

[2225] Shenzhen Stock Exchange 3 Second Snapshot (via HKEx) 3, 8 | China | USD 1.00 | USD 1.00

[2226] Shenzhen Stock Exchange 3 Second Snapshot via HKEx Alternative Display 4 | China | USD 5.00 | USD 5.00

[2227] Shenzhen Stock Exchange (L1)(non-Mainland China residents) 4, 6 | China | USD 26.00 | USD 26.00

[2228] Shenzhen Stock Exchange Alternative Display (L1) 4 | China | USD 30.00 | N/A

[2229] Shenzhen Stock Exchange (Mainland China residents) (L1) 5, 7 | China | USD 5.50 | USD 5.50

[2230] Hang Seng Indexes | Hong Kong | HKD 22.10 | HKD 22.10

[2231] Hong Kong Derivatives (Fut & Opt) (L1) 11 | Hong Kong | Fee Waived | Fee Waived

[2232] Hong Kong Derivatives (Fut & Opt) (L2) 11 | Hong Kong | HKD 100.00 | HKD 100.00

[2233] Hong Kong Securities Exchange (Stocks, Warrants & Bonds) (L1) 13 | Hong Kong | Fee Waived | Fee Waived

[2234] Hong Kong Securities Exchange (Stocks, Warrants & Bonds) (L2) | Hong Kong | HKD 225.00 | HKD 225.00

[2235] National Stock Exchange of India, Capital Market Segment, (L1) 10 | India | Fee Waived | Fee Waived

[2236] National Stock Exchange of India, Capital Market Segment, (L2) 10 | India | Fee Waived | Fee Waived

[2237] National Stock Exchange of India, Futures and Options Segment, (L1) 10 | India | Fee Waived | Fee Waived

[2238] National Stock Exchange of India, Futures and Options Segment, (L2) 10 | India | Fee Waived | Fee Waived

[2239] SGX India Connect - Derivatives (L1) - Clients residing inside India | India | USD 9.00 | USD 9.00

[2240] SGX India Connect - Derivatives (L1) - Clients residing outside India | India | USD 16.50 | USD 16.50

[2241] Japannext (L1) | Japan | N/A | JPY 330.00

[2242] Japannext (L1, L2) | Japan | JPY 100.00 | N/A

[2243] Japannext (L2) | Japan | N/A | JPY 1650.00

[2244] Osaka Exchange (L1) 1 | Japan | JPY 200.00 | JPY 1500.00

[2245] Osaka Exchange (L2) 1 | Japan | JPY 400.00 | JPY 2200.00

[2246] Tokyo Stock Exchange (L1) | Japan | JPY 300.00 | JPY 3000.00

[2247] Tokyo Stock Exchange (L2) | Japan | JPY 380.00 | JPY 3600.00

[2248] Bursa Malaysia Securities (L1, L2) | Malaysia | USD 0.75 | USD 21.50

[2249] Bursa Malaysia Futures Derivatives (L1, L2) | Malaysia | USD 0.75 | USD 21.50

[2250] Singapore Exchange (SGX) – Derivatives (L1) | Singapore | SGD 2.00 | SGD 2.00

[2251] Singapore Exchange (SGX) – Stocks (L1) | Singapore | SGD 14.00 | SGD 14.00

[2252] Korea Equities Bundle (L2) 42 | South Korea | Fee Waived | Fee Waived

[2253] Taipei Exchange (L1) | Taiwan | TWD 15.00 | TWD 15.00

[2254] Taiwan Stock Exchange (TWSE) - (L1) | Taiwan | USD 1.00 | USD 1.00

[2255] No results found.

[2256] Disclosures

[2257] - Includes snapshot data for Consolidated Tapes A, B, and C (NYSE, NYSE American, NASDAQ) to provide NBBO. Requesting snapshot quotes will result in extra fees on top of the base value of the service. Also includes top of book quotes for OTC Markets, CBOE Market Data Express Indices, US Bond Quotes, and Dow Jones Indices (Dow Jones Indices is not included in Professional US Securities Snapshot Bundle). For more information on snapshot quotes, please visit [Snapshot Market Data](https://www.ibkrguides.com/kb/snapshot-market-data.htm).

[2258] - Includes top of book quotes for CBOT, CME, COMEX, and NYMEX

[2259] - Access to US Futures data requires clients to have US Futures Trading Permissions.

[2260] - Accounts must generate at least USD 30 in commissions per month per each user subscribed.

[2261] - Requires a subscription to the US Securities Snapshot and Futures Value Bundle. Includes depth of book quotes for CBOT, CME, COMEX, and NYMEX.

[2262] - Subscribing to NYSE American, BATS, ARCA, IEX and Regional Exchanges (Network B) will allow a client to SMART route AMEX and ARCA listed stocks.

[2263] - Subscribing to NYSE ArcaBook Depth of Book (L2) will allow a client to see ARCA Depth of book quotes on the ARCA exchange. For a top of book quote, the client will need a subscription to NYSE American, BATS, ARCA, IEX and Regional Exchanges (Network B).

[2264] - Floor-based data generally only includes last sale, as there are rarely bid-ask quotes.

[2265] - Includes options and Liffe precious metals futures and futures options.

[2266] - Includes US corporate bonds and US-Treasuries.

[2267] - Must subscribe to NYSE (Network A/CTA), NYSE American, BATS, ARCA, IEX and Regional Exchanges (Network B) and NASDAQ (Network C/UTP) data.

[2268] - Fee is waived if commissions generated are greater than USD 20.00

[2269] - Includes all options exchanges

[2270] - For each subscriber the account must generate at least USD 20 in commissions per month to have the monthly fee waived for all users.

[2271] - Must have appropriate CDE trading permission

[2272] - Top of Book (L1) quotes are not included in Depth of Book (L2) services. Depth of Book (L2) quotes require Canadian Exchange Group (TSX/TSXV) Top of Book (L1) or Toronto Stock Exchange Top of Book (L1).

[2273] - Service is denominated in CAD for Canadian Accounts.

[2274] - These services can trigger Hosted Solutions fees. For more information, please go to [Market Data Exchange Access Fees Overview](https://ibkr.info/article/1852).

[2275] - Must subscribe to the standard NASDAQ TotalView-OpenView data. This data is intended for display use only.

[2276] - Snapshots are capped and switched to streaming quotes when the total snapshot cost equals the streaming equivalent.

[2277] - The streaming service for Network A, B, or C (NYSE, NYSE American, NASDAQ) supersedes their respective snapshot service. If a client subscribes to the streaming service of NYSE, NYSE American, or NASDAQ before being capped for the exchanges' snapshot service, they will only pay for the streaming service, not the month's previous snapshots for the respective service.

[2278] - Includes NYSE (Network A/CTA), NYSE American, BATS, ARCA, IEX, and Regional Exchanges (Network B), NASDAQ(Network C/UTP), and OPRA(US Options).

[2279] - Requires US Securities Snapshot and Futures Value Bundle for NonProfessionals or Professional US Securities Snapshot Bundle.

[2280] - Fee is waived if commissions generated are greater than USD 5.00.

[2281] - Fee is waived if commissions generated are greater than USD 15.00.

[2282] - Requires a subscription to either the Professional US Securities Snapshot Bundle or the US Securities Snapshot and Futures Value Bundle. Available in TWS version 978 and above.

[2283] - Fees in the Pro Fees/month relate to Market Data status designation as a Professional user as defined by the exchanges. It is not related to IBKR-PRO or IBKR-LITE.

[2284] - Service not available for IBKR Lite Clients.

[2285] - For Non-Canadian Residents Only

[2286] - Services only available for Canadian Residents.

[2287] - FWB floor data is provided at Level I only.

[2288] - Includes Cboe, NURO.

[2289] - Level I does not provide any market depth (just bid /ask).

[2290] - Level II only shows a market depth of 5.

[2291] - Includes options.

[2292] - Accounts must generate at least USD 35 in commissions per month, per each user subscribed. Includes top-of-book data from Borsa Italiana, Eurex Retail Europe, Euronext Basic, Cboe Global Markets Europe, Nordic Equity and Derivatives, Tradegate, and Turquoise Equity and Derivatives. Service not eligible for use in alternative display formats.

[2293] - Fee waived until further notice.

[2294] - Includes Derivatives and Indices.

[2295] - Allows subscribers to see true NBBO when also subscribed to ASX Total Depth of Book.

[2296] - 5 second snapshot data for bid/ask and last.

[2297] - Real-time last with 3 second bid/ask snapshot data.

[2298] - Real-time last with 3 second bid/ask snapshot data and market depth.

[2299] - For clients who have accounts registered outside of Mainland China.

[2300] - For clients who have accounts registered inside Mainland China.

[2301] - For each subscriber the account must generate at least USD 5 in commissions per month to have the monthly fee waived for all users.

[2302] - Services only available for Indian Residents.

[2303] - Available as a fee waived service for clients registered in the countries and region of China, India, South Korea, Thailand, Vietnam, Malaysia and Singapore.

[2304] - For residents of Australia and New Zealand, the prices are in AUD.

[2305] - Hong Kong Level 1 fee waived data is available to clients who have accounts registered outside of Mainland China, and have activated Hong Kong Securities/Derivatives trading permissions.

[2306] - For non-Korean residents only.

[2307] - Includes All Indices, Euronext Cash Level 2, Oslo Bors Cash Level 2, and Level 1 data for Euronext Equities and Index Derivatives.

[2308] Disclosures

[2309] Non-Professional Subscriber - A "Non-professional Subscriber" is any natural person (the definition of a natural person excludes corporations, trusts, organizations, institutions and partnership accounts) whom a market data vendor has determined qualifies as a "Nonprofessional Subscriber" and who is not:

[2310] - Registered or qualified with: the Securities and Exchange Commission, the Commodities Futures Trading Commission, any state securities agency, any securities exchange or association, or any commodities or futures contract market or association, nor

[2311] - Engaged as an "investment advisor" as that term is defined in Section 201(11) of the Investment Advisor's Act of 1940 (whether or not registered or qualified under that Act), nor

[2312] - Employed by a bank or another organization that is exempt from registration under Federal and/or state securities laws to perform functions that would require him or her to be so registered or qualified if he or she were to perform such functions for an organization not so exempt.

[2313] Any person who does meet the above criteria (a, b, & c) is considered a Professional Subscriber.

[2314] - See additional [notes on market data pricing](javascript:void(0);).

[2315] Market Data Pricing

[2316] Notes:

[2317] - Accounts will be assessed a separate market data subscription fee for each user that subscribes to data. Subscriptions are charged on a per username basis and subscriptions cannot be shared between usernames even if they are on the same account.

[2318] - Customers without enough cash to pay market data fees will have positions liquidated to cover the fees. Those customers without enough equity to pay market data fees will have their remaining equity applied to the market data fees, and then the account will be closed.

[2319] - Partial month subscriptions will be charged at the full month's rate.

[2320] - Requests to unsubscribe to market data which are received after midnight ET will be processed with an effective date of the following day.

[2321] - There is no cap on the quantity of market data lines allocated per customer.

[2322] - Market data for Advisors and Brokers is calculated based on aggregate commissions and equity for all accounts, and all accounts receive the same number of market data lines.

[2323] - Advisors and Brokers without any funds in their master account to cover their market data fees will have their market data turned off until there are funds in the master account to cover market data fees.

[2324] - Trading accounts with less than USD 500 (or non-USD equivalent) in equity will have their market data turned off. In the event market data is turned off, the account equity must be increased to USD 500 (or non-USD equivalent) before market data is re-enabled.

[2325] - Residents of Chicago, IL will be subject to a Chicago Personal Property Tax on select research subscriptions. For additional information, please refer to the following link [ Chicago Personal Property Tax](https://www.ibkrguides.com/kb/article-2964.htm).

[2326] - Residents of Connecticut will be subject to a Connecticut Sales Tax on research and market data subscriptions. For additional information, please refer to the following link [Connecticut Sales and Use Tax](https://www.ibkrguides.com/kb/article-2973.htm).

[2327] - Sales tax and/or VAT is charged when applicable based on account's local jurisdiction.

[2328] - All data is provided by Global Financial Information Services GmbH.

[2329] - Value-Added Tax (VAT), Goods and Service Tax (GST) or other consumption taxes will be separately applied to commissions and services, where applicable, based on the prevailing rates.

# Part 14. Margin Trading | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/trading/margin.php
- Text taken from: the page's `main` element
- Paragraphs 2330–2361

## Margin Trading

(Image: https://www.interactivebrokers.co.uk/images/web/hero-margin.jpg)

### Margin Trading Overview

[2330] - [What is Margin Trading?](https://www.interactivebrokers.co.uk/en/trading/margin.php#what-is-margin-trading)

[2331] - [Benefits of a Margin Trading Account](https://www.interactivebrokers.co.uk/en/trading/margin.php#benefits-margin-trading)

[2332] - [Understand the Risks of Margin Trading](https://www.interactivebrokers.co.uk/en/trading/margin.php#understand-risk-margin-trading)

[2333] - [How Trading Securities on Margin Works](https://www.interactivebrokers.co.uk/en/trading/margin.php#securities-margin-trading)

[2334] - [Margin Education Course on Traders' Academy](https://www.interactivebrokers.co.uk/en/trading/margin.php#margin-education-course)

[2335] [

(Image: https://www.interactivebrokers.co.uk/images/web/margin-thumbnail-margin-infographic.jpg (alternative text: Infographic: What is Margin Trading))

### What is Margin Trading?

[2336] There are two margin definitions. The term Securities margin refers to borrowing money to purchase stock. However, commodities margin involves putting in your own cash as collateral for the contract.

[2337] [View Infographic](https://www.interactivebrokers.co.uk/en/trading/margin-infographic.php)

### Benefits of a Margin Trading Account

(Image: https://www.interactivebrokers.co.uk/images/web/icon-margin-leverage.svg (alternative text: Leverage Assets))

[2338] Use the cash or securities in your brokerage account as leverage to increase your buying power.

(Image: https://www.interactivebrokers.co.uk/images/web/icon-margin-loan.svg (alternative text: Access Funds))

[2339] Get one of the best margin rates in the industry.1

(Image: https://www.interactivebrokers.co.uk/images/web/icon-margin-diversify.svg (alternative text: Enable Account for Short Selling))

[2340] Diversify trading strategies with short selling, options and futures contracts, or currency trading.

(Image: https://www.interactivebrokers.co.uk/images/web/icon-margin-borrow.svg (alternative text: Get a Line of Credit))

[2341] Borrow against a margin account at any time and repay the loan on your own schedule.

### Understand the Risks of Margin Trading

[2342] Margin borrowing is only for experienced investors with high risk tolerance. You may lose more than your initial investment.

[2343] Before trading on margin, understand the following risks

[2344] - Trading losses may be greater than the value of the initial investment

[2345] - Leveraged investments create a greater potential risk of loss

[2346] - Additional costs from margin interest charges

[2347] - Potential margin calls or liquidation of securities

### How Trading Securities on Margin Works

###### Rules-based vs. Risk-based Margin

[2348] Margin models determine the type of brokerage accounts you open and the type of financial instruments you may trade. Trading on margin uses two key methodologies: rules-based and risk-based margin.

[2349] - In rules-based margin systems, your margin obligations are calculated by a defined formula and applied to each marginable product. This is the more common type of margin strategy used by securities traders.

[2350] - In risk-based margin systems, margin calculations are based on the risk inherent in your trading portfolio. The positions in your account are evaluated, including any hedged positions that decrease potential risk, and based on their risk profile, used to create your margin requirements.

(Image: https://www.interactivebrokers.co.uk/images/web/ig-chart-trading-margin-50-shares.png (alternative text: Example profit / loss on stock trade using margin))

[2351] Example profit / loss on stock trade using margin: Bought 100 shares @ $40 (50 shares with cash and 50 shares on margin)

### Margin Education Course on Traders' Academy

###### Introduction to Margin Trading

[2352] This course is designed to help investors understand margin basics, including different types of margin accounts, margining methods, and margin requirements, plus how to monitor margin on both Trader Workstation (TWS) and IBKR Mobile.

[2353] Trading on margin is only for sophisticated traders. You may lose more than your initial investment.

[2354] - Introduction to Margin

[2355] - Monitoring Margin in TWS

[2356] - Looking at Margin on IBKR Mobile

[2357] [Take Introduction to Margin Trading](https://ibkrcampus.eu/trading-course/introduction-to-margin/)

(Image: https://www.interactivebrokers.co.uk/images/web/IBKRCampus_TradersAcademy_logo-white.svg (alternative text: IBKR Campus Traders' Academy Logo))

(Image: https://www.interactivebrokers.co.uk/images/web/futures-traders_1775907056.jpeg (alternative text: Futures trading at IBKR))

### Start trading and investing like a professional today!

[2358] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

[2359] For information on accolades received, [visit our awards page.](https://www.interactivebrokers.co.uk/en/general/awards.php)

[2360] Disclosures

[2361] - According to BrokerChooser's 2026 broker review: [Read the full article](https://brokerchooser.com/broker-reviews/interactive-brokers-review) Interactive Brokers Review 2026. "Interactive Brokers has low trading fees and one of the best margin rates in the industry."

# Part 15. Margin Rates and Financing | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/trading/margin-rates.php
- Text taken from: the page's `main` element
- Paragraphs 2362–2478

## Margin Rates and Financing

(Image: https://www.interactivebrokers.co.uk/images/web/hero-margin.jpg)

### Margin Rates & Financing

[2362] [Margin Rates](https://www.interactivebrokers.co.uk/en/trading/margin-rates.php) [Benchmark Rates](https://www.interactivebrokers.co.uk/en/trading/margin-benchmarks.php) [Calculations](https://www.interactivebrokers.co.uk/en/trading/margin-calculation-details.php) [IBKR Share CFDs](https://www.interactivebrokers.co.uk/en/trading/ibkr-share-cfds.php) [IBKR Index & Oil CFDs](https://www.interactivebrokers.co.uk/en/trading/ibkr-index-cfds.php) [IBKR Forex CFDs](https://www.interactivebrokers.co.uk/en/trading/ibkr-forex-cfds.php) [IBKR Metal CFDs](https://www.interactivebrokers.co.uk/en/trading/ibkr-index-metals.php)

[2363] - [Calculate Blended Rate Charged on Margin Loan](https://www.interactivebrokers.co.uk/en/trading/margin-rates.php#interest-schedule)

### "Interactive Brokers has low trading fees and one of the best margin rates in the industry."

[2364] [

#### - BrokerChooser | April 7, 2026

### Interest Charged on Margin Loans [View Examples](https://www.interactivebrokers.co.uk/en/accounts/fees/interestCharged_Examples.php)

[2365] When calculating rates, keep in mind that IBKR uses a blended rate based on the tiers below. For example, for a balance over USD 1,000,000, the first 100,000 is charged at the Tier I rate, the next 900,000 at the Tier II rate, etc. When determining the quoted spread, IBKR will use the set benchmark rate or a benchmark rate of 0 for all benchmark rates less than 0.

[2366] IBKR accrues interest on a daily basis and posts actual interest monthly on the third business day of the following month.

[2367] Interest tiers may change without prior notice to clients. These adjustments are made periodically to account for fluctuations in currency rates.

###### Estimate Interest Charged on Margin Loans

###### Enter Balance

###### Currency

[2368] USD AED AUD CAD CHF CNH CZK DKK EUR GBP HKD HUF ILS INR JPY KRW MXN NOK NZD PLN RON SAR SEK SGD TRY ZAR Calculate Blended Rate

[2369] Enter your total loan amount (without the negative sign) to estimate your interest charge.

[2370] Your blended rate for =:

[2371] * IBKR will assess a surcharge of 1% on large loan balances unless otherwise prearranged with IBKR. The 1% surcharge would apply to all balances in the highest tier.

[2372] The interest calculator is based on information that we believe to be accurate and correct, but neither Interactive Brokers LLC nor its affiliates warrant its accuracy or adequacy and it should not be relied upon as such. Neither IBKR nor its affiliates are responsible for any errors or omissions or for results obtained from the use of this calculator.

[2373] BM = Benchmark Rate

[2374] Currency | Tier | Rate Charged:

[2375] USD | 0 ≤ 100,000 | 5.390% (BM + 1.5%)

[2376] 100,000 ≤ 1,000,000 | 4.890% (BM + 1%)

[2377] 1,000,000 ≤ 50,000,000 | 4.640% (BM + 0.75%)

[2378] 50,000,000 ≤ 250,000,000 | 4.390% (BM + 0.5%)1

[2379] > 250,000,000 | 4.390% (BM + 0.5%) 1,2

[2380] AED | 0 ≤ 350,000 | 6.438% (BM + 2.5%)

[2381] 350,000 ≤ 3,500,000 | 5.938% (BM + 2%)

[2382] 3,500,000 ≤ 350,000,000 | 5.438% (BM + 1.5%)

[2383] > 350,000,000 | 5.438% (BM + 1.5%) 2

[2384] AUD | 0 ≤ 150,000 | 6.166% (BM + 1.5%)

[2385] 150,000 ≤ 1,500,000 | 5.666% (BM + 1%)

[2386] 1,500,000 ≤ 75,000,000 | 5.416% (BM + 0.75%)

[2387] 75,000,000 ≤ 300,000,000 | 5.166% (BM + 0.5%) 1

[2388] > 300,000,000 | 5.166% (BM + 0.5%) 1,2

[2389] CAD | 0 ≤ 130,000 | 3.934% (BM + 1.5%)

[2390] 130,000 ≤ 1,300,000 | 3.434% (BM + 1%)

[2391] 1,300,000 ≤ 64,000,000 | 3.184% (BM + 0.75%)

[2392] 64,000,000 ≤ 260,000,000 | 2.934% (BM + 0.5%) 1

[2393] > 260,000,000 | 2.934% (BM + 0.5%) 1,2

[2394] CHF | 0 ≤ 90,000 | 1.500% (BM + 1.5%)

[2395] 90,000 ≤ 900,000 | 1.000% (BM + 1%)

[2396] 900,000 ≤ 46,000,000 | 0.750% (BM + 0.75%)

[2397] 46,000,000 ≤ 180,000,000 | 0.75% (BM + 0.5%) 1

[2398] > 180,000,000 | 0.75% (BM + 0.5%) 1,2

[2399] CNH | 0 ≤ 700,000 | 5.321% (BM + 4%)

[2400] 700,000 ≤ 7,000,000 | 4.321% (BM + 3%)

[2401] 7,000,000 ≤ 350,000,000 | 3.821% (BM + 2.5%)

[2402] > 350,000,000 | 3.321% (BM + 2%) 2

[2403] CZK | 0 ≤ 400,000,000 | 6.935% (BM + 3%)

[2404] > 400,000,000 | 6.935% (BM + 3%) 2

[2405] DKK | 0 ≤ 120,000,000 | 5.132% (BM + 3%)

[2406] > 120,000,000 | 5.132% (BM + 3%) 2

[2407] EUR | 0 ≤ 90,000 | 4.122% (BM + 1.5%)

[2408] 90,000 ≤ 900,000 | 3.622% (BM + 1%)

[2409] 900,000 ≤ 44,000,000 | 3.372% (BM + 0.75%)

[2410] 44,000,000 ≤ 180,000,000 | 3.122% (BM + 0.5%) 1

[2411] > 180,000,000 | 3.122% (BM + 0.5%) 1,2

[2412] GBP | 0 ≤ 80,000 | 5.577% (BM + 1.5%)

[2413] 80,000 ≤ 800,000 | 5.077% (BM + 1%)

[2414] 800,000 ≤ 38,000,000 | 4.827% (BM + 0.75%)

[2415] 38,000,000 ≤ 150,000,000 | 4.577% (BM + 0.5%) 1

[2416] > 150,000,000 | 4.577% (BM + 0.5%) 1,2

[2417] HKD | 0 ≤ 780,000 | 5.391% (BM + 2.5%)

[2418] 780,000 ≤ 7,800,000 | 4.891% (BM + 2%)

[2419] 7,800,000 ≤ 780,000,000 | 4.391% (BM + 1.5%)

[2420] > 780,000,000 | 4.391% (BM + 1.5%) 2

[2421] HUF | 0 ≤ 4,500,000,000 | 10.558% (BM + 5%)

[2422] > 4,500,000,000 | 10.558% (BM + 5%) 2

[2423] ILS | 0 ≤ 80,000,000 | 8.317% (BM + 5%)

[2424] > 80,000,000 | 8.317% (BM + 5%) 2

[2425] INR | All | 8.660% (BM + 3%)

[2426] JPY | 0 ≤ 11,000,000 | 2.726% (BM + 1.5%)

[2427] 11,000,000 ≤ 114,000,000 | 2.226% (BM + 1%)

[2428] 114,000,000 ≤ 5,700,000,000 | 1.976% (BM + 0.75%)

[2429] 5,700,000,000 ≤ 23,000,000,000 | 1.726% (BM + 0.5%) 1

[2430] > 23,000,000,000 | 1.726% (BM + 0.5%) 1,2

[2431] KRW | All | 7.810% (BM + 3.5%)

[2432] MXN | 0 ≤ 2,000,000 | 9.541% (BM + 3%)

[2433] 2,000,000 ≤ 20,000,000 | 8.541% (BM + 2%)

[2434] 20,000,000 ≤ 2,000,000,000 | 8.041% (BM + 1.5%)

[2435] > 2,000,000,000 | 8.041% (BM + 1.5%) 2

[2436] NOK | 0 ≤ 900,000 | 5.999% (BM + 1.5%)

[2437] 900,000 ≤ 9,000,000 | 5.499% (BM + 1%)

[2438] 9,000,000 ≤ 450,000,000 | 5.249% (BM + 0.75%)

[2439] 450,000,000 ≤ 1,800,000,000 | 4.999% (BM + 0.5%) 1

[2440] > 1,800,000,000 | 4.999% (BM + 0.5%) 1, 2

[2441] NZD | 0 ≤ 150,000 | 4.378% (BM + 1.5%)

[2442] 150,000 ≤ 1,500,000 | 3.878% (BM + 1%)

[2443] 1,500,000 ≤ 150,000,000 | 3.628% (BM + 0.75%)

[2444] > 150,000,000 | 3.628% (BM + 0.75%) 2

[2445] PLN | 0 ≤ 70,000,000 | 6.778% (BM + 3%)

[2446] > 70,000,000 | 6.778% (BM + 3%) 2

[2447] RON | All | 8.763% (BM + 3%)

[2448] RUB* | 0 ≤ 660,000,000 | 18.930% (BM + 5%)

[2449] > 660,000,000 | 18.930% (BM + 5%) 2

[2450] SAR | 0 ≤ 350,000 | 6.725% (BM + 2.5%)

[2451] 350,000 ≤ 3,500,000 | 6.225% (BM + 2%)

[2452] 3,500,000 ≤ 350,000,000 | 5.725% (BM + 1.5%)

[2453] > 350,000,000 | 5.725% (BM + 1.5%) 2

[2454] SEK | 0 ≤ 900,000 | 4.017% (BM + 1.5%)

[2455] 900,000 ≤ 9,100,000 | 3.517% (BM + 1%)

[2456] 9,100,000 ≤ 454,000,000 | 3.267% (BM + 0.75%)

[2457] 454,000,000 ≤ 1,820,000,000 | 3.017% (BM + 0.5%) 1

[2458] > 1,820,000,000 | 3.017% (BM + 0.5%) 1,2

[2459] SGD | 0 ≤ 140,000 | 2.903% (BM + 1.5%)

[2460] 140,000 ≤ 1,400,000 | 2.403% (BM + 1%)

[2461] 1,400,000 ≤ 68,000,000 | 2.153% (BM + 0.75%)

[2462] 68,000,000 ≤ 270,000,000 | 1.903% (BM + 0.5%) 1

[2463] > 270,000,000 | 1.903% (BM + 0.5%) 1, 2

[2464] TRY | 0 ≤ 250,000,000 | 41.239% (BM + 5%)

[2465] > 250,000,000 | 41.239% (BM + 5%) 2

[2466] ZAR | 0 ≤ 1,500,000 | 8.761% (BM + 1.5%)

[2467] 1,500,000 ≤ 15,000,000 | 8.261% (BM + 1%)

[2468] 15,000,000 ≤ 1,500,000,000 | 8.011% (BM + 0.75%)

[2469] > 1,500,000,000 | 8.011% (BM + 0.75%) 2

[2470] - A minimum floor of 0.75% will be charged on margin loans. Rates subject to change.

[2471] - May be subject to a 1% surcharge applied to the spread if financing is not pre-arranged.

[2472] NOTES:

[2473] - Due to sanctions imposed by multiple governments, IBKR clients cannot open or close positions on the Moscow Stock Exchange (MOEX) at this time.

[2474] - We do not currently receive pricing data for MOEX listed securities or securities with a MOEX listed component.

[2475] - Any long or short RUB balances in an account auto-convert to USD or EUR, depending on the entity holding an account. Visit our [Knowledge Base](https://www.ibkrguides.com/kb/article-4563.htm) for additional info.

(Image: https://www.interactivebrokers.co.uk/images/web/futures-traders_1775907056.jpeg (alternative text: Futures trading at IBKR))

### Start trading like a professional today!

[2476] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

[2477] Disclosures

[2478] - IBKR may change these rates at any time, in its sole discretion. We will publish the current rates on a best-efforts basis. Interest rates may also vary by program or arrangement, and actual rates charged may be lower than those published due to various circumstances. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker may pay a different amount of margin interest at the election of the client's introducing broker. Clients should contact their introducing broker about the rates that will apply to their accounts.

# Part 16. Interest Rates | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php
- Text taken from: the page's `main` element
- Paragraphs 2479–2600

## Interest Rates

(Image: https://www.interactivebrokers.co.uk/images/web/hero-interest-rates.jpg)

[2479] PRICING

### Interest Rates

[2480] - Why IBKR

[2481] - About Interest Rates

[2482] - Education and Resources

### Earn Interest on Your Instantly Available Cash Balances1

[2483] Clients may earn interest on positive settled cash balances, i.e. uninvested cash in your account. The amount that you earn depends on the blended annual rate for which you are eligible. The blended annual rate is applied to the uninvested cash in your account, while balances below a certain threshold will earn no interest.

#### Rates and Tiers

[2484] The eligible rate payable is based on:

[2485] - The cash balance in your account.

[2486] - The overall value of your account (known as the Net Asset Value or NAV of your account).

[2487] - The currency in which your uninvested cash is held; and

[2488] - The account segment where your uninvested cash is held.

[2489] Clients with a NAV of more than USD 100,000 (or an equivalent value in other currencies) earn an annual rate of 3.577% on their GBP cash balances above GBP 8,000, or 3.38% on their USD cash balances above USD 10,000. Clients with a NAV of less than USD 100,000 (or an equivalent value in other currencies) will receive a lower annual rate, this rate increases the closer your NAV is to USD 100,000. Interest will not be payable on the first GBP 8,000 or USD 10,000 (or the equivalent value in other currencies) of uninvested cash balances. This means that the overall amount of interest payable to you will be a blended rate, i.e., a combination of the rate payable on your cash balance below GBP 8,000 or USD 10,000, and the rate that is payable on balance above those values. For illustration, please see examples in the table below, or for a more accurate estimation please use the calculator provided below.

[2490] If a client's accounts are eligible to earn interest, the balances across multiple Interactive Brokers accounts will not be consolidated. While NAV is aggregated across multiple currencies, the interest is calculated on each currency holding and the USD 10,000 (or the equivalent value in other currencies) threshold, below which no interest is payable, applies to each currency holding.

[2491] An account under the [triparty agreement](https://gdcdyn.interactivebrokers.com/Universal/servlet/Registration_v2.formSampleView?formdb=3207) carried by IBLLC has two segments: securities segment and commodities segment. Positions in both segments contribute towards the NAV; however, the interest is payable only on the uninvested cash in the securities segment. A sweep functionality can be used to transfer excess funds from commodities segment into the securities segment and vice versa. This can be applied each time or through an auto-sweep.

#### Examples for USD Balances

[2492] NAV adjusted blended annual interest rates based on 3.38% interest paid on USD cash balances above USD 10,000:

[2493] 3.38% | Blended Annual Rate Paid (USD)

[2494] Account Cash Balance (USD) | NAV 50k | NAV 90k | NAV > 100k

[2495] 1,000,000 | # | # | #

[2496] 100,000 | # | # | #

[2497] 50,000 | # | # | #

[2498] 25,000 | # | # | #

[2499] 0 - 10,000 | 0% | 0% | 0%

#### Interest Rate Calculator

[2500] Please use the Interest Rate Calculator below to check the estimated rate for different NAVs, cash balances and currencies.

#### Calculate the Approximate Interest Paid on Positive Cash Balances

##### Cash Balance

##### NAVNet Asset Value

##### Currency

[2501] USD AED AUD CAD CHF CNH CZK DKK EUR GBP HKD HUF ILS INR JPY KRW MXN NOK NZD PLN RON RUB SAR SEK SGD TRY ZAR Calculate Blended Rate

[2502] Enter your positive cash balance and net asset value to calculate the approximate blended interest rate.

[2503] Your blended rate for :

[2504] The Interest Rate Calculator uses interest rates as of the previous trading day.* The calculator provides projected annual earnings and the applicable interest rate based on the cash balance and Net Asset Values inserted. The estimate included in the Interest Paid column is a gross amount and does not account for taxes that may be due based on individual client circumstances. This calculator is intended as an illustration of the current interest rate and tiers and is not a reliable indicator of future performance as rates are variable and may change throughout the year.

[2505] * Interest rates are calculated based on IBKR Benchmark Rates. For more information, see [IBKR Benchmark Rates](https://www.interactivebrokers.co.uk/en/pricing/reference-benchmark-rates-int.php).

### How Much Interest is Your Broker Paying You?

#### GBP Interest Rate Comparison (Examples)

[2506] Scenario | Interactive Brokers | Interactive Investor | Saxo | AJ Bell | Hargreaves Lansdown | Freetrade | Swiss Quote | Degiro

[2507] NAV = £20,000 Cash = £5,000 | 0.000% | 0.800% | 0.000% | 0.299% | 1.050% | 0.199% | 0.000% | 0.000%

[2508] NAV = £80,000 Cash = £20,000 | 1.794% | 0.800% | 0.585% | 0.075% | 1.050% | 0.050% | 0.000% | 0.000%

[2509] NAV = £320,000 Cash = £80,000 | 2.691% | 1.025% | 0.731% | 0.019% | 1.238% | 0.012% | 0.000% | 0.000%

[2510] Rates as of September 18, 2026. Source: home.saxo (Classic account) with more information here: https://www.home.saxo/campaigns/interest-rates-cal (rates shown may vary according to your country of residence), ii.co.uk, ajbell.co.uk, hl.co.uk, freetrade.io, swissquote.com, degiro.com/uk 'N/A' was used when no primary source for the offered rates could be found. In some cases, the broker does not support cash balances in the currency. In others, the broker likely offers 0%, but does not advertise it.

#### USD Interest Rate Comparison (Examples)

[2511] Scenario | Interactive Brokers | Interactive Investor | Saxo | AJ Bell | Hargreaves Lansdown | Freetrade | Swiss Quote | Degiro

[2512] NAV = $20,000 Cash = $5,000 | 0.000% | 0.250% | 0.000% | N/A | N/A | N/A | 0.000% | 0.000%

[2513] NAV = $80,000 Cash = $20,000 | 1.352% | 0.450% | 0.637% | N/A | N/A | N/A | 0.000% | 0.000%

[2514] NAV = $320,000 Cash = $80,000 | 2.958% | 0.600% | 0.796% | N/A | N/A | N/A | 0.000% | 0.000%

[2515] Rates as of September 18, 2026. Source: home.saxo (Classic account) with more information here: https://www.home.saxo/campaigns/interest-rates-cal (rates shown may vary according to your country of residence), ii.co.uk, ajbell.co.uk, hl.co.uk, freetrade.io, swissquote.com, degiro.com/uk 'N/A' was used when no primary source for the offered rates could be found. In some cases, the broker does not support cash balances in the currency. In others, the broker likely offers 0%, but does not advertise it.

#### Global Interest Rates for Accounts with a NAV Greater than USD 100,000

[2516] - Interactive Brokers pays interest on uninvested cash balances in a range of global currencies, not just GBP and USD. As with GBP and USD, if your account has a NAV of less than USD 100,000 (or an equivalent value in other currencies), you will receive a lower rate. Please use the calculator for a more accurate estimate in your currency of interest.

[2517] - Interactive Brokers may change these rates at any time, in its sole discretion. We will publish the current rates on a best-efforts basis.

[2518] - For accounts holding credit balances in currencies carrying a negative interest rate (APR – Annual Percentage Rate), the negative rate will be applied to accounts with balances of at least USD 50,000 (or equivalent), but smaller credit balances will not be charged the negative rate.

[2519] BM = IBKR Benchmark Rate. For more information, see [IBKR Benchmark Rates](https://www.interactivebrokers.co.uk/en/pricing/reference-benchmark-rates-int.php).

[2520] | Currency | Tier | Rate Paid for Accounts with a NAV Greater than USD 100,000 (or an equivalent value in other currencies)

[2521] USD | 0 ≤ 10,000 | 0%

[2522] > 10,000 | 3.390% (BM - 0.5%)

[2523] AED | 0 ≤ 35,000 | 0%

[2524] > 35,000 | 3.188% (BM - 0.75%)

[2525] AUD | 0 ≤ 15,000 | 0%

[2526] 15,000 ≤ 150,000 | 4.166% (BM - 0.5%)

[2527] > 150,000 | 4.416% (BM - 0.25%)

[2528] CAD | 0 ≤ 13,000 | 0%

[2529] > 13,000 | 1.934% (BM - 0.5%)

[2530] CHF | 0 ≤ 100,000 | 0%

[2531] > 100,000 | -0.404% (BM - 0.25%)

[2532] CNH | 0 ≤ 70,000 | 0%

[2533] > 70,000 | 0.50%

[2534] CZK | 0 ≤ 250,000 | 0%

[2535] > 250,000 | 1.935% (BM - 2%)

[2536] DKK | 0 ≤ 75,000 | 0%

[2537] > 75,000 | 1.632% (BM - 0.5%)

[2538] EUR | 0 ≤ 10,000 | 0%

[2539] > 10,000 | 2.122% (BM - 0.5%)

[2540] GBP | 0 ≤ 8,000 | 0%

[2541] > 8,000 | 3.577% (BM - 0.5%)

[2542] HKD | 0 ≤ 78,000 | 0%

[2543] > 78,000 | 2.141% (BM - 0.75%)

[2544] HUF | 0 ≤ 3,500,000 | 0%

[2545] > 3,500,000 | 2.558% (BM - 3%)

[2546] ILS | All | 0%

[2547] INR | All | 0%

[2548] JPY | 0 ≤ 5,000,000 | 0%

[2549] > 5,000,000 | 0.976% (BM - 0.25%)

[2550] KRW | 0 ≤ 12,000,000 | 0%

[2551] > 12,000,000 | 2.810% (BM - 1.5%)

[2552] MXN | 0 ≤ 200,000 | 0%

[2553] > 200,000 | 2.541% (BM - 4%)

[2554] NOK | 0 ≤ 100,000 | 0%

[2555] > 100,000 | 2.499% (BM - 2%)

[2556] NZD | 0 ≤ 15,000 | 0%

[2557] > 15,000 | 0.378% (BM - 2.5%)

[2558] PLN | 0 ≤ 400,000 | 0%

[2559] > 400,000 | 1.778% (BM - 2%)

[2560] RON | 0 ≤ 50,000 | 0%

[2561] > 50,000 | 3.763% (BM - 2%)

[2562] RUB | All | 0%

[2563] SAR | 0 ≤ 35,000 | 0%

[2564] > 35,000 | 3.475% (BM - 0.75%)

[2565] SEK | 0 ≤ 110,000 | 0%

[2566] > 110,000 | 2.017% (BM - 0.5%)

[2567] SGD | 0 ≤ 14,000 | 0%

[2568] > 14,000 | 0.403% (BM - 1%)

[2569] TRY | 0 ≤ 250,000 | 0%

[2570] > 250,000 | 5%

[2571] ZAR | 0 ≤ 150,000 | 0%

[2572] > 150,000 | 6.261% (BM - 1%)

[2573] NOTES:

[2574] - Due to sanctions imposed by multiple governments, IBKR clients cannot open or close positions on the Moscow Stock Exchange (MOEX) at this time.

[2575] - We do not currently receive pricing data for MOEX listed securities or securities with a MOEX listed component.

[2576] - Any long or short RUB balances in an account auto-convert to USD or EUR, depending on the entity holding an account. Visit our [Knowledge Base](https://www.ibkrguides.com/kb/article-4563.htm) for additional info.

### About Interest Rates

[2577] Interest refers to the cost paid for borrowing money or the payment made for using someone else’s money. Interest is usually expressed as a percentage of the amount borrowed or invested and is calculated over a certain period (e.g., daily, monthly, annually).

[2578] - Borrowing money: If you borrow money from a financial institution, the firm charges you interest as a fee for allowing you to use that money. As a simple example, if you borrow USD 1,000 at 5% interest annually for a term of one year, you would be obligated to repay the lender USD 1,050, or the original USD 1,000 you borrowed plus the USD 50 cost of borrowing the USD 1,000 for a year.

[2579] - Paying for the use of money: Clients with a NAV of more than USD 100,000 (or an equivalent value in other currencies) earn an annual rate of interest on their USD cash balances above USD 10,000. Clients with a NAV of less than USD 100,000 (or an equivalent value in other currencies) will receive a lower annual rate, this rate increases the closer your NAV is to USD 100,000. Interest will not be payable on the first USD 10,000 (or the equivalent value in other currencies) of uninvested cash balances. As a simple example, if your account has a NAV of USD 100,000 (and is eligible to receive interest), you have a USD 10,000 in uninvested cash, and the interest rate paid is 3.83% annually, your balance would be USD 10,383 (your USD 10,000 plus the USD 383 paid for using your cash) at the end of one year, assuming you did not make any withdraw of the USD 10,000 during the year.

[2580] In both cases, interest is an incentive to lend or borrow and reflects the time value of money—meaning money today is worth more than the same amount in the future.

#### Additional Information

[2581] Interest accrues daily. IBKR posts the interest payments on a monthly basis on the third business day of the following month. IBKR uses a blended rate based on the tiers. The tiers on which interest rates are based are subject to change without prior notification.

[2582] For balances held in CHF, JPY or RUB, IBKR may apply an effective negative rate to long balances held. The negative rate applied to accounts holding these currencies is the same regardless of account size. For other currencies in which the effective rate is less than zero, the interest paid is 0%.

[2583] Clients holding large cash positions with both substantial long and short balances may benefit from a special cash investment program offered by IBKR that utilises forex exchange transactions known as FX swaps.

[2584] Eligible IBKR clients can subscribe to an auto-swap program that authorises IBKR to execute transactions systematically in the foreign exchange market. These transactions can improve the overall interest rate benefits/costs for clients with large long/short positions in a multi-currency account. This program offers no benefit to accounts with a single currency or accounts with all currency balances that are either long or short.

[2585] A foreign exchange ("FX") swap is a transaction strategy wherein one enters into a currency trade for one value date (typically the date following the trade date, in FX jargon, 'Tomorrow', or 'TOM') and reverses the transaction on the subsequent date (typically, trade date + 2 days, or 'NEXT'). The price differential between the two transactions represents the interbank differential of the two currencies' independent yield curves. The FX swap market, also called an FX roll, is a very rate efficient market. Qualifying clients may benefit from a netting effect on their pre-trade balances are combined with the transaction proceeds. The investor's cash is invested via the swap market, typically with 2-10 bps spreads per currency, rather than being held in IBKR's default mechanisms for coding and protecting client cash.

[2586] This strategy is considered a sophisticated investment strategy. It is only available to qualifying investors with cash balances of at least 10M USD or equivalent and those with a "professional" categorisation in the UK, EU, and most regulatory jurisdictions across the Asia-Pacific. In the US, investors must qualify as an Eligible Contract Participant (ECP) to enroll in the program.

[2587] For more information please contact our swaps desk at [FXSwaps@IBKR.com](mailto:FXSwaps@IBKR.com) or refer to our [FAQs](https://www.ibkr.com/faq?id=35784865) or [Knowledge Base](https://www.ibkrguides.com/kb/article-2815.htm).

### Interactive Brokers’ Interest Education and Resources

[2588] Interest refers to the cost paid for borrowing money or the payment made for using someone else’s money. Interest is usually expressed as a percentage of the amount borrowed or invested and is calculated over a certain period (e.g., daily, monthly, annually). Traders’ Academy by Interactive Brokers provides complimentary resources to help you understand the role of interest in financial services.

#### Featured Lesson

##### Introduction to Monetary Policy

[2589] This brief lesson covers how monetary policy regulates money supply and economic growth.

[2590] [View Lesson](https://www.interactivebrokers.eu/campus/trading-lessons/introduction-to-monetary-policy/ )

#### Additional Resources

[2591] [Interest Rate](https://www.interactivebrokers.eu/campus/glossary-terms/interest-rate)

[2592] [Accrued Interest](https://www.interactivebrokers.eu/campus/glossary-terms/accrued-interest)

[2593] [Short Interest](https://www.interactivebrokers.eu/campus/glossary-terms/short-interest)

[2594] [Interest Rate Risk](https://www.interactivebrokers.eu/campus/glossary-terms/interest-rate-risk)

[2595] [Real Interest Rate](https://www.interactivebrokers.eu/campus/glossary-terms/real-interest-rate)

[2596] [Variable Interest Rate](https://www.interactivebrokers.eu/campus/glossary-terms/variable-interest-rate)

[2597] [Interest Benchmark Definitions](https://www.ibkrguides.com/kb/article-974.htm)

#### FAQs About Interest Rates

[2598] Disclosures

[2599] - IBKR may change these rates at any time, in its sole discretion. We will publish the current rates on a best-efforts basis. Interest rates may also vary by program or arrangement. Restrictions apply. The published rates are for direct clients of IBKR. Clients introduced through another broker may receive a different amount of interest (or no interest) at the election of the client’s introducing broker. Clients should contact their introducing broker about the rates that will apply to their account.

[2600] - Clients may earn interest on positive settled cash balances. If you fund before your account is approved, you may earn interest on cash in your account before your account is opened. Deposits will be returned without interest to applicants who are rejected.

# Part 17. Products ETF Trading | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/trading/products-etfs.php
- Text taken from: the page's `main` element
- Paragraphs 2601–2677

## Products ETF Trading

(Image: https://www.interactivebrokers.co.uk/images/web/hreo-products-full-width.png?v=d599e4a1aa3323901f26d6a49b0f4c52 (alternative text: Products section hero))

[2601] PRODUCTS

### Trade ETFs Globally from a Single Screen

[2602] - [Search ](https://www.interactivebrokers.co.uk/en/trading/products-exchanges.php)

[2603] - [Stocks](https://www.interactivebrokers.co.uk/en/trading/products-stocks.php)

[2604] - [ETFs](https://www.interactivebrokers.co.uk/en/trading/products-etfs.php)

[2605] - [Options](https://www.interactivebrokers.co.uk/en/trading/products-options.php)

[2606] - [Futures/FOPs](https://www.interactivebrokers.co.uk/en/trading/products-futures.php)

[2607] - [Spot Currencies](https://www.interactivebrokers.co.uk/en/trading/products-spot-currencies.php)

[2608] - [CFDs](https://www.interactivebrokers.co.uk/en/trading/products-cfds.php)

[2609] - [Metals](https://www.interactivebrokers.co.uk/en/trading/products-metals.php)

[2610] - [Bonds](https://www.interactivebrokers.co.uk/en/trading/products-bonds.php)

[2611] - [Mutual Funds](https://www.interactivebrokers.co.uk/en/trading/products-mutual-funds.php)

### The IBKR Advantage

[2612] - £3/€3 per trade for Western European ETFs with no added spreads, account minimums or platform fees

[2613] - Low commissions on US ETFs with commissions just USD 0.0005 to USD 0.0035 per share with IB SmartRoutingSM

[2614] - "Fee waived" no transaction fee (NTF) program for ETFs

[2615] - Trade ETFs globally on 90+ market centers

[2616] - Lowest financing rates in the industry

[2617] - Professional trading platforms, order types, and tools

[2618] - Transparent shortable inventory and pricing

[2619] - Fractional Shares let you invest regardless of share price

[2620] - Earn extra income on your fully paid shares

[2621] - Why IBKR

[2622] - About ETFs

### Exchange-Traded Funds (ETFs)

[2623] Interactive Brokers’ "fee waived" no transaction fee (NTF) program offers over 90 exchange-traded funds (ETFs) that reimburse clients for commissions paid on ETF shares held for at least 30 days.

[2624] [See Our No Transaction Fee ETFs](https://www.interactivebrokers.co.uk/en/trading/commission-free-etfs-mkt.php)

(Image: https://www.interactivebrokers.com/images/web/etfs-logo-kraneshares.png (alternative text: KraneShares))

(Image: https://www.interactivebrokers.com/images/web/etfs-logo-pimco.png (alternative text: PIMCO))

### Lower Costs to Maximize Returns1

#### ETFs Commissions

[2625] [View Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php)

[2626] Low Commissions

[2627] £3/€3 per trade for Western European ETFs

[2628] USD 0.0005 to USD 0.0035 per share for US ETFs

[2629] [View Commissions](https://www.interactivebrokers.co.uk/en/pricing/commissions-stocks.php)

#### Lowest Financing Rates in the Industry2

[2630] [View Margin Rates](https://www.interactivebrokers.co.uk/en/trading/margin-rates.php)

[2631] 4.38% - 5.38%

[2632] Interest Charged for Margin Loans

[2633] [View Margin Rates](https://www.interactivebrokers.co.uk/en/trading/margin-rates.php)

#### Earn Interest at Competitive Rates3

[2634] [Compare Interest Rates](https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php)

[2635] Up to USD 3.38%

[2636] on instantly available cash

[2637] [Compare Interest Rates](https://www.interactivebrokers.co.uk/en/accounts/fees/pricing-interest-rates.php)

#### Trading Technology

[2638] - Free Access to all IBKR's trading platforms

[2639] - Free real-time streaming data on all US-listed stocks

[2640] - IB SmartRoutingSM

[2641] - IBKR APIs

#### Additional Plan Benefits

[2642] - No minimums for general investment accounts

[2643] - No inactivity fees

[2644] - No added spreads, ticket charges or platform fees

[2645] - No recurring fees

[2646] Interactive Brokers offers low, simple ETF pricing on the most active European exchanges. We are simplifying our pricing so you know the cost before you invest. Commissions on Western European ETFs is just €3/£3 per trade for typical trade sizes. For larger trades (those over €6000/£6000) the cost is .05% of trade value.

[2647] IB SmartRoutingSM helps support best execution by searching for the best available prices for stocks, options and combinations across exchanges and dark pools.

[2648] [Learn about SmartRoutingSM](https://www.interactivebrokers.co.uk/en/trading/smart-routing.php)

(Image: https://www.interactivebrokers.co.uk/images/dam/device-interface/ibkr-destop-laptop-device.png (alternative text: IBKR Desktop Laptop Device))

### Professional Trading Platforms, Order Types, and Tools

[2649] Powerful, [award-winning trading platforms](https://www.interactivebrokers.co.uk/en/general/awards.php) and tools for managing your portfolio. Available on desktop, mobile apps, and web.

[2650] [See Our Trading Platforms](https://www.interactivebrokers.co.uk/en/trading/trading-platforms.php)

[2651] 100+ order types, algos and tools – from limit orders to complex algorithmic trading – help you execute any trading strategy.

[2652] [See Our Order Types, Algos and Tools](https://www.interactivebrokers.co.uk/en/trading/ordertypes.php)

[2653] Use a full suite of professional trading tools to help make better decisions and manage your portfolio. Spot market opportunities with Advanced Market Scanners and analyze your portfolio with Risk Navigator.

[2654] [See Our Trading Tools](https://www.interactivebrokers.co.uk/en/trading/features-in-focus.php)

[2655] Fundamentals Explorer provides comprehensive, worldwide fundamentals data on over 30k companies, shows more than 300 data points per company, has more than 80 sources for newswires and reports and features 5.5k+ analyst ratings from TipRanks.

[2656] [See Our Fundamentals Explorer](https://www.interactivebrokers.co.uk/en/trading/fundamentals-explorer.php)

[2657] Align your investments with what you care about most. Use the Impact Dashboard to identify and invest in companies that share your values, and use ESG scores from LSEG to make investment decisions based on more than just financial factors.

[2658] [Learn About Sustainable Investing](https://www.interactivebrokers.co.uk/en/trading/sustainable-investing.php)

[2659] For information on accolades received, [visit our awards page.](https://www.interactivebrokers.co.uk/en/general/awards.php)

(Image: https://www.interactivebrokers.co.uk/images/web/buy-sell-etfs.jpg (alternative text: ETF trading screen on mobile device))

### What Are ETFs?

[2660] Exchange-traded funds (ETFs) are investment funds that trade on stock exchanges like an individual stock. Each ETF typically holds a diversified portfolio of assets such as stocks, bonds, or commodities, and is designed to track the performance of a specific index, sector, or theme.

### Why Invest in ETFs?

[2661] ETFs offer a cost-effective way to build a diversified portfolio.

[2662] Key benefits include:

#### Low Cost

[2663] ETFs will generally have lower fees than mutual funds.

#### Diversification

[2664] A single ETF can provide exposure to dozens or hundreds of securities.

#### Liquidity

[2665] ETFs can be bought and sold throughout the trading day at market prices.

#### Transparency

[2666] Most ETFs disclose holdings daily, so investors know what they own.

[2667] However, ETFs (like all financial products) have risks such as:

[2668] - Market Risk: Like stocks, ETFs can lose value due to changes in market conditions, interest rates, or economic factors.

[2669] - Tracking Error: Some ETFs may not perfectly mirror the performance of their target index due to fees, trading costs, or replication methods.

[2670] - Liquidity Risk: Not all ETFs are highly traded. Lower trading volume can lead to wider bid-ask spreads or price inefficiencies.

[2671] - Product Complexity: Leveraged, inverse, or synthetic ETFs carry unique risks that may not suit all investors.

[2672] - Currency & Regional Risks: International ETFs may be affected by currency fluctuations or geopolitical events.

(Image: https://www.interactivebrokers.co.uk/images/web/stocks-team_1387577567.jpg (alternative text: Stock and ETF trading at IBKR))

### Start trading like a professional today!

[2673] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

[2674] Disclosures

[2675] - Lower investment costs will increase your overall return on investment, but lower costs do not guarantee that your investment will be profitable.

[2676] - According to StockBrokers.com Interactive Brokers Review: [Read the full article](https://www.stockbrokers.com/review/interactivebrokers) Online Broker Reviews, January 28, 2026. "The industry’s cost leader: Interactive Brokers continues to set the benchmark for cost efficiency, offering margin rates and high yields on idle cash that consistently outperform the competition." View our [margin rates](https://www.interactivebrokers.co.uk/en/whyib/low_cost.php) for more information.

[2677] - Share prices as of November 11, 2025.

# Part 18. PRIIPs regulation

- URL: https://www.interactivebrokers.com/support/faq/content/priips-regulation-1136192471
- Text taken from: the page's `article` element
- Paragraphs 2678–2730

#### Overview

[2678] - The Packaged Retail and Insurance-based Investment Products ("PRIIP") Regulation became applicable on 1 January 2018 (the "Regulation").

[2679] - PRIIPs products include ETFs, options, futures, Contract for Difference (CFDs), and structured products.

[2680] - PRIIP manufacturers are required to prepare Key Information Documents ("KIDs") and persons advising or selling PRIIPs are required to provide these to retail investors based in the European Economic Area (EEA) and the United Kingdom (UK). Information in the KID aims to enable those investors to better understand and compare PRIIP products.

[2681] - As a broker, we are required to block trading in a PRIIP if a KID is not available.

[2682] What is a KID?

[2683] - The KID is a 3-page document that contains important details of the PRIIP product including general description, cost, risk reward profile and certain performance scenarios.

[2684] Who is the regulation applicable to?

[2685] - The Regulation applies to both PRIIPs manufacturers and distributors. The responsibility to create and maintain the document falls to the PRIIP product manufacturer. However, any distributor or financial intermediary that sells or provides advice about PRIIPs to a retail investor, or receives a buy order for a PRIIP from a retail investor, must provide the investor with a KID. This also applies to execution-only, online environments.

[2686] Who should receive a KID?

[2687] - KIDs must be made available to retail investors domiciled in the EEA and the UK prior to investing in a PRIIP. If no KID is available from the manufacturer, the PRIIP will be restricted from trading for EEA and UK retail clients. We are required to make KIDs available to clients via our platforms. Clients however are not required to access or acknowledge them prior to trading; you may elect to view the KID for a particular product but are not required to do so.

[2688] - Generally, KIDs must be provided in an official language of the country in which a client is resident.

[2689] - However, our clients have agreed to receive communications in English, and therefore if a KID is available in English all EEA and UK clients can trade the PRIIP product regardless of their country of residence.

[2690] - If a KID is not available in English, but one is available in another language, German for example, the PRIIP can only be traded by retail clients who are citizens of, or resident in countries where that language is an official language, in this example Germany, Austria, Belgium, Luxembourg and Liechtenstein.

#### Special Cases

[2691] Special Case – US ETFs

[2692] U.S. clients are not impacted by PRIIPs, so the issuers of U.S. listed ETFs usually do not create KIDs. This means that EEA and UK retail clients do not have access to such products.

[2693] Clients nevertheless may choose to explore other options:

[2694] - Many US ETF issuers have equivalent ETFs issued by their European entities. European-issued ETFs usually have KIDs and are therefore freely tradable.

[2695] - Clients can trade most large US ETFs as CFDs. The CFDs are issued by our European entities and as such have a KID available.

[2696] - Clients may be eligible for re-classification as a professional client, for whom KIDs are not required.

[2697] Please note that the above options are general in nature and do not constitute advice or recommendation on a particular course of action.

#### Client Categorization

[2698] Client Categorization

[2699] - We categorise all individual clients as “Retail” by default as this affords clients the broadest level of protection under the regulartory system. Client who are categorised as “Professional” do not receive the same level of protection as “Retail” but are not subject to the KIDs requirement. As defined in the European and UK rules, “Professional” clients include regulated entities, large clients and individuals who have asked to be re-categorised as “elective professional clients” and meet the regulatory requirements based on their knowledge, experience and financial capability.

[2700] - We provide an online step-by-step process that allows “Retail” to request that their categorisation be changed to “Professional", subject to meeting regulatory criteria of such categorisation.

#### Finding KIDs

[2701] Implications for Interactive Brokers

[2702] - In order to meet the PRIIPs Regulation, where required, IB UK will provide KIDs electronically by means of a website (“PRIIPs KID Landing Page”).

[2703] Where can I find the PRIIPs KID Landing Page?

[2704] - The KIDs can be accessed from our designated PRIIPs KID Landing Page. There are three different ways you can find the KIDs. They are available through our Trader Workstation (“TWS”) system, our website, Client Portal, and our mobile apps (such as IBKR Mobile,

[2705] - IBKR GlobalTrader and on IMPACT).

[2706] 1. Find Through TWS

[2707] - Log into TWS

[2708] - Right click on the symbol of the PRIIP product for which you want the KID.

[2709] - Under Financial Instrument Info select Details.

[2710] 2. Find KIDs through the our website

[2711] - Open the Trading tab and select Exchange Listings.

[2712] - From there, select the product type and the region of the product for which you would like to find the contract information.

[2713] - Select the PRIIP product you would like to see the KID and, navigate to the Quote Details page (below).

[2714] - From the Quote Details page, click the PRIIPs KID 'Log In to View' link, which will lead you to our PRIIPs KID Landing Page after logging in to Client Portal.

[2715] 3. Find KIDs through Client Portal

[2716] - Log into Client Portal.

[2717] - Type the PRIIP instrument name or symbol in the search bar to see the related KID

[2718] - After selecting he Buy or Sell direction, the PRIIPS KID link is visible in the Order Ticket window.

[2719] - Alternatively, you can also access the KID Landing Page by clicking on the Help(?) icon followed by Support Center.

[2720] - In the Information & Tools section, select PRIIPs KID, which will take you to our PRIIPs KID Landing Page.

[2721] 4. Find KIDs through Mobile applications (see example of IBKR Mobile)

[2722] - Log into IBKR Mobile App

[2723] - Select the PRIIP product you wish to trade.

[2724] - On the order entry screen, you can select the PRIIPs Key Information Document.

[2725] 5. Access the PRIIPs KID Landing Page for KIDs prepared by us

[2726] - [PRIIPS Landing Page for Clients of IBIE](https://www.interactivebrokers.ie/cstoolsws/ibgroup.custops.priips/index?symbol=BMW&exchange=IBCFD&isin=&lang=en&ib_entity=IB-IE)

[2727] - P[RIIPS Landing Page for Clients of IBUK](https://www.interactivebrokers.co.uk/cstoolsws/ibgroup.custops.priips/index?symbol=BMW&exchange=IBCFD&isin=&lang=en&ib_entity=IB-UK).

#### CFDs and PRIIPs Restricted Products

[2728] Can I potentially get exposure to a US ETF/other PRIIPs restricted product through a CFD?

[2729] - Yes, as some CFDs are designed to track the performance of underlying assets, including ETFs and other PRIIPs products.

[2730] - If an investor trades a CFD that is designed to track the performance of a U.S. ETF or other PRIIPs product, the investor may be indirectly investing in that underlying asset. This is because the CFD's value is based on the value of the underlying asset, and any gains or losses in the value of the underlying asset is usually reflected in the value of the CFD.

# Part 19. What options do EEA and UK retail clients have for trading ETFs, especially those similar to US ETFs?

- URL: https://www.interactivebrokers.com/support/faq/content/options-eea-uk-retail-clients-691845113
- Text taken from: the page's `article` element
- Paragraphs 2731–2750

[2731] As an EEA or UK retail client, you have several options for trading ETFs, particularly those similar to US ETFs that may be restricted due to regulatory requirements. Here are your main options:

[2732] - European-issued equivalent ETFs:

[2733] - Many larger US ETF issuers offer equivalent ETFs through their European entities.

[2734] - These European-issued ETFs come with the required Key Information Documents (KIDs) and are freely tradable for EEA and UK retail clients.

[2735] - This option allows you to access similar investment strategies to US ETFs while complying with local regulations.

[2736] - Reclassification as a professional client:

[2737] - You may be eligible for reclassification as a professional client, for whom KIDs are not required.

[2738] - This would allow you to trade US ETFs without restrictions.

[2739] - To learn about the eligibility criteria and process, please see: [How can I update my MiFID client category?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/35798873)

[2740] - Once an EEA resident is approved to trade ETFs under PRIIPs as Professional investor there may be an additional permission needed for "Complex or Leveraged Exchange Traded Products" required to trade ETFs or ETNs.

[2741] - Please note that professional client status comes with different levels of regulatory protection, so consider this option carefully.

[2742] - Trading US ETFs as Contracts for Difference (CFDs):

[2743] - You can trade most large US ETFs in the form of Contracts for Difference (CFDs).

[2744] - These CFDs are issued by IBKR's European entities and comply with all KID requirements.

[2745] - This option allows you to speculate on the price movements of US ETFs without directly owning them.

[2746] - It's important to understand why these alternatives are necessary:

[2747] - A Key Information Document (KID) is required for ETFs and certain other investment products when traded by retail clients in the EEA and UK.

[2748] - US ETF issuers typically do not provide KIDs, which results in trading restrictions for EEA and UK retail customers.

[2749] - Due to these restrictions, IBKR is required to block direct trading of US ETFs for retail clients in the EEA and UK.

[2750] Each option has its own considerations, so please review them carefully to determine which best suits your trading needs, circumstances, and eligibility.

# Part 20. Dedicated to Best Price Execution | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/trading/smart-routing.php
- Text taken from: the page's `main` element
- Paragraphs 2751–2767

## Dedicated to Best Price Execution

#### In the below statistics we propose that if all our clients' buy and sell orders were executed each day at the daily VWAP1 for each security and they paid nothing more, then their trading cost would be zero.

#### We compare that to the actual executions, including commissions and regulatory fees our clients paid, and calculate that for November 2026, our clients' total trading cost was 0.023% of trade value (0.023% of trade value over the prior 12-months).

###### November 2026 Trade Stats

[2751] Total Number of Orders | Total Traded Value | Average Trade Size | Net Expense as a Percent of Trade Value

[2752] 29.79 million | $724,890 million | $24,333* | 0.023%

##### IBKR Pro Reg. - NMS Stock Trading Expense Summary

(Image: https://www.interactivebrokers.co.uk/images/web/NMS-Stock-Trading-Expense-Summary-2026-11.png (alternative text: MNS Stock Trading Expense Summary))

[2753] [View Monthly Brokerage Metrics Detail ](https://ndcdyn.interactivebrokers.com/mkt/getFileNew.php?file=latestMetricPR)

### IB SmartRoutingSM

###### IB SmartRoutingSM helps support best execution by searching for the best available prices for stocks, options and combinations across exchanges and dark pools. SmartRouting continuously evaluates changing market conditions and dynamically re-routes all or part of your order, seeking immediate electronic execution. Smart orders can only be routed to the exchanges for which clients have active trading permissions.

### What Other Online Brokers Conveniently Leave Out

[2754] Our results are even more impressive when you consider that other industry-touted statistics don't give you the whole picture. They only discuss the percentage of orders that saw price improvement, and conveniently ignore the percentage of their orders that were dis-improved or had no improvement. In contrast, our statistics are netted, showing the true bottom-line price improvement including all improved, dis-improved and unimproved amounts.

[2755] - Unlike smart routers from other online brokers, IB SmartRoutingSM never routes and forgets about your order. It continuously evaluates fast changing market conditions and dynamically re-routes all or parts of your order seeking to achieve optimal execution and maximize your rebate.

[2756] - IB SmartRoutingSM represents each leg of a spread order independently and submits each leg at the best possible venue.

[2757] - IB SmartRouting AutorecoverySM re-routes your US options order in the case of an exchange malfunction, with IBKR undertaking the risk of double executions.

[2758] - To help provide price improvement on large volume and block orders and take advantage of hidden institutional order flows that may not be available at exchanges, IBKR includes eight dark pools in its SmartRouting logic.

[2759] IB SmartRouting takes into account transaction costs along with the fee or rebate for taking/adding liquidity when determining where to route your marketable order when the inside market is shared by multiple exchanges. For clients who want even more control of their orders, TWS clients can specify stock and options smart routing strategies for non-marketable orders. For stocks, clients with the Cost Plus pricing structure can elect to have their non-marketable orders routed to:

[2760] - The exchange with the highest rebate.

[2761] - The listing exchange on the symbol.

[2762] - The highest volume exchange that has a rebate for adding liquidity.

[2763] - The highest volume exchange that charges the lowest fee for taking liquidity.

[2764] For options, clients can choose to send their non-marketable Smart routed orders to the exchange offering the highest rebate. These routing directives can be set on a per-order basis from the "Misc" tab of the Order Ticket, or as a global default setting from the Smart Routing configuration page.

#### Open an account today!

[2765] [Open Account](https://www.interactivebrokers.co.uk/Universal/Application)

#### Learn more about why smart investors around the world choose IBKR.

[2766] [Why IBKR](https://www.interactivebrokers.co.uk/en/index.php?f=40071)

###### Disclosures

[2767] - Consistent with the client's trading activity, the computed VWAP benchmark includes extended trading hours.

# Part 21. Interactive Brokers (U.K.) Limited Order Execution Policy | Interactive Brokers LLC

- URL: https://www.interactivebrokers.com/en/accounts/legalDocuments/mifidExecPolicy.php
- Text taken from: the page's `main` element
- Paragraphs 2768–2797

## Interactive Brokers (U.K.) Limited Order Execution Policy

##### Introduction

[2768] This document sets out Interactive Brokers (U.K.) Limited ("IBKR UK") order execution policy ("Policy") in respect of its retail and professional clients ("you" or "Client") for transactions in financial instruments covered by the Client Agreement For Certain Products Carried By Interactive Brokers (U.K.) Limited (collectively, "Carried Products"). This Policy does not cover trading in any product carried in accounts held at IBKR UK's U.S. affiliate Interactive Brokers LLC. This document summarises the arrangements that IBKR UK has put in place to provide its direct carried-clients with best execution when IBKR UK executes an order on their behalf in relation to any Carried Products.

##### General

[2769] IBKR UK provides execution-only electronic brokerage services to you. The orders you submit to IBKR UK through the Interactive Brokers Group's ("IB") trading platforms are executed by IBKR UK on your behalf by electronically routing them to markets or dealers using IB's proprietary order routing technology.

##### What is Best Execution?

[2770] When IBKR UK executes an order on your behalf, IBKR UK will take all sufficient steps to obtain the best possible result for you taking into account the best execution factors including price, costs, speed, likelihood of execution, size, nature of an order and any other consideration relevant to the execution of the order such as the nature of the relevant market, prevailing market conditions and possible market impact.

[2771] The relative importance of each of the execution factors may depend on:

[2772] - the characteristics and nature of the order, including any specific instructions you might have given;

[2773] - the characteristics of the financial instruments that are the subject of your order; and

[2774] - the characteristics of the execution venues (if there is more than one) to which the order can be directed.

##### How is the relative Importance of Execution Factors Determined?

[2775] IBKR UK determines whether you are a retail or professional client at account opening in accordance with the rules of the UK Financial Conduct Authority ("FCA Rules"). The execution factors are applied on a trade-by-trade basis taking into account whether the order is marketable or not. A marketable order is a buy order with a price at or above the lowest offer in the market or a sell order with a price at or below the highest bid in the market.

[2776] For marketable orders, the primary execution factor is either total consideration or price depending on your instruction. The total consideration represents the price of the financial instrument and the costs related to execution ("external cost"), which include all expenses incurred by the client which are directly related to the execution of the order, including execution fees, clearing and settlement fees and other fees paid to third parties involved in the execution of the order.

[2777] For non-marketable orders, the primary execution factor for clients on a fixed commission structure (which covers all external costs) is likelihood of execution. The primary execution factors for clients on a tiered commission structure (where clients pay for external costs) are typically a blend of cost and likelihood of execution.

[2778] Both in the case of marketable and non-marketable orders, the remaining execution factors – order size, nature of the order and any other consideration relevant to the efficient execution of you order – are generally secondary and applied where they may optimise the primary factors.

##### Order Execution Process

[2779] When submitting an order through the IB trading platforms, you may choose smart order routing or provide specific instructions to directly route your orders to your chosen venue. Your orders may be filled in one or multiple market transactions across one or more execution venues. IBKR UK will deal fairly and in due turn with all orders received from its clients. To the extent it is reasonably practicable to do so, IBKR UK will deal with all orders in accordance with this Policy and its general terms and conditions.

##### Smart Order Routing

[2780] IBKR UK offers smart order routing for products that are listed on more than one execution venue. SmartRouting is a proprietary computerised routing algorithm designed to optimise both speed and either price or total consideration, by continuously scanning the bids and offers at each of those competing execution venues and automatically routing orders directly to the best execution venues or dealer.

##### Approach to Smart Routing

[2781] SmartRouting is premised upon the principle that an order is most likely to be executed at the optimal price, at the greatest speed and with the highest levels of accuracy and certainty of completion if that order is submitted via direct access to a fully automated market venue. Moreover, to the extent that an order is associated with a product listed on multiple market venues, smart order routing is achieved by constantly reviewing the bids and offers at each of those venues and by directing the order to the venue offering the best total consideration or the best price, if price has been selected as the primary execution factor.

[2782] For retail clients, the best possible result achievable for the client is determined by reference to the total consideration. Total consideration is the prioritised factor where the "Cost-Considered when Routing" functionality is active in the IB trading platforms, which is the default option unless the client selects "Price". Otherwise SmartRouting will direct the order to the venue providing the best price.

##### Client Instructions

[2783] Clients may provide specific client instructions for any given order. The IB trading platforms offer access to numerous order types, including both native (exchange-supported order type) and simulated (order type created by IB). The IB trading platforms also enable clients to provide order instructions with respect to pricing, timing, speed, price improvement and other advanced trading functions.

[2784] Where you provide specific instructions to route orders directly via the IB trading platforms to the order book of a particular venue of your choice, you should be aware that any specific instructions may prevent IBKR UK from taking the steps that IBKR UK has designed and implemented in this Policy to obtain the best execution. To the extent that IBKR UK is able to accommodate such requests, IBKR UK will give the specific instructions precedence over the SmartRouting process, this may result in a different outcome for the trade than that which solely relies on SmartRouting.

[2785] Order Types and Algorithms IB trading platforms provide you with the functionalities to choose your own order types based on the characteristics of the financial instrument, the characteristics of the order, and your own objectives and specific execution strategies.

[2786] IB trading platforms support over 100 order types and algorithms that allow you to tailor your orders to, among other things, include instructions concerning pricing or timing of orders or to speed execution, provide price improvement, limit risk, time the market and allow privacy. The information on order types and algorithms is made available on the IBKR UK website under the Technology menu option and then Order Types and Algos. You may find specific information on the order types and algorithms by sorting the order types and algorithms by product and/or category.

[2787] Specifying a Venue Each execution venue administers its own set of trading rules. Accordingly, if you decide not to select SmartRouting, you should be familiar with the various trading and order handling rules of those market venues to which you intend to direct route your orders. A complete listing of market venues along with website links is made available on the IBKR UK website under the Products menu option and then Exchange Listings.

[2788] Where IBKR UK is a member of a trading venue, IBKR UK also executes orders on behalf of IBKR UK affiliates. The IBKR UK affiliates route their clients' orders to IBKR UK and IBKR UK executes these orders as venue-specific orders.

##### Execution Venues

[2789] Our policy is to maintain a choice of venues and entities that are most likely to provide you with best execution on a consistent basis. IBKR UK considers a wide variety of execution venues and entities based upon the level of relevance the execution venues maintain within their particular region in addition to factors such as product breadth, liquidity, electronic access, costs and speed and likelihood of settlement.

[2790] IBKR UK periodically considers the emergence of new venues which are currently unavailable or changes to existing venues with respect to the product offerings, and takes into account the quarterly execution quality publications to compare possible competing venues. IBKR UK conducts trading venues review when there is a material change and at least annually.

[2791] The venues will typically fall into the classification of regulated markets, Multilateral Trading Facilities, systemic internalisers, and third-party investment firms, brokers and/or affiliates acting as a market maker or liquidity provider.

[2792] Third party brokers Where we use a third party broker to execute transactions we retain an overarching best execution obligation, subject to the facts and circumstances surrounding the relevant market and the terms and instructions provided by you. We satisfy this obligation by undertaking due diligence to validate the adequacy of the third party broker's execution performance and connectivity and to ensure that there are satisfactory arrangements to ensure the confidentiality of our order flow and execution instructions.

[2793] Single Venue For certain financial instruments IBKR UK executes on a single venue or with a single liquidity provider, IBKR UK will consider periodically whether IBKR UK can reasonably expect that the execution venue or liquidity provider will enable us to obtain results for our clients that are at least as good as the results that we can reasonably expect from using alternative execution venues or dealer.

[2794] Over-the-Counter Trades Executed by IBKR UK When executing orders in Over-the-Counter ("OTC") products including bespoke products, you may utilise the information made available on the Trader Work Station to check the price of the underlying financial instrument used in the estimation of the price of the OTC product and, where you subscribed for market data, by comparing with similar or comparable products to gauge the fairness of the price of the OTC product proposed to you.

##### Monitoring & Review

[2795] IBKR UK conducts systematic testing and monitoring to assess the effectiveness of our overall execution arrangements. This Policy is reviewed on an annual basis or on the occurrence of a material change in our execution arrangements or in our underlying regulatory obligations. The purpose of the review is to carry out an overall assessment of whether this Policy and IBKR UK's execution arrangements are reasonably designed to enable IBKR UK to obtain the best possible result for the execution of our client orders. The review will include consideration of venue reviews, including any venue removal and selection, any modifications required to this Policy, including the relative importance of the best execution factors.

[2796] We will notify you of any material changes to our execution policy. For other updates, including the list of execution venues and entities, please refer to the relevant sections on our website.

##### Information Regarding Best Execution

[2797] This document and other related publications, including the list of execution venues on which IBKR UK places significant reliance, an annual publication of information on the top five execution venues IBKR UK has used in terms of trading volumes and execution quality of IBKR UK, are made available on the IBKR UK website.

# Part 22. Order Types and Algos | Interactive Brokers U.K. Limited: section `marketModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#marketModal
- Text taken from: the element with id `marketModal`
- Paragraphs 2798–2812

[2798] Order Type Market

[2799] Products:

[2800] |

[2801] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Bonds, Funds, Warrants, EFPs

[2802] Platforms:

[2803] |

[2804] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[2805] Regions:

[2806] |

[2807] US and Non-US Products

[2808] Routing:

[2809] |

[2810] Smart, Directed

[2811] A Market order is an order to buy or sell at the market bid or offer price. A market order may increase the likelihood of a fill and the speed of execution, but unlike the Limit order a Market order provides no price protection and may fill at a price far lower/higher than the current displayed bid/ask.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/market.jpg (alternative text: Market Order))

[2812] [Video Lesson](https://www.interactivebrokers.eu/campus/trading-course/ibkr-desktop-order-type/)

# Part 23. Order Types and Algos | Interactive Brokers U.K. Limited: section `limitModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#limitModal
- Text taken from: the element with id `limitModal`
- Paragraphs 2813–2827

[2813] Order Type Limit

[2814] Products:

[2815] |

[2816] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Bonds, Warrants, EFPs

[2817] Platforms:

[2818] |

[2819] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[2820] Regions:

[2821] |

[2822] US and Non-US Products

[2823] Routing:

[2824] |

[2825] Smart, Directed

[2826] A Limit order is an order to buy or sell at a specified price or better. The Limit order ensures that if the order fills, it will not fill at a price less favorable than your limit price, but it does not guarantee a fill.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/limit.jpg (alternative text: Limit Order))

[2827] [Video Lesson](https://www.interactivebrokers.eu/campus/trading-course/ibkr-desktop-order-type/)

# Part 24. Order Types and Algos | Interactive Brokers U.K. Limited: section `stopModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#stopModal
- Text taken from: the element with id `stopModal`
- Paragraphs 2828–2845

[2828] Order Type Stop

[2829] Products:

[2830] |

[2831] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Warrants, EFPs, Combos

[2832] Platforms:

[2833] |

[2834] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[2835] Regions:

[2836] |

[2837] US and Non-US Products

[2838] Routing:

[2839] |

[2840] Smart, Directed

[2841] A Stop order is an instruction to submit a buy or sell market order if and when the user-specified stop trigger price is attained or penetrated. A Stop order is not guaranteed a specific execution price and may execute significantly away from its stop price. A Sell Stop order is always placed below the current market price and is typically used to limit a loss or protect a profit on a long stock position. A Buy Stop order is always placed above the current market price. It is typically used to limit a loss or help protect a profit on a short sale.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/stop.jpg (alternative text: Stop Order))

[2842] Interactive Brokers may simulate certain order types on its books and submit the order to the exchange when it becomes marketable. The IBKR website contains a page with exchange listings. The linked page for each exchange contains an expandable "Order Types" section, listing the order types submitted using that exchange's native order type and the order types that are simulated by IBKR for that exchange. See our [Exchange Listings](https://www.interactivebrokers.co.uk/en/trading/products-exchanges.php).

[2843] For stop orders simulated by IB, customers may use IBKR's default trigger methodology or configure their own customized trigger methodology. Customers should be aware that IBKR's default trigger method for stop orders can differ depending on the type of product (e.g., stocks, options, futures, etc.).

[2844] To modify the trigger method for a specific stop order, customers can access the "Trigger Method" field in the order preset. Customers may also modify the default trigger method for all Stop orders by selecting the "Edit" menu item on their Trade Workstation trading screen and then selecting the "Trigger Method" dropdown list from the TWS Global Configuration menu item. For more information on modifying the trigger method, as well as a detailed description of the default trigger method for each product type, please see the TWS User's Guide section entitled "Modify the Stop Trigger Method" located here.

[2845] [Video Lesson](https://www.interactivebrokers.eu/campus/trading-course/ibkr-desktop-order-type/)

# Part 25. Order Types and Algos | Interactive Brokers U.K. Limited: section `stopLimitModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#stopLimitModal
- Text taken from: the element with id `stopLimitModal`
- Paragraphs 2846–2864

[2846] Order Type Stop Limit

[2847] Products:

[2848] |

[2849] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Warrants, EFPs

[2850] Platforms:

[2851] |

[2852] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[2853] Regions:

[2854] |

[2855] US and Non-US Products

[2856] Routing:

[2857] |

[2858] Smart, Directed

[2859] A Stop-Limit order is an instruction to submit a buy or sell limit order when the user-specified stop trigger price is attained or penetrated. The order has two basic components: the stop price and the limit price. When a trade has occurred at or through the stop price, the order becomes executable and enters the market as a limit order, which is an order to buy or sell at a specified price or better.

[2860] A Stop-Limit eliminates the price risk associated with a stop order where the execution price cannot be guaranteed, but exposes the investor to the risk that the order may never fill even if the stop price is reached. The investor could "miss the market" altogether.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/stop-limit.jpg (alternative text: Stop Limit Order))

[2861] Interactive Brokers may simulate certain order types on its books and submit the order to the exchange when it becomes marketable. The IBKR website contains a page with exchange listings. The linked page for each exchange contains an expandable "Order Types" section, listing the order types submitted using that exchange's native order type and the order types that are simulated by IBKR for that exchange. See our [Exchange Listings](https://www.interactivebrokers.co.uk/en/trading/products-exchanges.php).

[2862] For stop-limit orders simulated by IB, customers may use IBKR's default trigger methodology or configure their own customized trigger methodology. Customers should be aware that IBKR's default trigger method for stop-limit orders may differ depending on the type of product (e.g., stocks, options, futures, etc.).

[2863] To modify the trigger method for a specific stop-limit order, customers can access the "Trigger Method" field in the order preset. Customers can also modify the default trigger method for all Stop orders by selecting the "Edit" menu item on their Trade Workstation trading screen and then selecting the "Trigger Method" dropdown list from the TWS Global Configuration menu item.

[2864] [Video Lesson](https://www.interactivebrokers.eu/campus/trading-course/ibkr-desktop-order-type/)

# Part 26. Order Types and Algos | Interactive Brokers U.K. Limited: section `trailingModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#trailingModal
- Text taken from: the element with id `trailingModal`
- Paragraphs 2865–2880

[2865] Order Type Trailing

[2866] Products:

[2867] |

[2868] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Warrants, EFPs

[2869] Platforms:

[2870] |

[2871] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[2872] Regions:

[2873] |

[2874] US and Non-US Products

[2875] Routing:

[2876] |

[2877] Smart, Directed

[2878] A sell trailing stop order sets the stop price at a fixed amount below the market price with an attached "trailing" amount. As the market price rises, the stop price rises by the trail amount, but if the stock price falls, the stop loss price doesn't change, and a market order is submitted when the stop price is hit. This technique is designed to allow an investor to specify a limit on the maximum possible loss, without setting a limit on the maximum possible gain. "Buy" trailing stop orders are the mirror image of sell trailing stop orders, and are most appropriate for use in falling markets.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/trailing.jpg (alternative text: Trailing Order))

[2879] IB may simulate stop orders on exchanges. For details on how IBKR manages stop orders, [click here](https://www.interactivebrokers.co.uk/en/trading/ordertypes.php?m=stopModal).

[2880] [Video Lesson - TWS](https://www.interactivebrokers.eu/campus/trading-lessons/trailing-stop/) [Video Lesson - IBKR Desktop](https://www.interactivebrokers.eu/campus/trading-lessons/trailing-stop-for-desktop/)

# Part 27. Order Types and Algos | Interactive Brokers U.K. Limited: section `trailingLimitModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#trailingLimitModal
- Text taken from: the element with id `trailingLimitModal`
- Paragraphs 2881–2896

[2881] Order Type Trailing Limit

[2882] Products:

[2883] |

[2884] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Warrants, Bonds, EFPs

[2885] Platforms:

[2886] |

[2887] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[2888] Regions:

[2889] |

[2890] US and Non-US Products

[2891] Routing:

[2892] |

[2893] Smart, Directed

[2894] A trailing stop limit order is designed to allow an investor to specify a limit on the maximum possible loss, without setting a limit on the maximum possible gain. A SELL trailing stop limit moves with the market price, and continually recalculates the stop trigger price at a fixed amount below the market price, based on the user-defined "trailing" amount. The limit order price is also continually recalculated based on the limit offset. As the market price rises, both the stop price and the limit price rise by the trail amount and limit offset respectively, but if the stock price falls, the stop price remains unchanged, and when the stop price is hit a limit order is submitted at the last calculated limit price. A "Buy" trailing stop limit order is the mirror image of a sell trailing stop limit, and is generally used in falling markets.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/trailing-limit.jpg (alternative text: Trailing Limit Order))

[2895] IB may simulate stop-limit orders on exchanges. For details on how IBKR manages stop-limit orders, [click here](https://www.interactivebrokers.co.uk/en/trading/ordertypes.php?m=stopLimitModal).

[2896] [Video Lesson - TWS](https://www.interactivebrokers.eu/campus/trading-lessons/trailing-stop-limit/) [Video Lesson - IBKR Desktop](https://www.interactivebrokers.eu/campus/trading-lessons/trailing-stop-limit-for-desktop/)

# Part 28. Order Types and Algos | Interactive Brokers U.K. Limited: section `bracketModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#bracketModal
- Text taken from: the element with id `bracketModal`
- Paragraphs 2897–3007

[2897] Order Type Bracket

[2898] Products:

[2899] |

[2900] Stocks, ETFs, Options, Futures, FOPs, Currencies, CFDs, Warrants, EFPs, Combos

[2901] Platforms:

[2902] |

[2903] TWS, IBKR Desktop, and IBKR Mobile

[2904] Regions:

[2905] |

[2906] US and Non-US Products

[2907] Routing:

[2908] |

[2909] Smart, Directed

[2910] Bracket orders are designed to help limit your loss and lock in a profit by "bracketing" an order with two opposite-side orders. A BUY order is bracketed by a high-side sell limit order and a low-side sell stop order. A SELL order is bracketed by a high-side buy stop order and a low side buy limit order.

[2911] The order quantity for the high and low side bracket orders matches the original order quantity. By default, the bracket order is offset from the current price by 1.0. This offset amount can be changed on the order line for a specific order, or modified at the default level for an instrument, contract or strategy using the Order Presets feature in Global Configuration.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/bracket.jpg (alternative text: Bracket Order))

###### Mosaic Example

[2912] In this example, we wish to buy 1,000 shares in ticker TSLA at a price of no more than $219.50. However, at the same time we want to determine a Stop Loss order to sell the shares should the price drop to $218.00. We also wish to place a Profit Taking order in the event that TSLA rises to $221.00 during the session. Enter the desired ticker and click the Buy button, which causes the background to turn blue. Sell orders create a red background. Enter the number of shares to be purchased and select LMT from the Order Type dropdown menu. Next set your limit price at which you are prepared to buy shares. Change the TIF field if required. Users may select the Time-in-Force field to select a Good-til-Canceled duration for the trade. In this example, we are using a Day order.

###### Assumptions

[2913] Limit Buy Order

[2914] Action | BUY

[2915] Qty | 1,000

[2916] Order Type | LMT

[2917] Market Price | 219.60

[2918] Limit Price | 219.50

[2919] Limit Sell Order

[2920] Action | SELL

[2921] Qty | 1,000

[2922] Order Type | LMT

[2923] Market Price | 219.60

[2924] Limit Price | 221.00

[2925] Stop Sell Order

[2926] Action | SELL

[2927] Qty | 1,000

[2928] Order Type | STP

[2929] Market Price | 219.60

[2930] Limit Price | 218.00

[2931] Next, click on the Advanced button to the right of the TIF field to display more order entry options. Click on the Attach button to the right to reveal Bracket functionality. By checking the Bracket box, users will see that the Profit taker and Stop Loss fields are automatically checked. Enter the desired values for the Profit Taker Limit order. And enter the desired Stop Limit sell order price. Once again, users may change the TIF if necessary before clicking the Submit button to enter the completed order.

###### Classic TWS Example

###### Order Type In Depth - Bracket Order

###### Step 1 – Enter a Limit Buy Order

[2932] Bracket orders are an effective way to manage your risk and lock in a profit on an order that has yet to execute. In this example, you want to buy 100 shares of XYZ stock, which has a current Ask price of 30.00. You expect the price to fall to 25.00, then rise to 30.00. By attaching a bracket order, you do not have to return to reevaluate and manage the risk of a position if the Limit order to buy at 25.00 per share is executed.

[2933] You click the Ask price of XYZ stock to create a Buy order, then enter the quantity and order type, then enter 25.00 as your Limit price. You do not transmit the order yet because you want to attach a Bracket order.

[2934] Assumptions

[2935] Action | BUY

[2936] Qty | 100

[2937] Order Type | LMT

[2938] Market Price | 30.00

[2939] Limit Price | 25.00

###### Step 2 – Attach a Bracket Order

[2940] To attach a Bracket order to your Limit Buy order, right click the order row, then select Attach > Bracket Order. A Limit Sell and a Stop Sell order now bracket your original order. You enter 30.00 as the Limit price for the attached Limit Sell order, then you enter 20.00 in the Aux. Price field as the trigger price for the attached Stop Sell order. You transmit the order.

[2941] Assumptions

[2942] Market Price | 30.00

[2943] Limit Buy Order

[2944] Action | BUY

[2945] Qty | 100

[2946] Order Type | LMT

[2947] Limit Price | 25.00

[2948] Limit Sell Order

[2949] Action | SELL

[2950] Qty | 100

[2951] Order Type | LMT

[2952] Limit Price | 30.00

[2953] Stop Sell Order

[2954] Action | SELL

[2955] Qty | 100

[2956] Order Type | STP

[2957] Trigger Price | 20.00

###### Step 3 – Bracket Order Transmitted

[2958] You've transmitted your Bracket order. The diagram above illustrates the Market Price, the Limit Prices for your original Limit Buy order and the attached Limit Sell order and the Trigger Price for the attached Stop Sell order.

[2959] Assumptions

[2960] Market Price | 30.00

[2961] Limit Buy Order

[2962] Action | BUY

[2963] Qty | 100

[2964] Order Type | LMT

[2965] Limit Price | 25.00

[2966] Limit Sell Order

[2967] Action | SELL

[2968] Qty | 100

[2969] Order Type | LMT

[2970] Limit Price | 30.00

[2971] Stop Sell Order

[2972] Action | SELL

[2973] Qty | 100

[2974] Order Type | STP

[2975] Trigger Price | 20.00

###### Step 4 – Market Price Falls, Original Limit Buy Order Fills

[2976] As you expected, the price of XYZ shares falls to 25.00, which is the Limit Price for your original Limit Buy order. The order for 100 shares fills at that price. Your two Sell orders now enter the market.

[2977] Assumptions

[2978] Market Price | 25.00

[2979] Limit Buy Order

[2980] Limit Price | 25.00

[2981] Limit Sell Order

[2982] Action | SELL

[2983] Qty | 100

[2984] Order Type | LMT

[2985] Limit Price | 30.00

[2986] Stop Sell Order

[2987] Action | SELL

[2988] Qty | 100

[2989] Order Type | STP

[2990] Trigger Price | 20.00

###### Step 5A – Market Price Rises, Limit Sell Order Fills

[2991] In one possible scenario, the price of XYZ rises to 30.00, which is the Limit Price of your attached Limit Sell order. The order fills at that price and you make $500.00 profit. The other attached order, the Stop Sell order, is canceled.

[2992] Assumptions

[2993] Market Price | 30.00

[2994] Limit Buy Order

[2995] Filled at | 25.00

[2996] Limit Sell Order

[2997] Limit Price | 30.00

[2998] Stop Sell Order is canceled

###### Step 5B – Alternate Scenario: Market Price Falls, Stop Sell Order Fills

[2999] In an alternate scenario, the price of XYZ falls to 20.00, which is the Trigger Price of your attached Stop Sell order. A Market order executes at that price and you lose $500.00. The other attached order, the Limit Sell order, is canceled.

[3000] Assumptions

[3001] Market Price | 20.00

[3002] Limit Buy Order

[3003] Filled at | 25.00

[3004] Stop Sell Order

[3005] Trigger Price | 20.00

[3006] Limit Sell Order is canceled

[3007] [Video Lesson - TWS](https://www.interactivebrokers.eu/campus/trading-lessons/bracket-orders-for-tws-mosaic-2/) [Video Lesson - IBKR Desktop](https://www.interactivebrokers.eu/campus/trading-lessons/bracket-orders-for-ibkr-desktop/)

# Part 29. Order Types and Algos | Interactive Brokers U.K. Limited: section `outsideRTHModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#outsideRTHModal
- Text taken from: the element with id `outsideRTHModal`
- Paragraphs 3008–3024

[3008] Order Type Outside RTH

[3009] Products:

[3010] |

[3011] Stocks, ETFs, Options, Futures, FOPs, Currencies, Bonds, Funds, Warrants, EFPs

[3012] Platforms:

[3013] |

[3014] TWS, IBKR Desktop, IBKR Mobile, Client Portal

[3015] Regions:

[3016] |

[3017] US and Non-US Products

[3018] Routing:

[3019] |

[3020] Smart, Directed

[3021] You can instruct an order to continue to work after normal trading hours have ended by enabling Outside RTH (outside regular trading hours). You can manage the Outside RTH attribute as a default order preset, and also on a per order basis.

(Image: https://www.interactivebrokers.co.uk/images/dam/ordertypes/orth-tws.jpg (alternative text: Outside RTH Order))

[3022] You may set Outside RTH for an order, or set it as the order default for a specific asset type.

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/outside-rth-preset.jpg (alternative text: Outside RTH Preset))

[3023] Note: If you want Outside RTH enabled by default, you only need to define the preset in ONE platform. It is then automatically applied across all of your trading platforms.

[3024] [Video Lesson](https://www.interactivebrokers.eu/campus/trading-lessons/trading-outside-regular-trading-hours-rth/)

# Part 30. Order Types and Algos | Interactive Brokers U.K. Limited: section `stopProtectionModal`

- URL: https://www.interactivebrokers.co.uk/en/trading/ordertypes.php#stopProtectionModal
- Text taken from: the element with id `stopProtectionModal`
- Paragraphs 3025–3055

[3025] Order Type Stop with Protection

[3026] Products:

[3027] |

[3028] Futures Only

[3029] Platforms:

[3030] |

[3031] TWS Only

[3032] Regions:

[3033] |

[3034] US Products Only

[3035] Routing:

[3036] |

[3037] Directed

[3038] A Stop with Protection order combines the functionality of a stop limit order with a market with protection order. The order is set to trigger at a specified stop price. When the stop price is penetrated, the order is triggered as a market with protection order, which means that it will fill within a specified protected price range equal to the trigger price +/- the exchange-defined protection point range. Any portion of the order that does not fill within this protected range is submitted as a limit order at the exchange-defined trigger price +/- the protection points. Note, as the Stop with Protection order type is a simulated order type and thus handled on a best efforts basis, it is possible no execution may occur in the event the market price immediately moves away from the trigger price.

###### Order Type In Depth - Stop with Protection Buy Order

(Image: https://www.interactivebrokers.co.uk/images/web/ordertypes/stop-with-protection.jpg (alternative text: Stop with Protection Order))

###### Step 1 – Create the Order

[3039] Place an order to buy 3 Dec 2011 Globex futures contracts with a current market price of 1206.00 – 1206.25. Select STP PRT from the Type field.

[3040] Assumptions

[3041] Action | BUY

[3042] Qty | 3

[3043] Order Type | STP PRT

[3044] Market Price | 1206.00 – 1206.25

[3045] Stop Price | 1206.75

[3046] Globex-defined Limit Price (Trigger + Protection Points) | 1209.75

###### Step 2 – Set the Stop Trigger Price

[3047] In the Stop Price field, set the stop trigger price to 1206.75 and transmit the order. Note that the trigger price for the buy order must be greater than the last traded price for the instrument.

###### Step 3 – Order Transmitted

[3048] Once the instrument trades at the Stop Price, your order triggers and will fill within the protected range as defined by Globex. Any portion of the order that does not fill is re-submitted as a limit order at the Globex-defined limit price (Stop Price + Protection Points).

[3049] Assumptions

[3050] Action | BUY

[3051] Qty | 3

[3052] Order Type | STP PRT

[3053] Market Price | 1206.00 – 1206.25

[3054] Stop Price | 1206.75

[3055] Globex-defined Limit Price | 1209.75

# Part 31. IB API | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/trading/ib-api.php
- Text taken from: the page's `main` element
- Paragraphs 3056–3160

## IB API

(Image: https://www.interactivebrokers.co.uk/images/web/hero-api.jpg (alternative text: APIs))

### API Solutions

[3056] Use IBKR APIs to integrate global markets with your workflows.

[3057] Unlock the full potential of your trading experience by accessing global markets with IBKR APIs. Our APIs provide individuals, institutions, Fintechs and enterprise clients with robust trading, account management and account reporting features. Start integrating today.

(Image: https://www.interactivebrokers.co.uk/images/dam/ibkr-apis/ibkr-apis-2025-lg.png (alternative text: The IBKR Advantage))

### The IBKR Advantage

[3058] - Trade stocks, options, futures, currencies, bonds, funds, and more across 175 markets in 40 countries.

[3059] - Access all the features of your IBKR account including margin/short selling and high yield on cash positions.

[3060] - Access real-time account and performance data including position and margin information.

[3061] - Stream real-time and historical market data.

(Image: https://www.interactivebrokers.co.uk/images/web/img-unlockthepower.jpg (alternative text: Unlock the Power of IBKR's APIs))

### Unlock the Power of IBKR's APIs

[3062] - Building a new mobile, web or desktop application.

[3063] - Integrating new trading capabilities into your current technology stack or trading platform.

[3064] - Automate algorithmic trading strategies, advanced programmatic investing or trading systems.

[3065] - Programmatically place orders including advanced order types and algos and trade in extended/overnight trading hours.

[3066] - Design completely custom account opening and trading experiences.

[3067] - Digitally manage accounts including funding and position transfers (institutions only).

[3068] - Build custom code to trade and interact with your IBKR account.

### Our API Offerings

[3069] We offer clients a choice in their API selection. Use features from one API or many depending on our client's needs.

#### Web API

[3070] Our modern REST API offers access to our largest breadth of capabilities. This includes account opening, account management, funding, banking, reporting, as well as trading. Access various accounts for individuals and sub-account architecture for financial advisors. WebSocket streaming for real time capabilities such market data, critical notifications, and more.

[3071] [Web API Documentation](https://www.interactivebrokers.com/docs/web-api/introduction)

#### FIX

[3072] IBKR's FIX connection lets institutions create trading systems to take advantage of our high-speed order routing and broad market depth. IBKR's industry standard FIX connection provides a direct and scalable solution to our trading system by using a VPN, extranet, leased line or Cross-connect connection.

[3073] [FIX API Documentation](https://www.interactivebrokers.com/docs/fix/intro)

#### TWS API

[3074] Latest API is now released as open source under the GPL license

[3075] Our trading oriented API allows you to develop applications in C++, C#, Java, Python, ActiveX, RTD or DDE. Utilize prebuilt libraries to automate features in TWS UI or develop your own interface. Users can consider this if they want to use the client gateway in order to access higher trade volume while using less bandwidth.

[3076] [TWS API Documentation](https://www.interactivebrokers.com/docs/tws-api/doc/introduction)

### Additional Resources to Get Started with IBKR APIs

[3077] IBKR Campus offers several resources to help you integrate your strategies with our platform.

#### Traders’ Academy Courses on API

[3078] Traders’ Academy offers courses to help you:

[3079] - Trade, monitor and manage your IBKR account using the Client Portal API.

[3080] - Use Excel together with TWS API to manage your account and automate your trading strategies.

[3081] - Code Python applications using the Python TWS API.

[3082] - Use R to automate trading, perform back-testing and analyze trading strategies.

[3083] [Visit Traders' Academy](https://ibkrcampus.eu/traders-academy/api/)

#### IBKR-API Home

[3084] Interactive Brokers’ complete API documentation encompassing the Web API, Trader Workstation (TWS) API, Excel API, and FIX protocol. Find documentation and reference API materials for IBKR’s powerful trading platform.

[3085] [Visit API Home](https://www.interactivebrokers.com/docs/)

#### IBKR Quant Blog

[3086] The IBKR Quant Blog serves quantitative professionals who have an interest in programming. Discussion topics include deep learning, IBKR API, artificial intelligence (AI), Python, R, C#, Java and more.

[3087] [Visit Quant Blog](https://interactivebrokers.eu/campus/category/ibkr-quant-news/api-development/)

### FAQ About APIs

#### Feature Comparison

[3088] Feature | Web API | FIX API | TWS API

[3089] Digitally Create and Manage Client Accounts | | |

[3090] User Authentication Gateway | | |

[3091] User Authentication Bearer/SSO/Oauth | | |

[3092] RESTful API + Websockets | | |

[3093] Broad Selection of Order Types | | |

[3094] Access to IBKRs entire suite of Order Types | | |

[3095] Account and Profit & Loss information | | |

[3096] Market Data - Snapshots, Streaming, Historical | | |

[3097] News | | |

[3098] Block Allocation Trading for Advisors | | |

[3099] Aggregate User Support | | |

[3100] Real-Time Drop Copy | | |

[3101] = Included

### API Use Cases, Services, and Getting Started

(Image: https://www.interactivebrokers.co.uk/images/web/api-retail.jpg (alternative text: Retail, Day or Algorithmic Traders))

#### Retail, Day or Algorithmic Traders

[3102] Used by

[3103] Retail, Algorithmic and Proprietary Traders

[3104] Available Services

[3105] - Trading

[3106] - Trading at Scale

##### Web API

[3107] - Trading

##### FIX API

[3108] - Trading at Scale

##### TWS API

[3109] - Trading

[3110] - Reporting

[3111] Services by API

[3112] New IBKR Clients [Open Account](https://www.interactivebrokers.co.uk/Universal/Application) View Documentation [Documentation Home](https://www.interactivebrokers.com/docs/)

(Image: https://www.interactivebrokers.co.uk/images/web/api-institutional.jpg (alternative text: Institutional))

#### Institutional

[3113] Used by

[3114] Proprietary Traders, Hedge Funds, Fund Administrators and Global Banks

[3115] Available Services

[3116] - Trading

[3117] - Reporting

[3118] - Trading at Scale

##### Web API

[3119] - Trading

[3120] - Reporting

##### FIX API

[3121] - Trading at Scale

##### TWS API

[3122] - Trading

[3123] - Reporting

[3124] Services by API

[3125] Get Started [Contact a Representative](https://www.interactivebrokers.co.uk/en/support/institutional-sales-contacts.php?p=uk) View Documentation [Documentation Home](https://www.interactivebrokers.com/docs/)

(Image: https://www.interactivebrokers.co.uk/images/web/api-enterprise.jpg (alternative text: Enterprise))

#### Enterprise

[3126] Used by

[3127] Introducing Brokers, Independent Broker Dealers, Registered Investment Advisors, Global and Regional Banks

[3128] Available Services

[3129] - Trading

[3130] - Reporting

[3131] - New Account Registration & Maintenance

[3132] - Funding

[3133] - Trading at Scale

##### Web API

[3134] - Trading

[3135] - Reporting

[3136] - New Account Registration & Maintenance

[3137] - Funding

##### FIX API

[3138] - Trading at Scale

##### TWS API

[3139] - Trading

[3140] - Reporting

[3141] Services by API

[3142] Get Started [Contact a Representative](https://www.interactivebrokers.co.uk/en/support/institutional-sales-contacts.php?p=uk) View Documentation [Documentation Home](https://www.interactivebrokers.com/docs/)

(Image: https://www.interactivebrokers.co.uk/images/web/api-thirdparty.jpg (alternative text: Third Party Developer))

#### Third Party Developer

[3143] Used by

[3144] Payments, Turnkey Asset Management Platform, Trading, Analytics, Performance, and Planning Software Provider

[3145] Available Services

[3146] - Trading

[3147] - Reporting

[3148] - Trading at Scale

##### Web API

[3149] - Trading

##### FIX API

[3150] - Trading at Scale

##### TWS API

[3151] - Trading

[3152] - Reporting

[3153] Services by API

[3154] Onboarding Form [Begin Onboarding](https://www.interactivebrokers.co.uk/download/WebAPI_Onboarding_Questionnaire.pdf) View Documentation [Documentation Home](https://www.interactivebrokers.com/docs/)

### Award Winning Platform & Services

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/2026/awards-2026-stockbrokers-professionaltrading.svg (alternative text: StockBrokers.com 2026 rated #1 for Professional Trading))

[3155] #1 Professional Trading #1 International Trading

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/INV_broker-advanced_vt-green.svg (alternative text: Nerdwallet Award))

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/INV_broker-advanced_vt-white.svg (alternative text: Nerdwallet Award))

[3156] Best Online Broker, for Advanced Traders

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/best-online-broker-2026-badges-d.png (alternative text: BrokerChooser 2026 Award - Best Online Broker))

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/best-online-broker-2026-badges.png (alternative text: BrokerChooser 2026 Award - Best Online Broker))

[3157] Best Online Broker

(Image: https://www.interactivebrokers.co.uk/images/dam/awards/award-2026-investing-in-the-web.png (alternative text: Investing in the Web 2026 Award - Best Global Broker Overall))

[3158] Best Global Broker Overall

(Image: https://www.interactivebrokers.co.uk/images/dam/logos/awards/logo-2026-kiplinger.svg (alternative text: Kiplinger: IBKR Rated #1 Overall Online Broker))

[3159] #1 Overall Online Broker

[3160] [See All Awards](https://www.interactivebrokers.co.uk/en/general/awards.php)

# Part 32. Free Trial | Interactive Brokers U.K. Limited

- URL: https://www.interactivebrokers.co.uk/en/trading/free-trial.php
- Text taken from: the page's `main` element
- Paragraphs 3161–3181

## Free Trial

(Image: https://www.interactivebrokers.co.uk/images/web/free-trial-hero.jpg?v=cf8ca6482974de7964ffc351024b3ea8 (alternative text: Free Trial))

### Experience the IBKR Advantage

[3161] Try our platforms and compare our commissions, margins and low financing charges to your current broker – risk free.

[3162] [Start Your Free Trial](https://www.interactivebrokers.co.uk/Universal/Application?ft=T)

### What's Included in Your Free Trial

(Image: https://www.interactivebrokers.co.uk/images/2015/trading.svg (alternative text: icon-platforms))

#### Access to IBKR Desktop, Trader Workstation (TWS) and IBKR Mobile Platforms

[3163] The ability to test strategies, products, exchanges and order types. Prices and account values are determined by actual market conditions – including commissions and fees – all without risk.

(Image: https://www.interactivebrokers.co.uk/images/2015/market_data.svg (alternative text: icon-market-data))

#### Market Data for All Products

[3164] Data is delayed by 10-15 minutes except for OTC spot FX and OTC spot Metals, which is non-delayed.

(Image: https://www.interactivebrokers.co.uk/images/2015/research.svg (alternative text: icon-research))

#### IBKR's Research and News Platform

[3165] The Platform includes subscriptions to some research services that are available free of charge.

(Image: https://www.interactivebrokers.co.uk/images/2015/trading_tools.svg (alternative text: icon-trading-tools))

#### Advanced Trading Tools

[3166] Access advanced trading tools such as Probability Lab, Volatility Lab, Option Strategy Lab, Charts, Market Scanner and the IB Risk Navigator. Add financial instruments and customize the interface to suit your trading style or preferences.

(Image: https://www.interactivebrokers.co.uk/images/2015/ft_savings_v2.svg (alternative text: icon-savings))

#### Savings

[3167] With our free trial you have the opportunity to compare our commissions, margins and low financing charges to your current broker. See how much more you could be saving with an IBKR account!

[3168] [Start Your Free Trial](https://www.interactivebrokers.co.uk/Universal/Application?ft=T)

#### Seamless Upgrade

[3169] When you are ready to open an IBKR account, easily convert your free trial to a live account by selecting Open Account > Finish an Application on our website and logging in with your username and password. Once your account is approved and funded, your customized account settings will transfer to your live account.

[3170] FREE TRIAL

(Image: https://www.interactivebrokers.co.uk/images/2015/ft_arrow_right.svg (alternative text: arrow right))

[3171] LIVE ACCOUNT

[3172] [Finish Application](https://ndcdyn.interactivebrokers.com/sso/Login?c=t) [Start Your Free Trial](https://www.interactivebrokers.co.uk/Universal/Application?ft=T)

#### Our Platforms

(Image: https://www.interactivebrokers.co.uk/images/web/trading-platforms-tws-rtl.webp (alternative text: TWS))

(Image: https://www.interactivebrokers.co.uk/images/web/trading-platforms-tws.webp (alternative text: TWS))

#### [Trader Workstation](https://www.interactivebrokers.co.uk/en/trading/tws.php)

[3173] Our flagship platform designed for active traders and investors who require power and flexibility.

(Image: https://www.interactivebrokers.co.uk/images/dam/device-interface/ibkr-destop-laptop-device-sm.png (alternative text: IBKR Desktop))

#### [IBKR Desktop](https://www.interactivebrokers.co.uk/en/trading/ibkr-desktop.php)

[3174] Our newest desktop trading platform is best suited to clients who appreciate a more streamlined interface.

(Image: https://www.interactivebrokers.co.uk/images/web/ibkr-mobile-tab.png (alternative text: IBKR Mobile))

#### [IBKR Mobile](https://www.interactivebrokers.co.uk/en/trading/ibkr-mobile.php)

[3175] Trade on the go with our powerful mobile app. Available for iOS and Android.

(Image: https://www.interactivebrokers.co.uk/images/dam/globaltrader/globaltrader-2025-platforms-tab.png (alternative text: IBKR GlobalTrader))

#### [ IBKR GlobalTrader](https://www.interactivebrokers.co.uk/en/trading/globaltrader/overview.php)

[3176] Easily trade global stocks, options and ETFs from your iOS or Android device (tablet or smartphone).

(Image: https://www.interactivebrokers.co.uk/images/dam/device-interface/client-portal-ipad-sm.png (alternative text: client portal))

#### [Client Portal](https://www.interactivebrokers.co.uk/en/trading/client-portal.php)

[3177] Place trades and manage your account from one, easy-to-use web platform.

(Image: https://www.interactivebrokers.co.uk/images/dam/ibkr-apis/ibkr-apis-2025.png (alternative text: IBKR APIs))

#### [IBKR APIs](https://www.interactivebrokers.co.uk/en/trading/api-solutions.php)

[3178] Automate your trading or create your own custom trading solution using our APIs.

[3179] [View All IBKR Trading Platforms](https://www.interactivebrokers.co.uk/en/trading/trading-platforms.php) [Start Your Free Trial](https://www.interactivebrokers.co.uk/Universal/Application?ft=T)

### Start Your Free Trial Today...

[3180] Get instant access to Trader Workstation (TWS) and IBKR Mobile platforms and tools and experience the advantage of an IBKR account.

[3181] [Start Your Free Trial](https://www.interactivebrokers.co.uk/Universal/Application?ft=T)

# Part 33. How can I open a paper trading account?

- URL: https://www.interactivebrokers.com/support/faq/content/open-paper-trading-account-37128282
- Text taken from: the page's `article` element
- Paragraphs 3182–3202

[3182] [REQUEST PAPER TRADING ACCOUNT](https://www.interactivebrokers.com/sso/resolver?action=TA_PAPER_TRADING)

[3183] To create a Paper Trading Accounts use the button above or follow the below procedure to open a Paper Trading Account:

[3184] - Log into your Live account's [Client Portal](https://www.interactivebrokers.com/sso/resolver?action=ACCT_MGMT_MAIN)

[3185] - Click the User menu (head and shoulders icon in the top right corner) followed by Settings

[3186] - Under Account Settings find the Account Configuration section

[3187] - Click Paper Trading Account

[3188] - You will be prompted to create a User ID and Password and click Continue. Your request will be confirmed for processing

[3189] If we receive your request by 4:00 PM EST on any normal business day, it will be processed by the next business day under normal circumstances. You will be notified by email when the account is ready for trading.

[3190] Please Note

[3191] - A paper trading account will not be opened until your account has been funded.

[3192] - Paper trading accounts simulate most aspects of live accounts, including margin functionality, leverage, and maintenance margin requirements. Some limitations compared to live trading do exist.

[3193] - If you are not yet a client, you can open a free trial account. See: [How can I open a free trial account?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/35803518)

[3194] Additional Information

[3195] - [Paper trading account available in our User's Guide](https://www.ibkrguides.com/clientportal/papertradingaccount.htm)

[3196] - [How can I access my paper account in Client Portal?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/73506780)

[3197] - [How can I access my paper account in IBKR Mobile?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/73506651)

[3198] - [How can I access my paper account in TWS?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/23298926)

[3199] - [Is live data provided for paper trading accounts?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/26561453)

[3200] - [What are the limitations of the paper trading account?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/35807733)

[3201] - [Is it possible to have more than one paper trading account?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/35803475)

[3202] - [Is there a way to switch from paper trading to live trading on TWS?](https://www.interactivebrokers.com/lib/cstools/faq/#/content/32669446)

# Part 34. What are the limitations of the paper trading account?

- URL: https://www.interactivebrokers.com/support/faq/content/limitations-paper-trading-account-35807733
- Text taken from: the page's `article` element
- Paragraphs 3203–3214

[3203] A paper trading account is a simulated account trading in a simulated market. IBKR programmatically simulates, to the best possible abilities, actual market conditions. However, it is not a real market, and in some instances prices may not exactly match. IBKR is simulating not only the trader’s functionality and the market, but also the role of the exchange. In a real, live account, the order would be sent to the exchange, and the exchange would be doing the execution—not IBKR.

[3204] Although the paper trading account simulates most aspects of a production TWS account, you may encounter some differences due to its construction as a simulator with no execution or clearing abilities.

[3205] These differences include but are not limited to:

[3206] - No support for some order types including: Passive Relative, Auction, RFQ, Pegged to Market and Market with Protection (for futures directed to CME).

[3207] - Fills are simulated from the top of the book; no deep book access.

[3208] - Limited combo trading.

[3209] - Stops and other complex order types are always simulated in paper trading; this may result in slightly different behavior from a TWS production account.

[3210] - Penny trading for US Options is not supported. You will be able to submit the order but it will not receive a penny fill.

[3211] - The trade simulator will reject the remainder of any exchange-directed market order that partially executes. This may or may not match the behavior of a real-world exchange. Market orders received while there is no quote on the opposite side will be held until the market data arrives (i.e. until the first partial fill).

[3212] - Mutual Fund trading is not supported.

[3213] Additional Information

[3214] - [Paper trading accounts](https://www.ibkrguides.com/clientportal/papertradingaccount.htm?Highlight=paper%20trading%20account) and [executions on paper trading accounts](https://www.interactivebrokers.com/lib/cstools/faq/#/content/1112354621).

# Part 35. Market data considerations for the paper trading account

- URL: https://www.interactivebrokers.com/support/faq/content/market-data-considerations-paper-trading-1136176599
- Text taken from: the page's `article` element
- Paragraphs 3215–3262

[3215] As a licensed distributor of exchange market data, we are obligated to respect constraints imposed by the exchanges which serve to govern the dissemination and/or retransmission of this data.

[3216] As a general rule, within a given account, the real user can activate and maintain its own set of market data subscriptions. The paper user, by design, does not have a set of market data subscription on its own but can be configured in one of the following ways:

[3217] 1. The paper user can be set to share2 the live market data subscriptions of the real user:

[3218] - In this scenario, if the real and paper trading sessions are running simultaneously, they must reside on the same device in order for the paper to receive live market data. If this is not the case, the real trading session will be still afforded the real-time market data but the paper trading session will not receive any data3 . Please see the section Case 1 below for details.

[3219] - The paper user can be set NOT to share2 the live market data subscriptions of the real user:

[3220] - In this scenario, the real and paper trading sessions are independent, in respect of market data flows. Hence, they can run simultaneously on the same or on different devices and the paper user will receive delayed data, as available. Please see the section Case 1 below for details.

[3221] - In case the account possess multiple real users, the paper user can be set to share2 the live market data subscriptions of a chosen one.

[3222] - Clients who wish to run real and paper sessions simultaneously and on different devices (e.g., stand-alone PC, smart phone, tablet), may create an additional real user for their account, as explained here: [Adding a second user for an individual account holder](https://ibkrguides.com/clientportal/uar/addingauser.htm). While this approach will result in additional fees for any paid market data subscriptions elected, it will allow maintaining different subscription sets. In this scenario, the client will be able to select2 which real user will share his subscriptions with the paper user, allowing the other real user and the paper trading sessions to run simultaneously on different devices. Please see the section Case 2 below for details.

[3223] Example Cases

[3224] Case 1

[3225] Account users: 1 real user + 1 paper user

[3226] REAL_USER is subscribed to live market data

[3227] Location of real_user session | Location of paper_user session | Sharing of live market data between real_user and paper_user is active? | Type of market data received by real_user | Type of market data received by paper_user

[3228] DEVICE1 | DEVICE2 | YES | LIVE | No Data

[3229] DEVICE1 | DEVICE1 | YES | LIVE | Live

[3230] DEVICE1 | DEVICE2 | NO | LIVE | Delayed

[3231] DEVICE1 | DEVICE1 | NO | LIVE | Delayed

[3232] USER NOT LOGGED IN | DEVICE1 | YES | N/A | Live

[3233] USER NOT LOGGED IN | DEVICE1 | NO | N/A | Delayed

[3234] CASE 2

[3235] Account users: (after the creation of a secondary real user) : 2 real users + 1 paper user

[3236] REAL_USER1 is subscribed to live market data

[3237] REAL_USER2 is subscribed to live market data

[3238] Location of real_user1 session | Location of real_user2 session | Location of paper_user session | paper_user is mirroring the subscriptions of | Type of market data received by real_user1 | Type of market data received by real_user2 | Type of market data received by paper_user

[3239] USER NOT LOGGED IN | DEVICE1 | DEVICE2 | real_user1 | N/A | LIVE | LIVE

[3240] USER NOT LOGGED IN | DEVICE1 | DEVICE1 | real_user1 | N/A | LIVE | LIVE

[3241] DEVICE1 | USER NOT LOGGED IN | DEVICE2 | real_user1 | LIVE | N/A | No Data3

[3242] DEVICE1 | USER NOT LOGGED IN | DEVICE1 | real_user1 | LIVE | N/A | LIVE

[3243] USER NOT LOGGED IN | DEVICE1 | DEVICE2 | real_user2 | N/A | LIVE | No Data3

[3244] USER NOT LOGGED IN | DEVICE1 | DEVICE1 | real_user2 | N/A | LIVE | LIVE

[3245] DEVICE1 | USER NOT LOGGED IN | DEVICE2 | real_user2 | LIVE | N/A | LIVE

[3246] DEVICE1 | USER NOT LOGGED IN | DEVICE1 | real_user2 | LIVE | N/A | LIVE

[3247] DEVICE1 | DEVICE1 | DEVICE2 | real_user1 | LIVE | LIVE | No Data3

[3248] DEVICE1 | DEVICE1 | DEVICE1 | real_user1 | LIVE | LIVE | LIVE

[3249] DEVICE1 | DEVICE2 | DEVICE2 | real_user2 | LIVE | LIVE | LIVE

[3250] DEVICE1 | DEVICE1 | DEVICE2 | real_user1 | LIVE | LIVE | No Data3

[3251] DEVICE1 | DEVICE1 | DEVICE2 | Set NOT to mirror | LIVE | LIVE | DELAYED

[3252] DEVICE1 | DEVICE1 | DEVICE1 | Set NOT to mirror | LIVE | LIVE | DELAYED

[3253] DEVICE1 | DEVICE2 | DEVICE1 | Set NOT to mirror | LIVE | LIVE | DELAYED

[3254] DEVICE1 | DEVICE2 | DEVICE2 | Set NOT to mirror | LIVE | LIVE | DELAYED

[3255] Notes

[3256] 1.Trading Session: For trading session, we consider a user session successfully established and actively running on any of the following platforms:

[3257] - Trader Workstation (TWS)

[3258] - Mobile App

[3259] - Web Trader

[3260] - Client Portal

[3261] 2. Market data mirroring and sharing user selection: On the Client Portal, those functions are present in the section: Settings -> Account Settings -> Configure (gear) icon

[3262] 3. No Data: On the paper session, the trading platform will display a warning message containing: "...production username associated with this paper-trading username is also running on"...

# Part 36. Paper Trading Account definition

- URL: https://www.interactivebrokers.com/campus/glossary-terms/paper-trading-account/
- Text taken from: the page's `entry-content` element
- Paragraphs 3263–3278

[3263] [Open Account](https://ndcdyn.interactivebrokers.com/mkt/?src=glossPTAcc&url=%2FUniversal%2FApplication&utm_ibsource=glossPTAcc)

##### Paper Trading

[3264] Paper trading lets you use the full range of trading facilities in a simulated environment using real market conditions. Set-up paper trading using Client Portal.

[3265] Use this paper environment to learn trading features such as order types without risk, learn market dynamics in new exchanges and products, and simulate and test trading strategies.

[3266] When you use a paper trading account, you have limited access to Broker Portal functions. Paper trading accounts are created within 24 hours under normal business circumstances. You will be notified by email when the account is ready for trading.

[3267] All new clients automatically receive a paper trading account with 1,000,000 USD of paper trading Equity with Loan Value, and this equity will fluctuate as if the trades had executed in the real market. Older accounts may not have paper trading accounts.

[3268] Trading permissions, market data subscriptions, base currency, and other account configurations are the same as specified for your regular account.

[3269] Your Paper Trading account can be used on all our trading platforms including Client Portal, TWS and the IBKR Mobile App. At the time of login, you must select either the Live or Paper mode (above the username field) using the toggle. If you wish to trade in the paper trading account, kindly use the paper trading username and password.

##### API

[3270] IBKR’s Web API and TWS API can be used with IBKR paper accounts with minimal differences in functionality compared to live use. Paper trades are executed by the same simulator employed by IBKR’s own platforms.

##### Limitations

[3271] Although a Paper Trading Account simulates most aspects of a production account, you may encounter some differences due to its construction as a simulator with no execution or clearing abilities. These differences include but are not limited to:

[3272] No support for some order types including: VWAP, Auction, RFQ, and Pegged to Market.

[3273] Fills are simulated from the top of the book, no deep book access.

[3274] Limited combo trading.

[3275] Stops and other complex order types are always simulated in paper trading; this may result in slightly different behavior from a production account.

[3276] Penny trading for US Options is not supported. You will be able to submit the order, but it will not receive a penny fill.

[3277] The trade simulator will reject the remainder of any exchange-directed market order that partially executes. This may or may not match behavior of a real-world exchange. Market orders received while there is no quote on the opposite side will be held until the market data arrives (i.e. until the first partial fill).

[3278] Mutual Fund trading is not supported in a Paper Trader Account.

# Part 37. Using a Paper Account | Interactive Brokers | Documentation

- URL: https://www.interactivebrokers.com/docs/web-api/authentication/paper
- Text taken from: the page's `article` element
- Paragraphs 3279–3288

## Using a Paper Account

[3279] ||[View as Markdown](https://interactivebrokers.com/docs/web-api/authentication/paper.md)|This page is for Web API.

[3280] Customers are encouraged to authenticate and test with their Paper accounts before proceeding to live testing in the Web API. Users may notice that unlike other parts of Interactive Brokers, there is no slider to indicate a live or Paper account login. As such, customers must use their specific Paper username to authenticate.

[3281] You can find your Paper username by following these steps:

[3282] - Log in to the [Client Portal](https://ndcdyn.interactivebrokers.com/sso/Login)

[3283] - Select the Head & Shoulders Icon in the top-right corner.

[3284] - Click “Settings”.

[3285] - On the left under “Account Configuration” select “Paper Trading Account”

[3286] - You should see a Paper Trading Username, Paper Trading Account Number, as well as options for linking your Market Data.

[3287] - If you do not know your password already, it is recommended to select “Reset Paper Trading Password” to have a unique password for paper trading. This can be reset at any time.

[3288] You may now log in to the Client Portal Gateway using your newfound Paper Trading username and password.

# Part 38. Pacing Limitations | Interactive Brokers | Documentation

- URL: https://www.interactivebrokers.com/docs/web-api/trading/usage-and-availability/pacing-limitations
- Text taken from: the page's `article` element
- Paragraphs 3289–3321

[3289] [Usage and Availability](https://www.interactivebrokers.com/docs/web-api/trading/usage-and-availability/scheduled-server-maintenance)

## Pacing Limitations

[3290] ||[View as Markdown](https://interactivebrokers.com/docs/web-api/trading/usage-and-availability/pacing-limitations.md)|This page is for Web API.

[3291] Interactive Brokers currently enforces a global request rate limit of 10 requests per second for each authenticated username — that is, each Web API session.

[3292] Additionally, some endpoints are also subject to their own pacing limits as described in the table below.

[3293] When a rate limit is exceeded, the Web API will return a 429 Too Many Requests status code.

[3294] Violator IP addresses may be put in a penalty box for 10 minutes. After this period, the IP address is removed from the penalty box. Repeat violator IP addresses may be permanently blocked until the issue is resolved.

#### Per Endpoint Request Rate Limits

[3295] Endpoint | Method | Limit

[3296] /iserver/marketdata/snapshot | GET | 10 req/s

[3297] /iserver/marketdata/history | GET | 10 req/s or 50 req/minute

[3298] /iserver/scanner/params | GET | 1 req/15 mins

[3299] /iserver/scanner/run | POST | 1 req/sec

[3300] /iserver/trades | GET | 1 req/5 secs

[3301] /iserver/orders | GET | 1 req/5 secs

[3302] /iserver/account/pnl/partitioned | GET | 1 req/5 secs

[3303] /portfolio/accounts | GET | 1 req/5 secs

[3304] /portfolio/subaccounts | GET | 1 req/5 secs

[3305] /pa/performance | POST | 1 req/15 mins

[3306] /pa/summary | POST | 1 req/15 mins

[3307] /pa/transactions | POST | 1 req/15 mins

[3308] /fyi/unreadnumber | GET | 1 req/sec

[3309] /fyi/settings | GET | 1 req/sec

[3310] /fyi/settings/{typecode} | POST | 1 req/sec

[3311] /fyi/disclaimer/{typecode} | GET | 1 req/sec

[3312] /fyi/disclaimer/{typecode} | PUT | 1 req/sec

[3313] /fyi/deliveryoptions | GET | 1 req/sec

[3314] /fyi/deliveryoptions/email | PUT | 1 req/sec

[3315] /fyi/deliveryoptions/device | POST | 1 req/sec

[3316] /fyi/deliveryoptions/{deviceId} | DELETE | 1 req/sec

[3317] /fyi/notifications | GET | 1 req/sec

[3318] /fyi/notifications/more | GET | 1 req/sec

[3319] /fyi/notifications/{notificationId} | PUT | 1 req/sec

[3320] /tickle | GET | 1 req/sec

[3321] /sso/validate | GET | 1 req/min

# Part 39. Installing & Configuring TWS for the API

- URL: https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/
- Text taken from: the page's `main` element
- Paragraphs 3322–3413

###### Duration 8:19

###### Level Intermediate

[3322] To watch this video you must accept functional cookies.

##### Take Quiz

[3323] Log into IBKR Campus

#### Join IBKR Campus

[3324] - Take Traders' Academy quizzes and track your progress

[3325] - Create and manage your stock watchlists

[3326] - Get a free IBKR paper trading account

[3327] - Receive personalized content based on your interests

[3328] [Sign up for a free trial](https://ndcdyn.interactivebrokers.com/mkt/?src=campus46&url=%2FUniversal%2FApplication%3Fft%3DT%26spltst%3Dwww) [

###### Lesson 2 Quiz: Installing & Configuring TWS for the API

[3329] Score

[3330] - —— [1What is the TWS API?](javascript:void(0)) [quiz](javascript:void(0))

[3331] - —— [2Installing & Configuring TWS for the API](javascript:void(0)) [quiz](javascript:void(0))

[3332] - —— [3Downloading & Installing the TWS API](javascript:void(0)) [quiz](javascript:void(0))

[3333] - —— [4Essential components of TWS API programs](javascript:void(0)) [quiz](javascript:void(0))

[3334] - —— [5Defining Contracts in the TWS API](javascript:void(0)) [quiz](javascript:void(0))

[3335] - —— [6Python API - Requesting Market Data](javascript:void(0)) [quiz](javascript:void(0))

[3336] - —— [7Placing Orders using TWS Python API](javascript:void(0)) [quiz](javascript:void(0))

[3337] - —— [8TWS Python API Placing Complex Orders](javascript:void(0)) [quiz](javascript:void(0))

[3338] - —— [9Accessing Portfolio Data and Account Information](javascript:void(0)) [quiz](javascript:void(0))

[3339] - —— [10TWS Python API Market Parameters and Scanners](javascript:void(0)) [quiz](javascript:void(0))

[3340] - —— [11TWS Python API Concurrency Example](javascript:void(0)) [quiz](javascript:void(0))

[3341] - —— [FinalPython TWS API](javascript:void(0)) [Take quiz](javascript:void(0))

[3342] New to Interactive Brokers?

[3343] [Open Account](https://ndcdyn.interactivebrokers.com/mkt/?src=taPYTHONAcc&url=%2FUniversal%2FApplication)

[3344] In order to use the TWS API, clients must download and install the Trader Workstation or IB Gateway. All Interactive Brokers resources are linked in our documentation. If a user visits our IBKR Campus documentation, navigate to the TWS API directory. On this page, we will see a designated section for Download TWS or IB Gateway. Clicking the affiliated link will bring you to an affiliated downloads page.

[3345] On the download page for Trader Workstation you’ll notice that there are ‘Online’ versions which update automatically with new releases, as well as ‘Offline’ versions at the bottom which never update. When you go to the site, the server will automatically detect the operating system of your browser and provide the corresponding download automatically, however all versions of TWS are available for use with Windows, Linux, or Mac.

##### IB Gateway

[3346] The alternative to using TWS for API users is to use a program called IB Gateway. From an API perspective, IB Gateway is nearly identical to TWS. Any application that connects to and uses the API with TWS can also use IB Gateway. Please be aware that in this tutorial series, we will be working with and referencing Trader Workstation. However, please note that the two are synonymous, and the whole series can be followed using either application.

[3347] The major difference of IB Gateway is that it is entirely geared towards API functionality and does not provide access to account information via a GUI in the same way as TWS does. Because of this, it is a smaller application that requires fewer resources.

[3348] Equivalent versions of TWS and IB Gateway are always released together. For instance, if the current TWS Latest version is 10.19.1c, then the current IB Gateway Latest build is also 10.19.1c.

[3349] After deciding which application to run, users can download their given platform. Please be aware for Windows, MacOS, and Linux, after selecting your download option, Interactive will display exact platform specific instructions for this installation process.

##### Installing TWS for Windows or MacOS

[3350] For all platforms, we will assume the download will appear in our respective Downloads folder. For Windows, we should have a .exe file while MacOS will be provided with a .dmg. Clicking these executables should launch an identical Install Wizard. In our case, we can simply follow our default values and click “Next” throughout the program. This will install the Trader Workstation to a directory on C:\Jts. TWS will be installed locally, and a new icon will be created on the desktop.

##### Installing TWS for Linux

[3351] The process to install the Trader Workstation on Linux is only slightly different compared to the Windows and MacOS counterparts. For Linux distributions, after downloading the software, users will need to navigate to the corresponding Downloads directory in their terminal to find the program installer. Then, we can call chmod u+x on the sh file to allow the user to execute it. After updating the file’s permissions, we can call sudo ./tws-stable-standalone-linux.sh to run the executable and display an identical install wizard. Once again, we will follow the default install directory. In my case, it should be installed under my user directory.

[3352] Assuming I do not have a corresponding GUI for launching my applications, I can manually run the Trader Workstation by calling the launcher located with ./Jts/1019/tws. Users may find a different version number aside from 1019 in their installation.

##### Configuring Trader Workstation

[3353] Launching the Trader Workstation will bring up the TWS login screen which has inputs for a username and password. There is also an option where you can select to login to either your live or paper account. Paper accounts are compatible to use with the TWS API, and it is recommended to test all programs in a paper environment before moving to production trading.

[3354] If you don’t have an IB account, it’s possible to login to a demo account by clicking the link “Try the Demo” and using an email address instead.

[3355] To receive live or historical data from the API, it is necessary to first have live data permissions enabled in TWS. For most instrument types, this requires first having a live funded account with active market data subscriptions.

[3356] After you fully logged into TWS and it has loaded completely for the first time, there is a setting which must be enabled to allow the API connection, and several others which some users decide to configure differently for their applications. The API settings can be configured in the Global Configuration. For Trader Workstation, select the cog wheel in the top right corner. IB Gateway users should see an option for “Configure” and “Settings” to launch the same window.

[3357] After entering the Global Configuration, users can navigate to API then Settings on the left. The setting necessary to enable the socket client connections for Python is the first checkbox labelled “Enable ActiveX and Socket Clients”. The other settings which affect the initial connection are:

[3358] - The setting ‘Read-Only’ is enabled by default and will block all API orders. It must be unchecked to allow any orders from the API.

[3359] - “Socket Port”- By default, TWS uses socket port 7496 for live sessions and 7497 for paper sessions. IB Gateway by contrast uses 4001 for live sessions and 4002 for paper sessions. However these are just defaults, and can be modified as desired- the socket port in TWS must be configured to match the socket port used in the API clients’ connect() function.

[3360] Some additional settings that are necessary for escalating issues with Customer Support revolve around API Logging. To enable logging of API messages for troubleshooting specific API issues there are three notable settings:

[3361] - “Create API Message Log” – Used to create an API log file which will record all API messages.

[3362] - “Include market data in API log file” will include all market data returned by this request in the log.

[3363] - “Logging Level” is a dropdown menu to adjust the information present in the logs. If this is set to the highest level called “Detail”, the API logs will document all API Traffic to and from the Trader Workstation.

[3364] After enabling these settings, users can click Apply then OK at the bottom to confirm and save these changes.

[3365] [TWS Settings](https://www.interactivebrokers.com/campus/ibkr-api-page/twsapi-doc/#tws-settings)

##### Join The Conversation

[3366] For specific platform feedback and suggestions, please submit it directly to our team using [these instructions](https://www.interactivebrokers.com/faq?id=32653353).

[3367] If you have an account-specific question or concern, please reach out to [Client Services](https://www.interactivebrokers.com/mkt/?src=smreplycampus&url=/en/support/customer-service.php?p=contact).

[3368] We encourage you to look through our [FAQs](https://www.interactivebrokers.com/en/general/contact/ibot-container.php) before posting. Your question may already be covered!

[3369] [Visit IBKR.com](https://www.interactivebrokers.com/mkt/?src=smreplycampus&url=%2Fen%2Fwhyib%2Foverview.php) [Open an IBKR Account](https://ndcdyn.interactivebrokers.com//mkt/?src=smreplycampus&url=%2FUniversal%2FApplication)

###### [ ](https://www.facebook.com/InteractiveBrokers/) [ ](https://www.linkedin.com/company/interactive-brokers) [ ](https://x.com/ibkr) [ ](https://www.youtube.com/interactivebrokers)

[3370] 18 thoughts on “Installing & Configuring TWS for the API”

[3371] Hi, I am now trying to connect python with TWS. Everything went smoothly until the last bit: I got an error when running the test code: ERROR -1 2157 Sec-def data farm connection is broken:secdefhk. I am using Spyder and I am currently in mainland China. I tried using VPN but it doesn’t help either. Could you please help me to solve this error? Thank you very much!

[3372] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-199742)

[3373] Hi Wanlu, we appreciate your question. For this inquiry, please open a web ticket in Client Portal (click the “Help?” in the upper right menu, then “Secure Message Center”). The best category to choose is “API.” Our API experts will be able to help you out from there!

[3374] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-199957)

[3375] API support is not available for accounts that support commission free trading.

[3376] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-224644)

[3377] Hello, we appreciate your question. At this time, APIs are not available for IBKR Lite accounts. Please view the link below to determine which plan is best for you: [https://www.interactivebrokers.com/en/index.php?f=45500](https://www.interactivebrokers.com/en/index.php?f=45500)

[3378] We hope this helps.

[3379] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-224759)

[3380] Bonjour mes graphiques sur l’euronext ne sont pas en direct comment y remedier svp

[3381] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-256920)

[3382] Hello, thank you for asking. Please ensure that you have the correct market data package to see pricing on bonds: [https://www.interactivebrokers.com/faq?id=35796995](https://www.interactivebrokers.com/faq?id=35796995) Please note that you will only be able to view Bond market data if the account has approved Bond Trading Permissions: [https://www.interactivebrokers.com/faq?id=27271500](https://www.interactivebrokers.com/faq?id=27271500) Please view this FAQ for instructions to get real-time charts in TWS: [https://www.interactivebrokers.com/faq?id=40347241](https://www.interactivebrokers.com/faq?id=40347241)

[3383] We hope this helps!

[3384] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-257120)

[3385] i tried connecting machine A with live 7496 and machine B with paper 4002, when i fetch tsla current price , it returns nan. Is it not able to work concurrently?

[3386] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-278627)

[3387] Hello, thank you for reaching out. There are no inherent issues with running both live and paper at the same time. While Interactive Brokers does not return a “nan” value, it may be that the specific value you are looking for is not currently available. It may be that you are not currently subscribed to market data, and so you may be receiving values such as “DELAYED_BID” rather than the standard “BID” value you may be looking for. Please submit a detailed web ticket with logs under the category “API”. One of our API experts would be happy to guide you! [https://spr.ly/IBKR_TicketCampus](https://spr.ly/IBKR_TicketCampus) For instructions to enable and upload logs, please view: [https://ibkrcampus.com/ibkr-api-page/trader-workstation-api/#api-logs](https://ibkrcampus.com/ibkr-api-page/trader-workstation-api/#api-logs) How to upload logs: [https://ibkrcampus.com/ibkr-api-page/trader-workstation-api/#log-upload](https://ibkrcampus.com/ibkr-api-page/trader-workstation-api/#log-upload)

[3388] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-300769)

[3389] “Enable ActiveX and Socket Clients” is a setting that doesn’t exist in IB Gateway 10.38.1c.

[3390] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-301137)

[3391] Hello Michael, thank you for reaching out. This is considered expected behavior for the IB Gateway as the platform can only function, beyond authentication, using the API. As a result, the setting is enabled automatically. Please create a web ticket for this inquiry; we have a category specifically for “API.” One of our API experts will be happy to guide you! [https://spr.ly/IBKR_TicketCampus](https://spr.ly/IBKR_TicketCampus)

[3392] We hope this information is helpful!

[3393] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-303860)

[3394] Hi, In the latest IB Gateway, the API setting does not option to select “ENABLE ActiveX and Socket Clients”. How should I proceed? Thanks.

[3395] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-302846)

[3396] Hello John, thank you for reaching out. This is considered expected behavior for the IB Gateway as the platform can only function, beyond authentication, using the API. As a result, the setting is enabled automatically. We hope this helps!

[3397] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-307593)

[3398] hi, I tried to set up the ib gateway and enabling the ip address localhost by adding entry 192.168.1.* I tried connecting from a different machine in the localhost but I am getting this timeout error ib.connect(‘192.168.1.209’, 4002, clientId=1) 2025-09-11 20:55:49,251 ib_insync.client INFO Connecting to 192.168.1.209:4002 with clientId 1… 2025-09-11 20:55:49,259 ib_insync.client INFO Connected 2025-09-11 20:55:49,266 ib_insync.client INFO Disconnected. 2025-09-11 20:55:53,261 ib_insync.client INFO Disconnecting 2025-09-11 20:55:53,261 ib_insync.client ERROR API connection failed: TimeoutError() What could be the issue here? please help.

[3399] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-313339)

[3400] Hi Bill, thank you for reaching out. Please be aware Interactive Brokers doe not support ib_insync, as well as understanding that ib_insync is based on a legacy release of the TWS API and is known to have several faulty behaviors due to the version discrepancy. With that said, please be sure to enable your API-host’s IP address as a trusted IP as noted in our [Remote TWS API Connections with Trader Workstation](https://www.interactivebrokers.com/campus/ibkr-api-page/twsapi-doc/#remote-connection) documentation.

[3401] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-315374)

[3402] WHEN I INSTALLED IBAPI VERSION 10.37.2 , THE SYSTEM ASKED FOR PROTOBUF 5.29.3 AND AFTER I INSTALLED PROTOBUF 5.29.3 JUST AS ITS REQUIREMENT, THE SYSTEM REPORTED “ModuleNotFoundError: No module named ‘ibapi.protobuf” SEEMS IT IS AN ENDLESS PROBLEM SINCE I HAVE INSTALLED TWS API AND THE PROTOBUF AGAIN AND AGAIN.

[3403] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-319559)

[3404] Hello. There is a daily system rest that IBKR does between 00:15 ET – 01:45 ET that blocks orders/causes issues. Is there a workaround or setting to prevent disruption during this daily system maintenance window?

[3405] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-321316)

[3406] Hello, thank you for asking. No, there is no work around. You can view our system availability at any time on our webpage: [https://spr.ly/SystemStatuscampus](https://spr.ly/SystemStatuscampus)

[3407] We hope this helps!

[3408] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-321784)

[3409] TWS API v10.37.2 has some issues in the code. First, the setup file says that is requires protobuf version 5.29.3; however, through the modules the script instructs code to be generated in 5.29.4. Second in the *_pb2 files, many of the imports are not correct. They are inserted with correctly referencing ibapi. For example, in OpenOrder_pb2.py there is an import: import Contract_pb2 as Contract__pb2 This should say from ibapi. protobuf import Contract_pb2 as Contract__pb2 Fix these errors. Why am I having to fix this code?

[3410] [Reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#comment-347366)

#### Leave a Reply [Cancel reply](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/#respond)

###### Disclosure: Interactive Brokers

[3411] The analysis in this material is provided for information only and is not and should not be construed as an offer to sell or the solicitation of an offer to buy any security. To the extent that this material discusses general market activity, industry or sector trends or other broad-based economic or political conditions, it should not be construed as research or investment advice. To the extent that it includes references to specific securities, commodities, currencies, or other instruments, those references do not constitute a recommendation by IBKR to buy, sell or hold such investments. This material does not and is not intended to take into account the particular financial conditions, investment objectives or requirements of individual customers. Before acting on this material, you should consider whether it is suitable for your particular circumstances and, as necessary, seek professional advice.

[3412] The views and opinions expressed herein are those of the author and do not necessarily reflect the views of Interactive Brokers, its affiliates, or its employees.

###### Disclosure: API Examples Discussed

[3413] Please keep in mind that the examples discussed in this material are purely for technical demonstration purposes, and do not constitute trading advice. Also, it is important to remember that placing trades in a paper account is recommended before any live trading.
