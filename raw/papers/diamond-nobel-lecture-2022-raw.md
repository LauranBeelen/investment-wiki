# Raw capture: Financial Intermediaries and Financial Crises

- Original: https://www.nobelprize.org/uploads/2025/03/diamond-lecture.pdf
- Retrieved: 2026-12-25
- File: 36 pages, 2,494,841 bytes, SHA-256 `6e6a2c7a9089134fde67b5c74fff249a23de369a22f9b28f96410e93b50aa44d`
- Author as the file states it: Douglas W. Diamond
- Method: text taken from the PDF with pdftotext version 24.02.0, in reading order. Figures are not captured. Tables and formulas come out as loose text.
- Citing: each page begins with a line `[p. N]`. N is the page's position in the file, counted from 1, which is not always the number printed on the page.
- Pages with little or no text: none

Everything below this line is the extracted text, unedited.

---

[p. 1]

218

THE NOBEL PRIZES

Financial Intermediaries
and Financial Crises
Prize Lecture, 8 December 2022 by
Douglas W. Diamond1,
University of Chicago Booth School of Business
and National Bureau of Economic Research, USA.

I. INTRODUCTION
Financial intermediaries are an important part of the financial system.
Intermediaries today include banks, securitization vehicles, and more
generally, shadow banks. They stand between investors who want to
deploy their savings and borrowers who need funding. While financial
markets channel some of this funding directly, even in financially developed economies there remains an important role for financial intermediation. My research on the theory of financial intermediation seeks to
understand how financial intermediaries are best structured as well as the
benefits and costs of the structure.
This lecture has several goals. First, it describes some of my background that influences my interest and my approach to this area. It goes
on to provide a non-technical explanation of my first two models of intermediaries, as well as their implications. I share my current thinking on
these models, in light of subsequent financial disruptions and crises.
Next, I provide an overview of some of my subsequent research on financial intermediation (especially that with Raghuram Rajan) and compare
my research to theories of financial constraints based on the value of col1. I gratefully acknowledge very helpful comments from Elizabeth Cammack Diamond, Phil Dybvig,
Lars Hansen, Yunzhi Hu, Anil Kashyap, Jessica Li, Lubos Pastor and Raghuram Rajan.

[p. 2]

Douglas W. Diamond Lecture

lateral. Finally, I describe my research on short-term debt issued by
non-financial firms.
II. BACKGROUND
My research on financial intermediation began when I was a graduate student at the economics department of Yale University. My goal at that time
was to understand why banks exist. The answer turned out to show how
and why financial intermediaries can write contracts that allow better
outcomes than financing directly. Because the results identify some problems that intermediaries solve and what their contracts do, they can be
useful for understanding the effects of regulations on the form of these
contracts and how intermediaries have macroeconomic effects.
My first exposure to economics was in my third year of high school, in
a seminar course on capitalism, where we read Milton Friedman’s Capitalism and Freedom, Friedman (1962). In my last year of high school, I
helped lead discussions of Paul Samuelson’s classic textbook, Economics,
Samuelson (1970). Economics made sense to me, but my plan was to
become a molecular biologist. I applied to Brown University in part
because I thought that it had good access to undergraduate research in
science.
At Brown, I found that I was more interested in (and better at) economics than in biological science. I took an amazing and transformational
course in my senior year. In it, we read one of the best books in economics, A Monetary History of the United States, written by Milton Friedman
and Anna Jacobson Schwartz, Friedman and Schwartz (1971). The book
provides detailed descriptions of how monetary policy is made and the
effects that it has. The discussion that had the biggest impact on me concerned the United States in the 1930s and the interaction between monetary policy, bank failures, and bank runs. Friedman and Schwartz
describe the bank failures of the period and ascribe many of them to the
Federal Reserve’s unexpected unwillingness to serve as a lender of last
resort. Bank failures and tight monetary policy led to a reduced supply of
money, and this led to a falling price level. They argued that this was the
way that bank failures damaged the economy. This fascinating argument
made me curious about the financial system and monetary economics. It
is interesting to note that this book also helped to form Ben Bernanke’s
research interests after Stanley Fischer suggested it to him in graduate
school. Discussions with Professor Jerome Stein during and after the
course helped me understand the process of economic research. Stein
was a monetarist like Friedman, but he was a student of James Tobin, a
Keynesian. He had the highest respect for both Friedman and Tobin. He
encouraged me to go to Yale to work with Tobin.
I began to study in the economics department at Yale in 1975. Some

219

[p. 3]

220

THE NOBEL PRIZES

ideas from the emerging field of financial economics showed up in the
first-year macroeconomics courses. James Tobin put financial markets
and intermediaries at the center of his models of the effects of monetary
and fiscal policy. I soon met Martin Shubik who was working on a theory
of money and financial institutions. He pointed out many unsatisfactory
predictions of the competitive market general equilibrium theory, as well
as many questions that this theory could not address. Nothing could be
more useful to someone looking for a topic to study. Martin’s research
used noncooperative game theory to model trade with money and price
formation as a playable game. Banks were important in payments and the
price formation mechanism. Although I never succeeded in adopting his
methodology, I learned that one could use game theory to reexamine
important applied issues in economics.
I learned about progress in financial economics during three summers as a research assistant at the financial studies section of the Federal Reserve Board of Governors. I realized that I could not understand
banks unless I had a better understanding of financial markets. After
discovering that Yale had no course offerings on financial economics, I
arranged to take John Lintner’s course at Harvard. Between that course
and a careful reading of the detailed lecture notes from Robert Merton’s
course at MIT, I became familiar with a good part of the research in the
area. I took my oral field exams in the fields of Finance and Money,
where I first met Steve Ross, who was one of my examiners in Finance.
He joined the Yale faculty the following fall (1977). I managed to pass
the exams. I took Steve’s financial economics course that fall and got a
much better understanding of financial research. Steve presented one of
the first models of optimal contracts between agents and principals in
Ross (1973). Steve later became my main advisor and mentor. He taught
me how to do research and how to better develop my ideas into transparent models.
Much of the theory in finance was real (non-monetary) and based on
perfectly competitive, informationally efficient markets. Corporate
finance researchers were trying to overcome the Modigliani and Miller
(1958) result on the irrelevance of capital structure. Incentives provision
and agency theory had entered the field, along with studies of markets
with private information. There was not much theory about financial
intermediaries. Black (1975) argued that information revealed in equity
market prices made obsolete many historic roles of banks. This motivated
me to seek a possible role for banks in the presence of modern and informationally efficient financial markets.

[p. 4]

Douglas W. Diamond Lecture

III. WHY DO WE NEED A THEORY OF FINANCIAL
INTERMEDIATION?
I started by asking why one should add a layer between borrowers and
investors. The answer in a competitive market must be that the extra
layer has benefits that exceed its costs. Before the 1980s, the primary
models of financial intermediaries assumed that intermediaries reduce
transaction costs. A production function for producing financial assets
and liabilities was assumed, and intermediaries with lower transaction
costs than individuals were analyzed using neoclassical production theory and trade in financial markets (for surveys see Baltensperger (1980)
and Benston and Smith (1976)). Some of the results described in this lecture do result in reduced costs, but the goal is to understand why financial
intermediation reduces the costs.
My approach to understanding the role of financial intermediaries has
been to think about the mechanisms they design and the contracts they
write, and about how these affect real economic outcomes. These mechanisms go beyond what one can do by trading in financial markets. What
good things can intermediaries do, and what other effects do they have? I
next explore one approach to answering these questions.
IV. FINANCIAL INTERMEDIATION AND DELEGATED MONITORING
Financial Intermediation and Delegated Monitoring, published as Diamond
(1984) but originally from my doctoral dissertation, Diamond (1980), asks
the question: If investments in or loans to business borrowers might need
monitoring, what is the best way to set up financial contracts? I provide a
very simple example of the model, without many details. A more detailed
example is in Diamond (1996).
Consider a borrower who needs to raise a large quantity of funding.
Investors and borrowers are risk neutral, but borrowers have no funds of
their own, and each investor’s spare funds to invest are small relative to
the amount needed to fund the borrower’s project. For concreteness, suppose the borrower needs to raise 1, while each investor has 1/m units to
invest, implying that a borrower needs to raise capital from at least m
investors. I assume that m is very large, say m = 10,000. Each investor
requires an expected rate of return of 5%. Therefore, the borrower must
offer investors as a whole an expected repayment of 1.05. There is uncertainty about how much the borrower can actually repay. The investors
know if they lend 1 to a borrower, the borrower’s project will produce
either 2 or 1, and the probability is 1/2 for each outcome. The expected
value of the cash that the borrower will have is 1.5. Because this exceeds
the expected return that investors require, all investors and the borrower
agree that the borrower has a profitable, positive net present value project
to fund. Because we will see that one needs to provide incentives for the

221

[p. 5]

222

THE NOBEL PRIZES

borrower to repay investors and only the borrower will observe how profitable it turns out to be, it is challenging to design a financing arrangement where the investors will be repaid enough to induce them to invest
(providing them an expected repayment of at least 1.05 in total).
A. Providing incentives to repay via financial contracts
There are many conflicts of interest in finance, but the most important
one involves getting borrowers to repay investors when borrowers may
prefer other ways to spend the cash flow that the project produces. They
could spend it themselves, on various investments and projects that may
or may not be profitable, or they could do more nefarious things with it,
such as investing in a shady deal with a brother-in-law. How do we provide incentives to overcome these preexisting conflicts of interest? One
way, monitoring, requires acquiring detailed information about the borrower’s activities and requires decision making by investors. I defer a discussion of that option for now.
The other option to resolve the conflict is to write a contract that
imposes a penalty on the borrower who doesn’t repay, or more generally,
a contract that sets penalties as a function of how much the borrower
repays. This (complete) financial contract specifies in advance the penalties and consequences of each possible payment amount. It depends only
on the amount paid and requires no extra information or decision making
by investors. I will refer to the penalties as foreclosure, and focus on foreclosure as an example of a penalty, for the following reason. If you do not
pay your home mortgage, the lender then has the right to take the house
away from you. The lender may not get high recovery from selling the
house, but that is only one effect of taking away the house. If you have
children, a move might mean they have to go to another school district,
which will cause family stress. There may also be stigma from failing to
repay. This stress and stigma are penalties to the borrower. The borrower
will generally value the loan collateral much more than the lender does,
and would be willing to pay more than the lender’s value of collateral to
avoid foreclosure. To keep this example simple, I assume that the borrower will not repay at all if there will never be a penalty or foreclosure.
The investors would like to impose a penalty for low payments to give
incentives for higher payments. There are two possible penalties. The
investor can liquidate the collateral if the borrower pays too little, preventing the borrower from absconding with it, or the investor can impose
a nonmonetary penalty on the borrower.2 Bankruptcy in the world today
2. Diamond (1984) assumes a non-pecuniary penalty on the borrower. Diamond (1996) assumes that
liquidation or foreclosure reduces investor and borrower payoffs to zero. Townsend (1979) assumes
contractual commitment to judicial verification of the borrower’s cash after a default, reducing
borrower payoffs to zero and subtracting a fixed cost from total investor payoffs.

[p. 6]

Douglas W. Diamond Lecture

is some combination of these two actions. In ancient history, nonmonetary penalties, such as debtors’ prison and physical penalties, were very
common. Such sanctions are now illegal, but the loss of reputation of a
borrower is similar to a sanction.
Imposing penalties or taking collateral away from its best use is inefficient. Presumably, there was no great joy for an investor in sending anyone to debtors’ prison, but the fact that you might face imprisonment
served to increase your incentive to repay. The good news about foreclosure is that it makes the borrower repay what is owed, but the bad news is
that imposing this penalty is tremendously inefficient. As an investor, you
do not want to do it very often, both because it inefficiently hurts the borrower and it may also reduce what an investor can recover.
The optimal financial contract specifies a constant amount to repay,
essentially saying, “If you pay investors this amount, there won’t be foreclosure. Pay any smaller amount, and there will be.” In the example considered here, the optimal way to impose it produces a simple debt contract without any other covenants or terms.3 This type of debt is the optimal financial contract. If the penalty is sufficient, the borrower will repay
whenever possible. However, if the borrower owes more than 1 and only
has 1, the investors will foreclose. This is bad for the borrower. To keep
this simple, I assume that the penalty is sufficiently large that the prospect of imposing it will induce the borrower to repay. This may also be
bad for the investors (destroying some of the cash of 1).
Let me introduce some notation for readers desiring a bit more precision (feel free to skip this paragraph, I do not use any of this elsewhere).
If the borrower has cash of V and pays the investors P, the borrower’s
payoff is V–P if there is no foreclosure specified for paying P. Any payment that leads to foreclosure gives the borrower a total payoff of B and
the investors as a whole a total payoff of I. The borrower will prefer to pay
P, if possible, instead of a payment that leads to foreclosure whenever V–
P≥B. To keep the example simple, assume that B=0 (foreclosure drives
borrower payoff to zero). Foreclosure is inefficient when the sum of investor and borrower payoffs from foreclosure is less than the value of cash
available, or I+B<V. I assume this and for most of the example, I will
assume that I=0 and all cash is destroyed by foreclosure.
If the borrower had a constant amount available to repay, the debt contract with foreclosure would work perfectly: specify an amount below
that constant amount of cash and the borrower would pay and the foreclosure would never happen. Recall, however, that there is uncertainty
about how much the borrower can actually repay. The investors lend 1 to
3. In Diamond (1984) there are many possible realized cash flows. Debt remains the optimal contract
where the size of the penalty depends on the amount repaid, and there is no penalty if the debt is
fully repaid.

223

[p. 7]

224

THE NOBEL PRIZES

a firm whose project will produce either 2 or 1 in cash, and the probability
is 1/2 for each outcome. Because investors need the borrower to pay back
more than 1 (to average 1.05), the borrower will not always be able to pay
the amount that avoids foreclosure, and they must write a contract that
imposes foreclosure with probability 1/2. That would either cause credit
to be tremendously expensive to the borrower, or if investors’ recovery is
sufficiently reduced by foreclosure, investors would not be willing to lend
in the first place. For example, if the investors recover nothing from foreclosure, then half of the time, the investors get at most 2 and the other
half they get nothing. Suppose that each investor requires at least a 1.05
expected repayment. In that case, none would be willing to lend (each
investor would receive an expected repayment of at most 1).
The average value of the cash that the borrower has, the expected
value, is 1.5. If there were no uncertainty and the borrower always had 1.5,
debt contracts enforced by foreclosure would work perfectly. Even with
uncertainty about cash to repay, the best financial contract is debt with
foreclosure. In this example, it just works so poorly that the investors will
not directly lend to the borrower.
B. Monitoring
Another way to overcome the payment conflict of interest involves monitoring. Each investor can continuously monitor a borrower’s business to
make sure that these conflicts do not arise, and then the borrower will
repay without ever having to foreclose. There are many interpretations of
this monitoring. One is to be actively involved in decision making and
approve or disapprove transactions funding activities that will not lead to
repayment (such as using the cash generated by the project to fund illicit
deals with one’s brother-in-law, or another transaction that does not benefit investors sufficiently). The authority to block such transactions based on
monitoring could come from loan covenants restricting certain types of
borrower decisions. These covenants are useful only if monitoring allows
the lender to observe the transactions. Another interpretation is for the
investors to monitor the value of the borrower’s operations and learn
whether the cash from the project is 1 or 2. Then, instead of inefficiently
foreclosing whenever too little is repaid, the investors who monitor can
instead use the threat of liquidation and offer to refrain from liquidation so
long as the borrower repays as much as possible. The investors can offer to
accept 1 when that is the amount of cash available, but not when it is 2.
This policy leads the borrower to pay the promised amount when cash is 2
and pay 1 when cash is 1. In this second interpretation, I assume that the
investors have all of the bargaining power and will offer to accept less than
the amount promised only when cash is 1. In either case, the costly monitoring is an alternative to using foreclosure that destroys value.

[p. 8]

Douglas W. Diamond Lecture

Monitoring takes time and resources. There are up-front costs of monitoring, such as learning about the operations of a borrower’s business.
We will see that it becomes exceedingly costly when the borrower raises
funds from many small investors (in our example, 10,000 investors). If it
costs K to monitor, the total cost if m investors monitor is mK. If the benefit of monitoring to the borrower and investors is less than mK, then
investors will never monitor. If, in addition, unmonitored lending (with
foreclosure to provide incentives) does not provide investors with the
expected return they require, then borrowing directly is not feasible. The
next section uses the example above to illustrate this.
C. Direct finance without monitoring
In the prior example, direct finance without monitoring is not feasible.
When foreclosure leads to a zero recovery, then the expected return from
investing is at most 1 (receiving at most two with probability one half and
zero with probability one half), and this is below the 1.05 rate of return
required by investors. If the borrower instead had a project that was sufficiently more profitable or safer, direct finance without monitoring would
be available. For instance, if the project paid either 3 or 1 with equal probability, or if the probability of the project paying 2 was much higher than
it paying 1, then direct financing would be possible.
D. Direct finance with monitoring
With monitoring, the borrower can repay an expected amount up to 1.5,
the full expected value of cash flows. Recall that direct finance involves
10,000 small investors, each making a small investment. Suppose monitoring costs K>0. The cost of direct and duplicated monitoring of each
small loan by each investor is incurred when making the loan. The total
cost of monitoring is 10,000 K and the expected net repayment after
monitoring cost is no more than 1.5 –10,000 K. This must exceed 1.05 for
investors to be willing to lend, which requires that
. If monitoring costs more than this, it would not be profitable for
each investor to monitor their loan. Direct finance with monitoring would
be too expensive, so the best possible direct lending contract would be an
unmonitored debt contract. But, when a borrower faces this volatile cash
flow, although the best direct lending contract for this situation is unmonitored debt, this contract works poorly. Neither type of direct finance
allows the borrower to raise funding.
Note that if the cost of monitoring were small enough,
, it
would allow monitored direct finance, but this would lead to a large duplication of effort. If possible, it would make more sense to delegate the
monitoring and incur the cost only one time.

225

[p. 9]

226

THE NOBEL PRIZES

E. Delegated Monitoring
Instead of having all 10,000 investors monitor their loans, we delegate the
monitoring to one person called a banker. As it will turn out, the best contract to provide these incentives is the contract that banks use. That is,
the bank contract structure is an optimal way to provide incentives for
delegated monitoring. This is the main insight of Diamond (1984).
If monitoring of the firm and its cash flows is delegated to a banker, the
borrower and the banker will know what was monitored. This monitoring
will ensure that the borrower repays the banker. The question is, how do
we get the bank to repay the investors? The banker can see, for example,
whether the borrower and the brother-in-law are doing a deal, but the
investors still cannot see that. Imagine the banker, the brother-in-law and
the borrower get together and decide to say, “Let’s just tell them we only
have 1. We’re not going to pay them more than that.” The investors will
only know how much the bank repays them, not the actual amount the
borrower could pay to the bank. Without monitoring, we had a conflict of
interest between the borrower and investors. With delegated monitoring,
we inserted the banker to resolve the problem with the borrower, but it
creates an added conflict of interest with the investors.
Just as in the earlier example with direct finance, there is a way to
resolve this added conflict of interest. In that case, the borrower had to
repay the investors, and if the borrower paid too little, there was a foreclosure. In this case, the bank writes a debt contract that specifies that if
it pays too little, the default forces foreclosure on the bank. This threat of
bank failure turns out to be a great incentive for the bank to monitor borrowers and to repay investors.
The optimal contract between the bank and investors (in this context,
depositors) to provide incentives for delegated monitoring is a debt contract issued by the bank promising to pay the depositors. The bank will
fail if it defaults on its contract and pays too little. The bank gets zero if it
fails. This forces the bank to pay depositors. In addition, if the bank
doesn’t monitor, it won’t have enough money to pay investors, and there
will be a default. The bank will monitor as long as the value of its residual
inside equity claim (a bonus pool from what is left after collecting loans
and paying deposits) exceeds the cost of monitoring.
For this contract to provide incentives and be cost effective regarding
the delegated monitoring, the bank has to be large and diversified. To
understand why diversification is beneficial, consider this extreme example of perfect diversification. Suppose the bank makes many loans, and
assume that exactly half of the borrowers’ projects will produce a return
of 2 and the other half will produce 1. There’s no uncertainty about the
amount the average borrower is going to pay, and the amount of cash that
the bank could collect from the loans will always be up to 1.5. What inves-

[p. 10]

Douglas W. Diamond Lecture

tors do not know is which borrowers will have 2, and which borrowers
will have 1, but it turns out that they do not need to know that.
Investors require a 5% expected rate of return, and this implies that the
bank must promise depositors collectively at least 1.05 per borrower. The
bank can always collect up to 1.5 per borrower, so any promised payment
to depositors above 1.05 and below 1.5 per borrower can be made with
certainty and will attract deposits. The promised payment from the borrower to the bank must be set a bit above 1.05 to leave a sufficient bonus
payment to the banker to provide incentives to monitor and to avoid
defaulting on the deposits. The bank will never fail. In this best case, bank
diversification means foreclosure will never be needed, but will only be a
threat. The bank issues perfectly safe deposits.
This is perfect diversification, but in the real world and Diamond
(1984), banks have imperfect diversification. Banks are going to fail sometimes – maybe because they are small or exposed to a common source of
risk such as the prospects of one industry, or maybe because they are very
large but still extremely exposed to macroeconomic aggregate risks.
It is important that banks diversify and limit their exposure to aggregate risks. Banks can hedge some aggregate risks in markets. Banks might
not have a sufficiently strong incentive to stay diversified and hedged if no
one could see the choice. Because banks do not (or cannot) commit contractually to stay diversified and hedge aggregate risks, bank supervisors
and regulators need to make sure they do both in order to make banks
safe and efficient. Even if banks could contractually commit to diversification and hedging, there is an added role for supervision if there are negative external effects of their failure on other parts of the financial system.
There has been a focus on diversification and hedging in supervision and
regulation, but since the 2008–09 financial crisis, stress tests have explicitly looked at the aggregate risks on bank balance sheets. They measure
how exposed a financial institution is to large aggregate macroeconomic
shocks that might bring down a diversified bank or even the financial system. In addition to measuring and limiting these risks, enforcing substantial diversification within a large bank is essential for banking to work
well.
This contract structure provides optimal incentives for delegated monitoring using diversification of assets and issuing debt claims to investors.
A modern name for it is pooling and tranching. Pooling is just another
name for diversification: take a large number of imperfectly correlated
loans and put their returns into a pool from which to pay claims to investors. Tranching refers in this context to giving investors senior claims, and
having the banker retain some junior (inside) claims on the diversified
pool to incentivize monitoring and payment. This structure also resolves
many other financial conflicts of interest, such as the costly screening out

227

[p. 11]

228

THE NOBEL PRIZES

of bad loans at the origination stage. DeMarzo (2005) presents a more
general model of this. Most securitizations of financial assets use this
contract structure, replicating this structure first used by banks.
As mentioned before, diversification does not work perfectly to eliminate risk, particularly when asset returns become highly correlated. We
saw this in the housing crisis of 2008–09: when house prices went down
worldwide and in the United States, in particular, the correlation between
mortgage defaults increased dramatically. The diversification effect from
pooling almost disappeared, and senior mortgage-backed securities
became, unexpectedly, much riskier.
Nonetheless, in most situations, implementing delegated monitoring
with pooling and tranching is an important and widely used financial
technology. It provides incentives for bankers to take actions to increase
the repayments of loans they make. These loans represent the intermediary’s assets. Section V describes a contracting technology that improves
the characteristics of an intermediary’s liabilities.
Bernanke (1983) presents empirical evidence that bank failures in the
1930s led to adverse effects on subsequent access to credit. His interpretation of this finding is that the failures removed institutions with the
ability to distinguish good and bad borrowers. A related interpretation is
that a given bank’s failure would destroy information. This would make it
difficult for the bank’s existing borrowers to get monitored finance, forcing some of them to raise costly direct finance or lose all access to
finance.
F. The choice between bank loans and directly placed debt
A borrower with a sufficiently profitable project with low volatility of cash
can use the threat of foreclosure to commit to repaying debt without frequently incurring the costs of foreclosure. Such a borrower would prefer
direct finance to bank loans. There is a related point based on lending
dynamics: new borrowers without good reputations will borrow from
banks, whereas those that survive and get better credit ratings will issue
directly placed debt.
Diamond (1991b) considers bank monitoring that can resolve an added
conflict of interest where borrowers with limited liability may prefer risky
projects (which is sometimes referred to as risk shifting; see Fama and
Miller (1972) and Jensen and Meckling (1976)). Young borrowers without
a good reputation have poor incentives; they would prefer to choose
excessively risky projects if not monitored, and they must borrow from
banks. Some of these borrowers always have risky projects, even when
monitored. A borrower who repays monitored bank loans for a long time
without default acquires a reputation consistent with not always choosing risky projects and this reputation would be lost on default. Once this

[p. 12]

Douglas W. Diamond Lecture

reputation is acquired, it deters the borrower from choosing risky projects
(reputation loss is a penalty that overcomes limited liability) and the successful borrower then issues unmonitored direct finance: directly placed
debt.
V. BANK RUNS, DEPOSIT INSURANCE AND LIQUIDITY
Diamond and Dybvig (1983), which I wrote with Phil Dybvig, studies
another reason why it is beneficial to have banks (or other intermediaries)
in the middle between asset holdings and investors, and why the intermediaries use particular financial contracts. The focus is on the bank’s liabilities, specifically why banks issue so much short-term debt to finance
long-term illiquid assets. We asked why do the banks choose to write contracts that leave them subject to runs if runs are so bad?
We assume that the bank’s assets are long-term and safe if held to
maturity, but illiquid. We show why the bank’s liabilities, its deposits,
should be short-term debt and more liquid than its assets. This will imply
that an investor who holds assets through a bank has an advantage relative to an investor who holds the same assets directly.
Bank deposits end up being more liquid than bank loans. The bank
offers a deposit whose one-period return is higher than the return from
holding and then liquidating a bank loan after one period. Bank deposits
then provide some insurance against needing to get out fast. That is the
first part of our model. We also demonstrate that banks should do this
because sufficiently risk-averse investors prefer the liquid assets to illiquid ones. Investors prefer liquid assets because they do not know how
long they will want to hold those assets. They might hold them for one
period, or they might not need them right away and hold them for two
periods. There is an important liquidity risk: even though these assets are
safe, each investor holding directly faces the risk that they might need to
get out early and get a low value, despite the fact that they will get a high
value if they can hold to maturity. Liquidity is a form of insurance against
the low payoff caused by an early need for funds.
I now reconsider and illustrate the ideas in Diamond and Dybvig (1983)
and its simplified version in Diamond (2007).
There is an illiquid but safe asset that the investor or the bank could
invest in. If the investor directly invests 1 in this asset, they can hold it for
two periods and get 2, or instead hold it for one period and get only 1
back. In other words, if the investor is patient and holds to maturity, they
double their investment, but if they get out early, they destroy half of that
value. So there is a large loss of return if they get out early. There is also a
one-period investment available that returns 1 per unit invested, but it is
no better than holding the illiquid asset for one period.
Suppose that the bank issues deposit claims backed by the illiquid, safe

229

[p. 13]

230

THE NOBEL PRIZES

asset. The bank deposit offers depositors a choice between 1.81 after two
periods or 1.28 after one period. The key point is that if a depositor holds
the illiquid asset directly, they only get 1 if they liquidate early after one
period, whereas if they hold the bank deposit, they get 1.28. What matters
in this example is that the 1.28 available from a deposit after one period is
a number bigger than one. This is creating liquidity because the bank
gives investors a greater return over the short one-period horizon. It is
not free for the investor, who has to give up some return over the long two
period horizon, but it is a form of insurance against the need for liquidity.
If this liquid asset could be created, investors would prefer it to holding
the illiquid, safe asset directly. We now show how a bank can create this
liquid asset.
Suppose there are 100 investors and we know for sure 25 of them will
need their money after one period (call them early investors) and the
remaining 75 will need their money after two periods (call them late investors). While we know the proportions of the two investor types, we do not
know exactly which ones will need their money early. For each risk-averse
investor, there is uncertainty about when the funds are needed.
Suppose that the only people who pull their money out of the bank
after one period are the 25 early investors who actually need their money
then. In this case, we give 25 people 1.28, and we have to liquidate 32 illiquid assets to do so. This leaves just enough assets (or actually a few extra
assets because I did some rounding) to pay 1.81 to the 75 people who
leave their money in for two periods. If everybody is clear on this point,
there will not be a run on this bank. The bank can create more-liquid
deposits out of less-liquid assets. We can actually create liquidity here,
which is good. If everyone forecasts that 25 will withdraw, this is a
self-fulfilling prophecy. If this is the outcome, all investors are happy.
They gladly put all of their money into the bank.
The trouble is that if the bank creates liquidity – which is to say, it pays
more than one to the people who take their money out after one period –
there is also a self-fulfilling prophecy that the bank is going to fail.
How does the bank pay 1.28 to the people who withdraw? It has to liquidate a larger fraction of the assets than the fraction of people who withdraw. If 25 percent of the depositors withdraw, the bank liquidates 32 percent of the assets. The deposits are paid on a first-come first-served basis.
If 100 percent of the people withdraw, though, the bank cannot liquidate
128 percent of the assets because it has only 100 percent to start with. It
cannot give 100 depositors 1.28 each. So, if the depositors think that
everyone will ask for their money after one period, everybody making this
prediction will rush to get their money out of the bank – because anyone
who leaves money in the bank will get zero after two periods.
If you are a depositor and get there quickly enough after one period,

[p. 14]

Douglas W. Diamond Lecture

you will get 1.28, but if everybody else has the same plan, there will soon
be nothing left. If a run is expected, the bank will fail. If the bank is
expected to fail, that will cause a run. This is a self-fulfilling prophecy, a
Nash equilibrium. This is why short-term-debt runs can bring down a solvent financial intermediary. This is the main insight of Diamond and Dybvig (1983).
If you expect a run, you will want to get out early, and if you don’t
expect a run, you will not. These multiple self-fulfilling prophecies are
one way of thinking about why the financial system is somewhat unstable. You could eliminate bank runs by paying depositors 1, the value of
liquidating a loan to depositors after one period, but that would remove
the value banks add from creating liquidity. There are only a few ways of
getting liquidity creation without runs.
It is useful to provide an overview of why we structured the model as it
is. We take solvency off the table as a reason for bank failures, for simplicity and clarity. Depositors all know that if the bank holds the long-term
assets to maturity, it will be solvent. Because future insolvency is not the
reason for a run, we will see that bank failures can be caused purely by
the potential for runs.
One point I have emphasized in most presentations to non-economists
over the last fifteen years, is that private financial crises are everywhere
and always due to the problems of short-term debt.4 Runs are not exclusive to banks; in fact, banks are just an example of the many types of
financial institutions financed by short-term debt. We saw runs on money
market mutual funds in 2008 and March 2020, on Lehman Brothers in
2008, on the stablecoins Terra and LUNA in 2022, and on short-term
securitizations called asset-backed commercial paper in 2007 – all of
these things involve borrowing short and lending long and illiquid. All had
runs, even though none were commercial banks.
If an institution borrows short and lends long and illiquid, it might create liquidity but will be subject to a run. This instability from runs is not
only due to fractional reserves (less than 100% cash) in the commercial
banking system. We have already understood that if the bank has to give
you currency when you take your money out, and there is not enough currency in the vault for everybody to take their money out, a run will make a
bank fail. That is the story in the movie It’s a Wonderful Life. As the film’s
protagonist, George Bailey, explains to his neighbors, their money is in
Joe’s house, not back in the vault. That is true. If everybody demands all
of their money, the bank will fail. However, this is not the only model for
policy makers and investors to think about when they are wondering
4. I say private financial crises because governments have many ways to cause problems, and
sovereign financial crises can come from fiscal policy and foreign exchange rates, for example. In
Diamond (2008), and some earlier presentations, I omitted the word private.

231

[p. 15]

232

THE NOBEL PRIZES

where there may be a self-fulfilling run. It is not just about commercial
banks and currency. It is about short-term debt. Lehman Brothers did not
have to pay cash on demand to its investors, yet a run brought it down.
How does one prevent bank runs? Sometimes the contract can be varied a bit to deter runs by suspending withdrawals if too many withdraw
(this is called suspension of convertibility by banks or gates by mutual
funds). Diamond and Dybvig (1983) shows that this does not work to
deter runs in general. Whenever the number of depositors who need to
withdraw can fluctuate, a suspension might actually occur, and depositors may rush to get out before it does. Alternatively, a very solvent government (not all governments are) can provide deposit insurance that will
stop this feedback loop. Another way is for a central bank to commit to
lend to allow banks to survive a run. The commitment to lend is necessary, but sometimes absent in practice. The Federal Reserve did not lend
to banks in the 1930s. In addition, even these solutions are not perfect
because run risk migrates out of the regulated and insured sector to
shadow banks (see Diamond and Dybvig (1986)).
The next sections describe some interpretations and applications of
the model. This is in no sense a literature review. The intent is to provide
my perspective on how the model can be used to understand some
important issues.
A. Multiple equilibria and coordination based on news
Some might conclude that a model with multiple Nash equilibria has no
predictive power and is irrefutable because one does not know which
equilibrium will be selected. See Dybvig’s Prize lecture in this volume for
a discussion of why one might disagree with this general point. In the
context of Diamond and Dybvig (1983), there can be contracts that have
desirable characteristics in some but not all Nash equilibria. It is useful to
understand the possible ways to address the issues caused by using these
kinds of contracts. In addition to considering social mechanisms to avoid
runs (such as deposit insurance), there are implications for policy makers
and the managers of private institutions without deposit insurance that
are financed with short-term debt.
Because moving away from a good equilibrium with no run requires a
large change in the beliefs of many depositors, the initiation of a run
when none is expected requires something that most depositors see (and
believe that others see). Suppose that we continue to assume that assets
are safe but illiquid, and the only source of runs is a pervasive fear of a
run. An inaccurate newspaper story that the bank is performing poorly
could cause a run that includes withdrawals by those who know the story
is inaccurate, because they may believe that many others will decide to
withdraw based on the story. Widely disseminated news of runs on other

[p. 16]

Douglas W. Diamond Lecture

institutions could also lead to runs. These commonly observed variables
are referred to as sunspots by Cass and Shell (1983) when they contain no
other information. One idea discussed by bank managers that can be
interpreted as seeking to reduce sunspot-based runs is the use of diversified funding sources. Diversified sources can be taken to mean that each
depositor sees a different bit of news so that there are few commonly
observed information sources seen by a large number of depositors. Getting funding from depositors in different regions (with different news
sources) may reduce run risk. Similarly, for shadow banks, raising uninsured funding largely from small retail investors (who may not observe
the news or be aware of prospective panics) as opposed to institutional
investors may reduce run risk. Retail investors, even if uninsured, are less
likely to see things that forecast when others will run and thus are less
prone to run. There is some evidence for this in Schmidt, Timmermann
and Wermers (2016) from runs on prime money market funds in 2008.
Runs were much larger and more rapid for funds targeting institutional
investors than for funds targeting retail investors. This was true even
though the two types of funds held very similar assets.
When only a fraction of investors see the information that can cause
coordination on a run, there can be partial runs where only some deposits
are withdrawn. Preventing a self-fulfilling partial run does not require a
bank to hold as much liquidity as preventing a full run. This is explored in
Diamond and Kashyap (2016) in the context of studying reasons to regulate bank liquidity holdings.
B. Different information about solvency observed
by different depositors
When depositors observe differing pieces of information about the longrun solvency of bank assets, this may cause them to have differing forecasts of the number of other depositors who will run. There are some
very interesting analyses of runs in this context. Morris and Shin (2000)
and Goldstein and Pauzner (2005) introduce risky illiquid assets and privately observed diverse information about the long-run value of these
assets. Diverse information means that investors see information correlated with solvency that is informative, but each sees a different informative signal. This information is useful for predicting both long-run solvency and the probability distribution of the quantity of withdrawals from
the bank. It can predict withdrawals because the worse the news, the
larger the payoff from withdrawing for any given number of withdrawals
by others. The information on long-run solvency then also predicts shortrun solvency due to the losses from liquidation of illiquid assets due to
withdrawals. This approach is useful because it provides a way to think
about the effects of solvency information on runs caused in part by illi-

233

[p. 17]

234

THE NOBEL PRIZES

quidity. It may also sometimes provide a unique equilibrium distribution
of beliefs about long-run values and withdrawals once one takes a position on the risk of the assets and the information observed by depositors.
Davila and Goldstein (2023), characterize optimal deposit insurance levels when there are runs caused by forecasts of runs on illiquid banks with
risky assets.
C. More general cost advantages for financial intermediaries
Diamond and Dybvig (1983) assume that the long-term asset can be liquidated after one period with no loss of initial investment and that this
one-period return is equal to the one-period return on short-term liquid
assets. We made this assumption because it allows the model to abstract
from the bank’s initial portfolio choice to focus on the sharing of liquidity
risk. Another consequence of this assumption is that financial intermediaries do not have any cost advantage over investors in holding short-term
assets. When long-term assets are even more illiquid (and can be liquidated early only at a loss of some of the initial investment amount compared to no loss for a one period holding of liquid assets), an intermediary
has an additional advantage over direct holdings of assets. An intermediary then has a lower opportunity cost of obtaining liquidity. An extreme
version of this is an illiquid asset that cannot be sold or liquidated at all
before maturity (and thus has value only at maturity). In this case, the
only way an individual could earn the one-period return of short-term
assets would be to invest in them exclusively. An intermediary that wants
to offer the one-period return of short-term assets and knows the fraction
of depositors who will withdraw early would only need to put that fraction of its portfolio into short-term assets. This value of sharing the
returns from holding an inventory of liquid assets is referred to as the
asset management of liquidity.5 This asset management and shared inventory advantage of banks is implicit in Edgeworth (1888) and is present in
the models of Bryant (1980), Cooper and Ross (1998) and Allen and Gale
(2004) among many others.
D.Deposit insurance and solvency-based runs with risky assets
Bryant (1980) studies runs and deposit insurance using an overlapping
generations model of an endowment economy. Some investors will
receive private information about their need for liquidity early within a
generation. There is a role for banks because long-term assets (bank
loans and government bonds) are very illiquid and holding cash or
reserves as liquidity is a lower cost way of getting early liquidity. This is
5. When intermediaries can provide this better access to liquidity, it raises the question of what
causes the low prices for selling long-term assets in the market. One approach is in Diamond (1997),
based on limited participation in asset markets.

[p. 18]

Douglas W. Diamond Lecture

the asset management and shared inventory advantage described
above. Banks lead to efficient outcomes if long-term assets are safe, due
to their superior opportunity set as compared to individuals. The social
goal is to provide a short-term rate of return equal to that of holding
money at the lowest opportunity cost. When long-term assets’ resale
value is risky (due to the risk of low endowments of the next generation
who will buy them) and some depositors have private information
about that endowment, there can be runs by informed depositors who
know the bank must be insolvent. These information-based runs,
which occur only if some depositors know that the bank will be insolvent even without a run, can be eliminated by government deposit
insurance in some cases and this may be desirable. This is another role
for deposit insurance. In some sense, this role of deposit insurance is
the mirror image of that in Diamond and Dybvig (1983), where it prevents liquidity-based runs on banks known to be solvent absent a run.
In practice, deposit insurance serves both roles.
VI. INCOMPLETE CONTRACT MODELS OF COMMITMENT
TO REPAY BASED ON COLLATERAL
A frequently used model of the maximum that a borrower can to commit
to repay an investor is the value to the investor of the collateral that can
be pledged. In turn, the limit on what can be repaid limits the amount that
can be borrowed. Important examples of this collateral constraint model
include Hart and Moore (1994) and Kiyotaki and Moore (1997). This value
of collateral is what an investor can obtain once they have foreclosed
given a default. In these incomplete contract models, the borrower is
allowed to renegotiate debt but the investor can foreclose and obtain the
value of collateral. This puts a floor on what the investor can receive.
Conversely, the borrower can renegotiate any contract that will give the
lender more than the collateral value, and the borrower can never commit
to repay the lender more than this amount.
The next section describes my work with Raghuram Rajan that uses
and generalizes these incomplete contract collateral-based lending
models to study relationship basedrelationship-based lending and
liquidity creation by financial intermediaries. These structures allow a
borrower to commit to repay more than the value of collateral. We will
show in Section VIII that the financial intermediation contracts presented above also allow borrowers to commit to repay more than the
value of collateral.

235

[p. 19]

236

THE NOBEL PRIZES

VII. LIQUIDITY RISK, LIQUIDITY CREATION
AND FINANCIAL FRAGILITY
Diamond and Rajan (2001) show how financing with short-term deposits,
subject to a run, can allow a bank or shadow bank to use its relationship
lending skills to lend more than the collateral value of its loans to borrowers (referred to as entrepreneurs) and simultaneously, borrow more from
depositors than the collateral value of its loans. Instead of monitoring, we
consider a relationship lender who develops skills to redeploy the entrepreneur’s collateral assets more efficiently than unskilled lenders do. Let
us define the collateral value of a borrower’s assets as the amount that an
unskilled (non-relationship) lender can obtain by redeploying or selling
them.
Similar to the collateral constraint model in Hart and Moore (1994), an
entrepreneur can commit to repay the relationship lender the value this
lender can obtain by redeploying the entrepreneur’s assets. An entrepreneur who borrowed from unskilled lenders would be able to commit to
repaying them less (the value of collateral to them). As a result, the relationship lender can lend more to the borrowers than the value of collateral. However, when the relationship lender needs funding from unskilled
lenders, there is an issue of how the relationship lender commits to use
relationship skills on their behalf.
Diamond and Rajan (2001) explain why the relationship lender can
commit if it issues short-term bank deposits, paid on a first-come firstserved basis, to unskilled lenders – that is, it becomes a bank. The bank
thus creates liquid deposits out of illiquid loans, and by issuing demandable deposits, can borrow more against the loan than it could sell the loan
for on any date. This creates more liquidity than in Diamond and Dybvig
(1983). Consider the example from Section V where the bank paid 1.28 to
each of 25 depositors (32 in total) who withdrew at date 1. It liquidates or
sells underlying assets at the value that anyone could obtain. In Diamond
and Rajan (2001), the bank can commit to pay this amount (1.28 each)
even when the bank assets are each worth much less than 1 if sold. The
bank can, once committed to doing so, use its relationship skills to collect
the loan to pay depositors.
Importantly, the threat of a bank run commits the bank to honor the
obligation to pay depositors what is promised without attempting renegotiation, even if the promised payment is above the collateral value of the
loans. In a run, depositors foreclose on the bank and force all the loans to
be sold or liquidated, leaving the banker with nothing. The threat of such
a harsh punishment ensures the bank will commit to repay deposits
whenever possible. In sum, short-term debt gives the bank a stronger
commitment to pay than long-term debt. This is another reason why
banks and shadow banks finance long-term illiquid assets with runnable

[p. 20]

Douglas W. Diamond Lecture

short-term deposits when the reason for illiquidity is relationship lending
(or more generally, any value they add to lending due to monitoring or
other private information). In addition to allowing a bank to commit to
pay deposits now, short-term debt commits it to use skills to pay them in
the future, allowing it to issue new deposits to pay off depositors who
want repayment even when the bank could not sell its assets today for the
amount raised by deposits.
There is a more subtle point in Diamond and Rajan (2001), which
explains why the punishment a bank suffers when defaulting on shortterm debt is harsh relative to that experienced by an entrepreneur defaulting on short-term debt. The reason is that the banker’s loan collection
skill merely transfers value from the borrowing entrepreneur to unskilled
lenders. In contrast, entrepreneurs actually add value by operating the
firm. This means that after a run, entrepreneurs and bankers will face
very different outcomes. After a bank run, depositors have seized the loan
the bank has made to the entrepreneur. The depositors’ threat of hiring
the banker to collect the loan will by itself commit the entrepreneur to
pay the loan. Since the banker does not generate independent value, the
banker’s payoff will be reduced to zero after a run. In contrast, after a run
by a non-financial firm’s investors, if the entrepreneur is still the best
manager for the firm’s assets, the firm will be reorganized with the entrepreneur still in charge (and still being compensated for skills in adding
value). As a result, short-term debt disciplines intermediaries, not firms.6
In sum, banks and shadow banks create additional liquidity by financing
with short-term debt, with the threat of a run as a commitment to collect
relationship-based loans on behalf of unskilled depositors. They can borrow the full value of their loans, but can only sell them for the low (collateral based) value that unskilled lenders can collect.
In Diamond and Rajan (2001), the relationship loans are risk free but
illiquid because they require relationship lending skills to collect. When
all loans are free of risk, the bank can raise all of its outside funding with
short-term demand deposits, and this can commit the bank to collect the
loans without earning any rent. Diamond and Rajan (2000) consider risky
relationship loans in this framework. In that situation, the banks finance
with a combination of outside equity (bank capital), to absorb some of
the loans’ risk, and short-term demand deposits, to use the threat of runs
to commit the bank to collect loans without earning extreme rents. Using
more capital increases rents to the banker and optimal bank capital trades
off the stability from higher loss-absorbing capital against the increase in
rents. This implies an optimal level of bank capital.
6. Diamond (2004) shows that short-term debt runs on firms can commit investors to impose a
legal mechanism, similar to bankruptcy, which is costly both to them and to the entrepreneur, in
order to discipline the entrepreneur.

237

[p. 21]

238

THE NOBEL PRIZES

Short-term demand deposits paid on a first-come first-served basis are
a disciplinary device for relationship banks with unskilled depositors in
Diamond and Rajan (2001). This is complementary to the role of demand
deposits in Calomiris and Kahn (1991), where they provide incentives for
depositors to monitor the bank and detect trouble early. The depositors
who detect trouble and withdraw quickly, before the bank fails, get a
higher return than those unaware of trouble. One interpretation of depositors who will monitor is interbank deposits. Diamond and Rajan (2001)
allow for discipline from less informed unskilled depositors, who run
when they are faced with publicly observed threats of losses.
A. Applications of Diamond and Rajan (2001)
Raghu Rajan and I have used our framework to analyze several important
issues in financial intermediation and its regulation. Diamond and Rajan
(2005) use the model to study contagious bank or shadow bank failures
due to runs induced by sharing a common pool of liquidity available to
pay depositors. Diamond and Rajan (2006) examine nominal deposits,
money, and their impact on runs. Diamond and Rajan (2011) show how
fears of an elevated risk of short-term debt runs can lead to a freeze in the
markets for assets such as mortgage-backed securities, as well as reduced
lending. Diamond and Rajan (2012) study central bank interest rate policy
and show how excessive provision of liquidity (committing to very low
short-term interest rates for long periods), can give banks incentives for
excessive short-term debt that might undermine financial stability.
VIII. CONTRACTS AND INSTITUTIONS TO COMMIT TO REPAY
MORE THAN THE VALUE OF COLLATERAL
Financial intermediaries described in Diamond (1984) and Diamond and
Dybvig (1983) also allow borrowing more than the value of collateral to
investors. While there are overlapping insights, the mechanisms for
achieving this outcome are different.
Monitoring by the banker in Diamond (1984) allows the borrower to
commit to repay the banker more than the value of collateral by shutting
down the ability to redeploy funds to activities other than debt repayment. The threat of bank failure, induced contractually by default and not
a choice made by depositors, provides incentives for the bank to pay its
deposits.
The link of Diamond-Dybvig (1983) to borrowing more than the value
of collateral is different. The value of the collateral is low if liquidated
early: in the example the bank assets can be liquidated either for 1 after
one period or for 2 after two periods. When the bank creates liquidity, it
offers those who withdraw at date 1 more than 1 (it offers 1.28 in the
example). The bank actually liquidates assets to make the payments on

[p. 22]

Douglas W. Diamond Lecture

date 1. The bank can remain solvent despite this promise (and payments
will not exceed the value of collateral) if only a fraction of depositors
withdraw. In the example, this fraction is 0.25 when only the 25 early
depositors withdraw, but the bank is insolvent if all withdraw. This example highlights the link between liquidity creation, by promising to pay
more than the value of collateral on a given date, and the possibility of
runs on short-term financing. The deposit contracts reshuffle liquidation
payoffs across periods to create more liquid deposits. The only contract
that is free of runs is one where the payoffs are identical to the asset liquidation payoffs on both dates, with no reshuffling, never borrowing more
than the value of collateral.
IX. SHORT-TERM DEBT ISSUED BY NON-FINANCIAL FIRMS.
Commercial paper is short-term debt issued as a security to investors (as
opposed to issued as a private placement to be held by financial intermediaries, for example, bank loans). Financial intermediaries such as banks
and securitization vehicles issue the vast majority of commercial paper in
the United States. Non-financial firms issued less than 23% of the total
commercial paper outstanding at the end of 2022.7 My research discussed
above shows that producing short-term debt issued to investors is an
important service of financial intermediaries. I have done some research
on the role of short-term debt issued by non-financial firms. It helps
explain why most non-financial firms do not issue commercial paper.
Diamond (1991a, 1993) presents an analysis of the maturity choice of
firms issuing debt securities. Short-term debt matures before cash flows
are realized and must be rolled over. Only firms with high credit ratings
will choose to issue short-term debt, and its default risk will be low. This
is a description of the issuers of commercial paper. Firms with somewhat
lower “middle” credit ratings will choose to issue long-term debt and low
rated firms will have no choice but to issue risky short-term debt (which
can be interpreted as bank loans if banks can restructure defaults at lower
cost than individuals). There are two forces that yield these implications.
The first is a preference for long-term debt, if available, by all firms due to
the possible liquidity risk of losing access to financing when rolling over
debt. This loss of access occurs if future bad news lowers their credit rating sufficiently that investors will not refinance maturing short-term debt.
The investors foreclose even when the firm’s total future value (including
any non-pledgeable portion that investors cannot get their hands on)
exceeds the liquidation value they can obtain. This liquidity risk is similar
to that in Holmström and Tirole (1997,1998) and Bernanke and Gertler
(1989). Importantly, low-rated firms cannot raise initial funds unless they
7. Commercial paper data is at https://www.federalreserve.gov/releases/cp/outstanding.htm.

239

[p. 23]

240

THE NOBEL PRIZES

issue short-term debt that gives the investors liquidation rights when it
cannot be rolled over. However, higher rated firms can get investors to
lend long-term debt, removing this right to liquidate soon. This protects
them from foreclosure that destroys the non-pledgeable part of firm
value. The second force is borrowers’ private information about their own
creditworthiness. Borrowers who know that the market underrates them
when issuing debt know that their credit rating will increase on average
(but may decrease). Issuing short-term debt reduces their financing costs
on average, because when there is good news, it will reduce the interest
rate when they succeed in refinancing their debt. This makes short-term
debt attractive to high rated borrowers who have a very small probability
of sufficiently bad news that would cause them to be liquidated. This
leads them to prefer short-term debt even though they could issue longterm. If they had no private information, they too would choose longterm debt.
Diamond and He (2014) show that short-term debt can reduce investment incentives (have more debt overhang over investment payoffs to
equity) than long-term debt, once refinancing dynamics are considered, if
asset volatility is higher in bad economic conditions than good
conditions.
X. CONCLUSION
My research studies financial intermediaries as optimal mechanisms to
resolve problems caused by private information about liquidity or by conflicts of interest. The problems that I analyze yield financial contracts that
closely resemble those used by intermediaries in the world. This allows
one to use the results as a lens to understand the financial system. In particular, the results provide a reason why particular contracts are written
and how they shape outcomes to preexisting problems.
One aim of this research is to build and analyze models that policy
makers, scholars and managers in the financial system can use to interpret the world in real time. They provide a way to interpret the events in
the Credit Crisis of 2007–2009. At the same time, crisis events of the past
provide a way to access the validity of the models by looking at what they
say about the unfolding of economic and financial outcomes and the
effects of policies implemented by central banks and governments in
response to these outcomes.
My research focuses on the pooling and tranching contract and the
short-term debt contract. The pooling and tranching contract structure
describes banks and modern securitization vehicles. Short-term debt is a
key product of financial intermediaries, both as their liability and as their
asset in the form of short-term bank loans and lines of credit.

[p. 24]

Douglas W. Diamond Lecture

Short-term debt serves many functions, and some of them are in conflict. Short-term debt issued by financial intermediaries is valued as a liquid claim by investors. The side effect that it is subject to runs is a source
of instability in Diamond and Dybvig (1983) and both a desirable commitment device and a source of instability in Diamond and Rajan (2001).
This makes the design of regulations and policies about short-term debt
difficult and necessarily quantitative. One should not simply outlaw
short-term debt nor leave it as an unregulated choice of financial intermediaries, especially when the government or central bank intervenes when
there is trouble. Short-term debt is an important source of benefits from
the financial system but also a large reason for its instability. A goal of my
research program with my co-authors is to frame these issues in a way
that allows them to be seen more clearly and precisely.
One of the first times I presented Diamond and Dybvig (1983), a member of the audience suggested that since the world had learned how to
avoid financial crises in financially developed economies, the presentation would be better suited for the economic history workshop. The world
had not learned how to avoid crisis even in 2008, and as a result this area
attracted more research after 2008, and policies were changed. Since it is
unlikely that we understand completely the role of the financial system
and its impact on economic stability, the door remains open for important future research advances.

references
Allen, Franklin and Douglas Gale. 2004. “Financial Intermediaries and Markets.”
Econometrica 72(4): 1023–1061.
Baltensperger, Ernst. 1980. “Alternative Approaches to the Theory of the Banking
Firm.” Journal of Monetary Economics 6(1): 1–37.
Benston, George J. and Clifford W. Smith Jr. 1976. “A Transactions Approach to the
Theory of Financial Intermediation.” The Journal of Finance 31(2): 215–231.
Bernanke, Ben S. 1983. “Nonmonetary Effects of the Financial Crisis in the Propagation of the Great Depression.” The American Economic Review 73(3): 257–276.
Bernanke, Ben S. and Mark Gertler. 1989. “Agency Costs, Net Worth, and Business
Fluctuations.” The American Economic Review 79(1): 14–31.
Black, Fischer. 1975. “Bank Funds Management in an Efficient Market.” Journal of
Financial Economics 2(4): 323–339.
Bryant, John. 1980. “A Model of Reserves, Bank Runs, and Deposit Insurance.”
Journal of Banking and Finance 4(March): 335–344.
Calomiris, Charles W., and Charles M. Kahn. 1991. “The Role of Demandable Debt
in Structuring Optimal Banking Arrangements.” The American Economic Review
81(3): 497–513.
Capra, Frank, director. It’s a Wonderful Life. Liberty Films, 1946. 2 hr., 11 min. Bluray Disc, 1080p HD.
Cass, David and Karl Shell. 1983. “Do sunspots matter?” Journal of Political Economy 91(20): 193–227.

241

[p. 25]

242

THE NOBEL PRIZES

Cooper, Russell and Thomas Ross. 1998. “Bank Runs: Liquidity Costs and Investment Distortions.” Journal of Monetary Economics 41(1): 27–38.
Dávila, Eduardo and Itay Goldstein. 2023. “Optimal Deposit Insurance.” Journal of
Political Economy, 131 (7): 1676–1730.
DeMarzo, Peter M. 2005. “The Pooling and Tranching of Securities: A Model of
Informed Intermediation.” The Review of Financial Studies 18(1): 1–35.
Diamond, Douglas W. 1980. “Essays on Information and Financial Intermediation.” Paper presented at Yale University Dissertation, New Haven, Connecticut.
Diamond, Douglas W. 1984. “Financial Intermediation and Delegated Monitoring.”
The Review of Economic Studies 51(3): 393–414.
Diamond, Douglas W. 1991a. “Debt Maturity Structure and Liquidity Risk.” The
Quarterly Journal of Economics 106(3): 709–737.
Diamond, Douglas W. 1991b. “Monitoring and Reputation: The Choice between
Bank Loans and Directly Placed Debt.” Journal of Political Economy 99(4):
689–721.
Diamond, Douglas W. 1993. “Seniority and Maturity of Debt Contracts.” Journal of
Financial Economics 33(3): 341–368.
Diamond, Douglas W., 1996. “Financial Intermediation as Delegated Monitoring: A
Simple Example.” Federal Reserve Bank of Richmond Economic Quarterly, 82
(3): 51–66.
Diamond, Douglas W. 1997. “Liquidity, Banks, and Markets.” Journal of Political
Economy 105(5): 928–956.
Diamond, Douglas W. 2004. “Presidential Address, Committing to Commit: ShortTerm Debt When Enforcement Is Costly.” Journal of Finance 59 (4): 1447–79.
Diamond, Douglas W. 2007. “Banks and Liquidity Creation: A Simple Exposition
of the Diamond-Dybvig Model.” Federal Reserve Bank of Richmond Economic
Quarterly 93(2): 189–200.
Diamond, Douglas W. 2008. “The Current Financial Crisis, Other Recent Crises, and
the Role of Short-term Debt.” Paper presented at the Myron Scholes Global Markets Forum, University of Chicago Booth School of Business, Chicago, Illinois.
Diamond, Douglas W. and Philip H. Dybvig. 1983. “Bank Runs, Deposit Insurance,
and Liquidity,” Journal of Political Economy 91(3): 401–419.
Diamond, Douglas W. and Philip H. Dybvig. 1986. “Banking Theory, Deposit
Insurance, and Bank Regulation.” The Journal of Business 59(1): 55–68.
Diamond, Douglas W. and Zhiguo He. 2014. “A Theory of Debt Maturity: The Long
and Short of Debt Overhang.” The Journal of Finance 69(2): 719–762.
Diamond, Douglas W. and Anil Kashyap. 2016. “Liquidity Requirements, Liquidity
Choice, and Financial Stability.” In Handbook of Macroeconomics, edited by J.B.
Taylor and Harald Uhlig, 1(2): 2263–2303. Elsevier.
Diamond, Douglas W. and Raghuram G. Rajan. 2000. “A Theory of Bank Capital.”
The Journal of Finance 55(6): 2431–2465.
Diamond, Douglas W. and Raghuram G. Rajan. 2001. “Liquidity Risk, Liquidity
Creation, and Financial Fragility: A Theory of Banking.” Journal of Political
Economy 109(2): 287–327.
Diamond, Douglas W. and Raghuram G. Rajan. 2005. “Liquidity Shortages and
Banking Crises.” The Journal of Finance 60(2): 615–647.
Diamond, Douglas W. and Raghuram G. Rajan. 2006. “Money in a Theory of Banking.” The American Economic Review 96(1): 30–53.
Diamond, Douglas W. and Raghuram G. Rajan. 2011. “Fear of Fire Sales, Illiquidity
Seeking, and Credit Freezes.” The Quarterly Journal of Economics 126(2):
557–591.

[p. 26]

Douglas W. Diamond Lecture

Diamond, Douglas W. and Raghuram G. Rajan. 2012. “Illiquid Banks, Financial
Stability, and Interest Rate Policy.” Journal of Political Economy 120(3):
552–591.
Dybvig, Philip. 2023. “Multiple Equilibria.” This volume. https://www.nobelprize.
org/prizes/economic-sciences/2022/dybvig/lecture/.
Edgeworth, Francis Ysidro. 1888. “The Mathematical Theory of Banking.” Journal
of the Royal Statistical Society 51(1): 113–127.
Fama, Eugene F. and Merton H. Miller. 1972. The Theory of Finance. Hinsdale:
Dryden Press.
Friedman, Milton. 1962. Capitalism and Freedom. Chicago: University of Chicago
Press, 19631962.
Friedman, Milton and Anna Jacobson Schwartz. 1971. A Monetary History of the
United States, 1867–1960, Princeton: Princeton University Press.
Goldstein, Itay and Ady Pauzner. 2005. “Demand-Deposit Contracts and the Probability of Bank Runs.” The Journal of Finance 60(3): 1293–1327.
Hart, Oliver and John Moore. 1994. “A Theory of Debt Based on the Inalienability
of Human Capital.” The Quarterly Journal of Economics 109(4): 841–879.
Holmström, Bengt and Jean Tirole. 1997. “Financial Intermediation, Loanable
Funds, and the Real Sector.” The Quarterly Journal of Economics 112(3):
663–691.
Holmström, Bengt and Jean Tirole. 1998. “Private and Public Supply of Liquidity.”
Journal of Political Economy 106(1): 1–40.
Jensen, Michael C. and William H. Meckling. 1976. “Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure.” Journal of Financial
Economics 3(4): 305–360.
Kiyotaki, Nobuhiro and John Moore. 1997. “Credit Cycles.” Journal of Political
Economy 105(2): 211–248.
Modigliani, Franco and Merton H. Miller. 1958. “The Cost of Capital, Corporation
Finance and the Theory of Investment.” The American Economic Review 48(3):
261–297.
Morris, Stephen and Hyun Song Shin. 2000. “Rethinking Multiple Equilibria in
Macroeconomic Modeling.” NBER Macroeconomics Annual 15: 139–161. Doi:
https://doi.org/10.2307/3585391.
Samuelson, Paul A. 1970. Economics 8th Edition. New York: McGraw-Hill Inc.
Schmidt, Lawrence, Allan Timmermann and Russ Wermers. 2016. “Runs on
Money Market Mutual Funds.” American Economic Review 106(9): 2625–2657.
Ross, Stephen A. 1973. “The Economic Theory of Agency: The Principal’s Problem.” The American Economic Review 63(2): 134–39.
Townsend, Robert M. 1979. “Optimal Contracts and Competitive Markets with
Costly State Verification.” Journal of Economic Theory 21(2): 265–293.

243

[p. 27]

244

THE NOBEL PRIZES

Philip H. Dybvig*
Biography

This biography is intended to talk about how my early life contributed to
my development as a scholar. This is necessarily speculative, since I have
no evidence of what would have happened if my early life had been different. However, my impression is that my development as a scholar built on
using my brain on various passions when I was young. I have always been
curious about many things, and for me the breadth of interests provided a
lot of ideas that could be combined in doing research. I read most of the
mystery and science fiction books and many biographies in the local public library, and I read a lot of math and science outside the relatively small
amount required for school. I did a lot of experiments with my chemistry
set, which unlike chemistry sets today that have been regulated down to a
few experiments with dyes, had a lot of interesting chemicals including a
lot of chemicals I bought that were not in the original set. I also spent a
lot of time solving puzzles. I was also interested in astronomy, and I participated in a regional astronomy club where I attended meetings and
built my own telescope, grinding and polishing the mirror myself. In this
essay, I will focus on two other interests that seemed to have a profound
impact on my development, playing music and playing games.
My great grandparents on my father’s side came to the US in the late
1800s, and my grandfather and grandmother were born soon afterwards,
in 1890 and 1897. The family settled in South Dakota, colder than Stord
Island, Norway, where my father’s father’s father came from, although it
is much further south. They thought the cold clear air was healthy, but
actually many of them died of pneumonia, tuberculosis, smallpox, and
polio. Under the Homestead Act, land could be obtained by new immigrants who were willing to help the country to expand westward by building and inhabiting houses on the empty lands. My grandfather went to
law school in his 40s and was a successful patent lawyer in Dayton, Ohio.
* I am grateful for helpful suggestion from Shu Li.

[p. 28]

Philip H. Dybvig Biography

On my mom’s side, the family has been in the US for longer, and records
do not seem so good. She said our ancestry on her side is Scottish, Irish,
and some French, but she also told my father’s mother she is part Danish
to curry favor (not knowing about the traditional rivalry between Norway
and Denmark). She was never one to let cold facts get in the way of a good
story, so I am not very certain about her account of my ancestry on her
side. Her father was a professor at a theological seminary in Dayton and
also worked a small farm.
I was born on May 22, 1955, in Gainesville, Florida. My father was finishing an undergraduate degree in engineering, and my mom, who had
already finished her undergraduate degree in music education, was working as a telephone operator. When I was six months old, we moved to
Alexandria, Virginia, near Washington, D.C., where my father worked in
the Patent Office days while going to law school nights. When I was six
years old, we moved to Kettering, Ohio, a suburb of Dayton, and my
father joined the family patent law firm my grandfather founded. I lived in
Kettering through high school. Around the time I went to college, my
father hoped I would join the family law firm. Patent law is interesting
because you get to learn enough about new technologies to describe them
and evaluate claims of priority of patents. However, I knew my father
spent a lot of time writing in his job, and that ruled it out for me. I didn’t
realize then that almost all professionals spend a lot of time writing, and
indeed I spend a lot of time writing in my work. Fortunately, I have
learned to enjoy writing a lot more than when I was in high school.
My introduction to music began at the age of 4, when my mom started
giving me piano lessons. I started with a regular teacher, Mrs. Berges, at
the age of six, and I studied with her through high school. She gave me a
firm foundation in classical music. I also worked on my own at playing
popular music. I taught myself to “play by ear,” which is the ability to play
the musical notes of a song you hear (or hear virtually in your head). I
also worked on improvisation, which is making up music on the fly. Occasionally, I started to get “perfect pitch,” the ability to identify notes that I
hear without any reference to other notes, but I had an idiosyncratic theory that perfect pitch would interfere with my ability to transpose songs
into different keys. To keep from getting perfect pitch, I would pick up an
instrument in my house, put it out of tune, and play it for a while. I am
very good at transposing, but this is not a test of my somewhat dubious
theory, since I do not know how good my transposing would have been if
I had perfect pitch.
By the time I was a senior in high school, I was playing piano five or six
hours a day, at school with the orchestra and chorus and during study
hall, and at home an additional two or three hours. Over time, my interest
shifted more from classical music towards popular music, and Mrs.

245

[p. 29]

246

THE NOBEL PRIZES

Berges was annoyed (but patient) if I forgot a section in a classical piece
and improvised a substitute. I played piano very little for about 10 years
during my PhD studies and the subsequent start of my academic career.
When I started up again, it was initially painful because my skill level was
so much lower than before, but within about six months I was happy
again with my playing. I have been working a little playing piano on and
off since then. My biggest gig was performing with the Marsha Evans
Coalition, billed as “jazz, blues, and Motown.” I was working with them
for nine months in the 1990s, four nights a week, 9 PM until 1 AM. When
the job ended, I was disappointed but also relieved because it was really
too much work on top of my full-time job at the university. These days, I
still try to get out to sit in with other musicians about once a week. Playing music keeps me grounded, and my initial training helped me a lot with
discipline. Also, the patterns in music helped me to develop both intuition
and analytical skills for mathematics. I was happy to have several opportunities to play music with other people during Nobel Week.
My exposure to playing games started when I was very young. I don’t
think it was literally true that I knew how to play bridge before I could
talk, but that is the right idea, and the first thing we would do at family
reunions was to set up bridge tables. In the middle of the year when I was
in the third grade, my family moved within Kettering to a new house
about 2/3 mile (1 km) away from where my cousin Kip (Kevin F. Dybvig)
lived. Kip was my best friend growing up, and he was one of my official
guests during Nobel Week. Kip and I played games nonstop. Kip got a
PhD in biophysics at the University of Rochester and ended up doing
research in microbiology at the top medical school at the University of
Alabama, Birmingham, until his retirement a couple of years ago. He says
that his success in research was due to playing games as a kid, and I suspect he is correct. In high school, he was more serious about chess than I
was – for some reason chess didn’t capture my imagination when I was
young – and I was more serious about bridge. When I was in high school,
I thought seriously about becoming a bridge professional. I thought about
the decision as “bridge versus the rest of my life.” I decided that focusing
on bridge would be too narrow and I chose the rest of my life. I didn’t play
many sports, but there were some athletic games I played. I played tennis
a lot; I liked doubles because of the strategic aspects. I also shot baskets
by myself after school for a half hour or forty-five minutes each day. My
most serious sport was sailboat racing, and I did a lot of intercollegiate
sailing in college. It combined nicely some athletics, physics and other
science, and strategic thinking. For example, when sailing on a small lake,
you think about how the wind direction and speed will be affected by hills
around the lake, and how to take advantage of the differences in wind
direction and speed, all the while requiring coordination, strength, and

[p. 30]

Philip H. Dybvig Biography

physical understanding (of the wind direction and laminar flow around
the sail) to control the boat and make it move quickly. Like in other
games, the rules affect strategic competition. In particular, the right-ofway rules in sailing are complex and have rich implications for
decision-making.
Playing games gave me a good intuitive understanding of and faith in
probabilities. I read a book on extra-sensory perception, which claimed it
is possible to predict and influence the outcome of random draws. I sat
down with a toy roulette wheel (playing a game against “the house”) and
first tried to forecast the outcome of the wheel, and then tried to influence
the outcome of the wheel. In either case, when I bet on my predicted outcome or the outcome I tried to induce, my pile of chips slowly dwindled
down to zero again and again (due to the house advantage of having 0 and
00 on the wheel). This made it plausible to me when I heard that it is hard
to beat the stock market consistently, a notion of efficient markets pioneered by Cowles (1933). I also used ideas of strategic decision-making
and conditional probabilities to think about my daily life. For example,
sometimes my father came to pick me up after middle school, and he was
invariably late. If I needed to use the restroom, I could go to use the
restroom, but it risked my father’s fury if he arrived and I was not waiting
outside. As a result, I would think about the conditional probability that
he would arrive in the next two minutes given that he was already 45 minutes late. Like inference and decision-making in bridge and other games,
this was good training for thinking about strategic issues in economic
models.
An even earlier example of my strategic thinking regarded walking to
and from elementary school, a walk of about a mile and a third (about two
kilometers). The roads were not arranged in squares, and it was not obvious what would be the best route to school. I noticed that wandering
along (optimizing locally!), I took a different route to school than going
home. I thought about whether this was because the optimal route was
different, or just because I put different emphasis on what I was experiencing rather than what was further on. I discovered that the answer was
a combination of both. When I was walking along a busy road I would
have to cross sooner or later, it made sense to cross when I reached the
first intersection with light traffic. As a result, it made sense to cross the
road earlier on average than the middle of the stretch, whichever direction
I was going. This meant that the typical route was optimally different
going to school than returning home. Thinking about this was not
intended to serve any long-term goal; rather it was pretty automatic given
my playing games all the time and was just to satisfy my curiosity (and
prevent boredom) in the moment.
I was fortunate to grow up in Kettering, which had great public

247

[p. 31]

248

THE NOBEL PRIZES

schools, especially for music, but there were also great teachers in other
subjects. I remember some particular favorites: Mr. Detrick (orchestra),
Mrs. Elicker (French), Mr. McKelvey (math and health), Mr. Neff (math),
Mr. Tackett (chemistry), Mr. Tarzinski (English), and Mrs. Williams (fifth
grade). I was also fortunate to grow up in a reasonably stable family, not
without warts, in an upper-middle-class neighborhood, which gave me
the resources and freedom to thrive. When I was in school, there was not
so much homework, which left me a lot of time to pursue outside interests and develop creativity. Good classes are important, but often you can
get a deeper understanding if you teach yourself.
I suspect it was important that I had intellectual activities that were
fun. When I was in the fifth grade, I made some primitive weather instruments to measure wind speed, wind direction, and some other basic
weather variables. I brought them to school, and the teacher said in front
of the class that I would get extra credit for making them. Another student in the class said it wasn’t fair to get extra credit for something fun. I
thought he missed the whole point that learning is supposed to be fun. It
is the job of students to find what is fun in each subject, and to overcome
whatever the teacher or textbook (or the student’s bad attitude) is doing
to make the subject uninteresting. Fortunately, I was always interested in
many things. Right before she died, my mom remarked to me that when I
was young, I never once complained “Mom, I’m bored. I don’t know what
to do.” I always had so many interesting things to learn about and not
enough time.
In the eighth grade, I did let a teacher ruin my appreciation of history,
something I still regret today. When I went to the first day of history class,
my teacher, Mrs. Bleck, yelled at me “You have to get your hair out of your
eyes!” I was a good student, well-behaved, and a little timid, and at first I
did not imagine that she could be talking to me. She yelled again, “You!
I’m talking to you!” I realized she was talking to me. My bangs were
touching my eyebrows, perhaps a technical violation of the dress code at
that time. I brushed my bangs aside so they no longer touched my eyebrows, but she was not satisfied, and she bellowed “That’s not good
enough. You are going to have to BUY a comb. I can tell you are a troublemaker. Sit here in the front where I can keep an eye on you.” I was devastated, and to this date I like knowing history, but I have trouble studying
it, and I have trouble remembering names and dates. It’s a shame I was
not tougher, and I broke my (subsequent) rule that I should not let a bad
teacher spoil a subject for me. Perhaps I did not know how good I had it;
at that age a “bad boy” was probably the hero of a lot of the girls in the
class. The episode is also a good reminder that teachers should be nice to
students, and that unkind words could have a long-term impact. On a
related point, teachers often play favorites and are very nice to some stu-

[p. 32]

Philip H. Dybvig Biography

dents or nasty to others. However, this is not being a good teacher. It is
fun to interact with a good all-around student who is very likeable. However, you are more likely to make a difference in the life of a student who
is not so likeable and is performing below capacity. This is someone who
needs a friend.
When I finished high school, I went to Indiana University for my
undergraduate training. Indiana had the top-rated music school in the
country and a beautiful campus. And it was close enough to return home
comfortably for vacations but far enough away to deter my parents from
dropping in unannounced. I planned to major in math and music, but
when I arrived on campus, I found out the music school was “too good”
and did not accept double majors. “If you have any interest in anything
else, do it; making a living with music is too difficult.” I did take music
lessons as a nonmajor. I also played a lot of music as a nonmajor, including accompanying a violin recital and making pocket money accompanying opera singers. There were great musical performances – Bill Evans,
Vladimir Horowitz, and the student opera were all amazing. Given that a
music double major was unavailable, I started out by majoring in math,
but I soon decided I preferred to have a major that applies math, either
physics or economics. (Music was ruled out partially because I had some
stage fright, and I did not anticipate that my stage fright would diminish
over time.) I went to the physics department, and asked whether I could
get into a top PhD program in physics if I majored in math and economics. The advisor laughed and said that seriously, there is a body of knowledge I would be missing. Then I went to the economics department and
asked whether I could get into a top PhD program in economics if I
majored in math and physics. The advisor replied that would be great,
that undergraduate and graduate economics were not so similar, and that
physics would teach the problem-solving approach without the emotional
burden of economic questions. At that time, I did not know about the
concept of dominant strategy, but I did understand the value of putting
off a decision, and I chose to major in math and physics.
At Indiana, I competed in sailing against other schools. Sailing is a
sport that was a student activity, not a varsity sport, at Indiana, but we
took it seriously. Except in the coldest months of the year, we drove to
other universities to compete every week. In the fall of my third year at
Indiana, I grew weary of competitive sailing and decided it was time to
think about graduating from Indiana and moving on. I had a lot of
advanced placement credits when I came to Indiana and I had a lot of
course credits, so it was relatively easy to arrange to graduate at the end
of my third year. But what to do next? It was time to decide whether to
continue in physics or economics. I knew more about physics, and I was
especially interested in elementary particle physics. Unfortunately, this

249

[p. 33]

250

THE NOBEL PRIZES

was a crowded area, and it was my impression that most PhDs in physics
since I was born were also in this area. I heard a story about a new experimental result in this area reported in the Physical Review Letters, followed within 6 months by publication of three possible theoretical explanations. At the end of the six months, the people who published the
experimental result published a retraction, saying that their result
remained when they removed the sample from the particle beam, indicating a problem with the equipment. I imagined my role as providing a
fourth theoretical explanation for the experimental result, which didn’t
seem like much of a contribution to society. Therefore, I decided to apply
to graduate school in economics.
When I decided to focus on economics, I got acquainted with Michael
Magill, an economics professor, and I took his course on mathematical
economics. I was missing many prerequisites for the course, including the
first-year economics PhD courses and the first semester of his sequence,
but the first problem set used Hamiltonian dynamics to solve a physics
problem I understood because of my training in physics, so I figured (correctly) that all would be okay. Michael helped me to choose graduate
schools where I should apply, and I also started attending a seminar series
he ran. I was admitted with fellowship money to Rochester and Penn, and
I met Lionel MacKenzie from Rochester and Steve Ross from Penn when
they came to speak in Michael Magill’s seminar series. I met with Steve
after his seminar on April 14, the day before I had to choose which graduate school to accept. I asked Steve why I should come to Penn over Rochester, and at the end of the conversation he agreed to be my advisor. He
was the best advisor ever, and a year after I went to Penn he moved to
Yale. He arranged for me to come with him to Yale, because he had promised to be my advisor while I was still an undergraduate.
I want to digress and talk about why a student going to a research seminar should always ask a question. This has many advantages: it will
improve your understanding, it will keep you engaged, it will make you
look good, and it is good practice speaking about research. I think a lot of
students avoid asking questions because they are worried they will look
bad, but they don’t understand. If a student asks questions, the professors
will think the student is engaged and will assume the student is smart. If
the question is not so sophisticated, no problem, have you listened to the
professors’ questions? And occasionally the student will ask a smart
question (if only by accident) and then the student looks very smart. (It is
risky for a student to ask a lot of questions in one seminar, even if they are
good questions, because some faculty will have a misplaced sense of hierarchy and get upset. However, asking one question per seminar should be
safe.) When Steve Ross visited Indiana, I had a habit of asking one question per seminar, a smart strategy but for a little silly reason: it helped me

[p. 34]

Philip H. Dybvig Biography

stay awake during the seminar. (This reason was not completely frivolous,
because being more engaged is a good reason to ask a question.) I looked
at Steve’s paper, the working paper version of his incentive-signaling
paper Ross (1977). The paper has a model in which good firms take on a
lot of debt to show how tough they are, which signals they are good firms.
I did not have a good question, and reading some of Steve’s papers he referenced didn’t help either. So, I asked a friend who was an accounting
major what it means when a firm has a high debt-equity ratio. She said
that maybe the firm has cash flow problems, and will have trouble making
debt payments, and will fight to stay in business. I figured it would be safe
to ask how the model differs from the standard argument, and in the seminar I asked Steve how he knows his firms are taking on more debt to
show how good they are, and that they are not in trouble and borrowing a
lot to try to cover costs and stay in business. Well, this is a much better
question than I had a right to ask (only by accident), and it is why we
think of that model as a parable and don’t take it too literally. That is
probably at least part of why Steve agreed to be advisor to the awkward
skinny longhaired kid.
I had mostly great first-year courses at Penn, especially from Dave
Cass, Bob Pollak, and Karl Shell. When I was a student at Yale, I had more
personal interactions with faculty members, including my co-author
Gerry Jaynes, Bill Brainard, Don Brown, Al Klevorick, Sharon Oster, and
of course my advisor, Steve Ross. Besides my advisor, Bill Brainard probably had the largest influence. I think he didn’t like writing papers and
fighting through the review process, but he was the source of the main
idea of a large fraction of the papers produced in the very successful Yale
Economics Department. He and Steve Ross were old-school in the sense
that they worked on research on a wide variety of topics, something that
seems rare in my vintage and in younger economists. I followed these
advisors in adopting a wide breadth of research. Working on many topics
suits my restlessness, a sort of intellectual short attention span. My
co-author Doug Diamond has focused on banking in his whole career, but
I have only written three banking papers: the Prize paper (Diamond and
Dybvig (1983)) and two policy-oriented pieces (Diamond and Dybvig
(1986) and Dybvig (1993)). My remaining papers cover a lot of topics.
My advisor, Steve Ross, was a great teacher, and he placed many PhD
students at top universities. He seemed to have a second sense about just
how much help a student needed. While I was taking his PhD-level
finance course, I stopped by his office. He said some people don’t know
how to take a hint. He threw out good research ideas in class, but nobody
ever took him up on them. He pointed to one idea from the most recent
class, an open question about whether the market portfolio is efficient,
which is (in principle) a testable restriction that can help us to distinguish

251

[p. 35]

252

THE NOBEL PRIZES

alternative theories. He pointed out that this is a finite-dimensional problem that should be tractable, and the answer would be interesting either
way it came out. This became the paper published as Dybvig and Ross
(1982). The experience of writing with Steve taught me what I needed to
jumpstart my research career. After that, Steve gave me help in my
research, but not too much. The amount and style of help Steve gave
seemed to vary a lot across students. He just knew what each of us
needed.
My PhD thesis at Yale included papers (published as Dybvig
(1982,1983)) that looked at the question of recovering preferences from
behavior. The results in these papers can be interpreted as versions of the
uniqueness results of revealed preference theory specialized to risk preferences. In some form, these results can be used in practice for eliciting a
client’s risk preferences from stated choices. By this time, most of Steve’s
work was in finance and he was viewed as a financial economist. I asked
him whether my thesis was in finance, and he responded, “Finance is the
set of things people interested in finance study,” which I took to mean
“No, but it’s okay.” I liked finance a lot at that point, but I suspected it was
only because Steve was so charming and made everything magical. After
a year and a half in the Economics Department at Princeton, I figured out
that I really do like finance, and now most of my work is in finance.
In graduate school, I wrote one finance paper, three papers in economic theory, two papers in labor economics, and one paper in industrial
organization. Later, most of my papers have been in finance: endowment
management, asset-liability management, risk management, fixed-income, option pricing, capital structure, asset pricing, performance measurement, lifetime consumption and investment, incentives for managers,
decisions by corporate boards, banking (including the Prize paper with
Doug Diamond), risk management, performance measurement, and
liquidity. I have also written papers on diverse topics in other areas,
industrial organization, law and finance, incentives in hierarchies, economic theory, and the central bank decision problem. My general rule is
to work on what is most interesting to me at the time, since it is hard
work to spend three hours on something I don’t care about but not a challenge to spend 60 hours on something I am interested in. There are many
reasons for being interested in a problem, for example, curiosity, large
benefit to society, or dissatisfaction with what other people are saying.
Dissatisfaction with what other people are saying does not sound very
nice or important, but it is honorable because sorting out confusions in
the literature can often make a big contribution. My best contributions
have probably come from curiosity. I think that curiosity points us naturally at where understanding is most lacking, and this is more likely to
benefit society than the direct approach of setting out to benefit society

[p. 36]

Philip H. Dybvig Biography

from the outset. Another thing that is important is not to be too rigid.
Although there are types of experiments that require a lot of advanced
planning, it is usually better to be flexible and understand we have an
option at every point in time to switch to a more promising project, if we
learn that the current project is less interesting than we expected. One
exception to working on what is most interesting is that we need to finish
good papers that are nearly done and push them through the publication
process. It is our job to communicate good research, and without communication it is just a personal diversion that does not benefit anyone else.
To summarize, I think that passions about a number of activities in my
early life primed my brain for research and kept my curiosity alive. I have
focused on music and games as two activities that helped my development, but I think it was important to have passions that used my brain,
and perhaps the particular passions did not matter so much. I would suggest that parents should help kids to find passions that keep them thinking, but I would also warn against dictating what those passions should
be.

references
Cowles, Alfred, 1933, “Can Stock Market Forecasters Forecast?” Econometrica 1,
309–325.
Diamond, Douglas W., and Philip H. Dybvig, 1983, “Bank Runs, Deposit Insurance,
and Liquidity,” Journal of Political Economy 91, 401–19. Reprinted in Federal
Reserve Bank of Minneapolis Quarterly Review Winter 2000, 14– 23, http://
minneapolisfed.org/research/qr/qr2412.pdf.
Diamond, Douglas W., and Philip H. Dybvig, 1986, “Banking Theory, Deposit
Insurance, and Bank Regulation,” Journal of Business 59, 55–68.
Dybvig, Philip H., 1982, “Recovering Preferences from Preferences over Nominal
Gambles,” Journal of Economic Theory 28, 354–360.
Dybvig, Philip H., 1983, “Recovering Additive Utility Functions,” International Economic Review 24, 379–396.
Dybvig, Philip H., 1993, “Remarks on Banking and Deposit Insurance,” Review of
the Federal Reserve Bank of Saint Louis 75:1, 21–24.
Dybvig, Philip H. and Stephen A. Ross, 1982, “Portfolio Efficient Sets,” Econometrica 50, 1525–1546.
Ross, Stephen A., 1977, “The Determination of Financial Structure: The Incentive-Signalling Approach,” Bell Journal of Economics 8, 23–40.

253
