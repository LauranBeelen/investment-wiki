# Raw capture: 16. Portfolio Management

- Channel: MIT OpenCourseWare (https://www.youtube.com/channel/UCEBb1b_L6zDS3xTUrIALZOw)
- URL: https://www.youtube.com/watch?v=8TJQhQ2GZ0Y
- Uploaded: 2015-01-06
- Length: 1:28:37
- Retrieved: 2026-12-25
- Method: manual captions downloaded from YouTube (9969 words), grouped into blocks of about 30 seconds. Each block starts with its timestamp.
- Note: automatic captions contain transcription errors, most often in names and numbers. YouTube creators also re-date video titles, so the upload date above is the date of the content.

## Chapters listed by the uploader

- 00:00 Introduction to the class
- 00:28 Class goals and philosophy
- 02:46 Portfolio construction exercise
- 07:28 Analyzing portfolio assets
- 13:58 Spending, income, and goals
- 19:15 Portfolio theory and risk
- 27:54 Two-asset case studies
- 43:10 Risk, metrics, and 60/40
- 50:26 Risk parity and diversification
- 1:04:24 Synchronization and market risk
- 1:12:13 Q&A and closing thoughts

## Description written by the uploader

> MIT 18.S096 Topics in Mathematics with Applications in Finance, Fall 2013
> View the complete course: http://ocw.mit.edu/18-S096F13
> Instructor: Jake Xia
>
> This lecture focuses on portfolio management, including portfolio construction, portfolio theory, risk parity portfolios, and their limitations.
>
> License: Creative Commons BY-NC-SA
> More information at http://ocw.mit.edu/terms
> More courses at http://ocw.mit.edu

## Transcript

Everything below this line is the caption text, unedited.

---

[00:00] The following content is provided under a creative commons license. Your support will help MIT open courseware continue to offer high quality educational resources for free. To make a donation or view additional materials from hundreds of MIT courses, visit MIT open courseware at ocw.mit.edu. All right, let's let's start. So first of all,

[00:31] I hope you'll be enjoying the class so far. And thank you for filling out the survey. So we got some very useful and interesting feedbacks. One of the feedbacks is my impression I haven't got a chance to talk to my co lecturers or colleagues yet. But I read some comments. You were saying that some of the problem sets are quite hard. Right? The math part may be bit bit more difficult than the lecture.

[01:03] So I'm thinking so this is this is really the application lecture and from now on after three more lectures by there will be essentially the remainders are all applications. The original point of having this class is really to show you how math is applied, to show you those cases in different markets, different strategies and in the real industry. So I'm trying to think how do I give today's lecture with the right balance?

[01:35] You know, this is after all the math class. Should I give you more math or should I you have you had enough math? I mean something like from the survey you probably had enough math. So I'll probably want to focus a bit more on the application side. And from the survey also seems like most of you enjoyed or wanted to listen to more on the application side. So anyway, as you've already learned from Peter's lecture, the so-called modern portfolio theory. And it's actually not that modern

[02:08] anymore, but we still call it modern portfolio theory. So you probably wonder in the real world how actually we use it. Do we follow those steps? Do we do those calculations? And so today I like to share with you my my experience on that, both in the past different area and today probably more focused on the on the buy side. Oh, come on in. Yeah. Actually these are my colleagues from Harvard Management. So

[02:41] so they will they will be able to ask me really tough questions. So anyway, so how I how I'm going to start this class. You wonder why I handed out each of you a page. So does everyone have a blank page by now? Yeah. Actually yep. So yeah, could you also pass to Yeah. So I want everyone of you use that blank page to construct a portfolio. Okay. So you

[03:14] say well I haven't done this before. That's fine. Do it totally from your intuition from your knowledge base as of now. So what I want you to do is to write down to break down the 100% of what you want to have in your portfolio. Okay, you said give me choices. No, I'm not going to give you choices. You think about whatever you like to put out, wide open, right? And don't even ask me the goal or the criteria based on what you want to do. And so

[03:45] totally free thinking and but I want to you do it in 5 minutes. So don't overthink it and hand it back to me. Okay. So that's really the first part I want to show intuitively how you can construct a portfolio. Okay. So what what does a portfolio mean? Okay. That I have to explain to you. Let's say for undergraduates here, so your parents give you some allowance. You manage to save a $1,000 on the side. decided to put into investments, buying stocks or whatever, or

[04:18] you know, gambling, or buy lottery tickets, whatever you can do. Just break down in percentage. That could be $1,000 or you could be a portfolio manager have a hundred billions of dollars or whatever or then and save they raise some money, start a hedge fund. They may have $10,000 to start with. How do you want to use those money on day one, right? Just think about. And then so while you're filling out those pages, so please hand it back to me. It's your choice to put your name down or not. And then I will start to assemble those

[04:55] ideas and put on the blackboard. And sometimes I may come back to ask you a question, you know, why do you want to put this? So that's okay. I don't feel embarrassed. I will not going to put you on the spot. But the, the idea is I want to use those example, right? To, to show you how we actually connect theory with with practice. I, I remember when I was a college student, I learned a lot of different stuff, but I remember one lecture so well.

[05:25] One teacher told me one thing. I still remember vividly well, so I want to pass it on to you. So how do we learn something useful, right? You always start with observation. So that's kind of the physics side. You collect the data, you ask a lot of questions, try to find, find the patterns. Then you, what you do? You build models.

[05:59] You have a theory. You try to explain what is work, working, what's repeatable, what's not repeatable, right? So that's where the mass comes in. You solve equations sometimes, but in economics, a lot of times, unlike physics, the repeatable patterns are not so obvious. So what you do after this? So you you come back to observations again. You confirm your theory and verify your predictions

[06:33] and find your error. Then this feeds back to this rule. And a lot of times, the verification process is really about understand understanding special cases. That's why today I really want to illustrate the portfolio theory use a lot of special cases. And so can you start to hand back your portfolio construction by now? Okay, so just just hand back whatever you have. One You will have one thing on the

[07:04] paper, that's fine, or many things on the paper, or you think as a portfolio manager, or you think as a trader, or you think as simply as a student, as as yourself. All right, so I'm getting things back. I will start to write on the blackboard and you can finish what you started.

[08:24] By the way, that's the only slide I'm going to use today. I'm not because I realized if I show you a lot of slides, you probably can't keep up with me. So I'm going to write down everything, just take my time. And so hopefully you get a chance to think about questions as well.

[10:16] Okay, I think is it Is anyone finished? Any more? Okay. All right. Okay, great. You guys are awesome. Okay, let me just have a quick look to see if I missed any. Okay.

[10:46] Wow. Very interesting. So I have to say so some people have high conviction, 100% in one of those. Uh I think I'm I'm going to I'm not going to read your names, so don't worry. Okay. Okay, I'm just going to read the the assets people put down. Okay. So small cap equities, bonds, real estate, commodities, those were there. Uh quantitative strategies, selection

[11:20] strategies, deep value models, food, drug sector models, energy, consumer, S&P index, ETF fund, government bonds, top hedge funds. So natural resources, timberland, farmland, checking account, stocks,

[11:51] cash, corporate bonds, rare coins, lotteries, collectibles. That's that's very unique. And Apple stock, Google stock, gold. Long-term saving annuities.

[12:23] So Yahoo. Morgan Stanley stocks. I like that. Okay. Family trust. Okay. I think that's that pretty much covered. Okay. So I would say that list is more or less here. So after we you done this when you when you were doing this, what kind of questions came to your mind?

[12:53] Anyone wants to uh Yeah, please. What's the right balance to draw in my portfolio? Like would it be between like cash, bills, bonds, and stuff like that? Yeah. How do you do it really? What's the criteria? And uh so before we answer that question, how you do it? How do you group assets or exposures or strategies or even people, right, traders together? I mean, before we answer all those questions, we have to ask ourselves

[13:25] another question. What is the goal? What is the objective? Right? So we understand what portfolio management is. So here in this class, we are not talking about how to come up with a specific winning strategy in trading or investments, but we are talking about how to put them together. So this is what a portfolio management is about. So before we answer how, let's see why. Why we do it? Why do we want to have a portfolio? Right? That's a that's a very a very good point. So let's understand uh the goals of um

[13:59] uh portfolio management. So before we understand goals of portfolio management, let's understand your um your situations, everyone's situation. So let's

[14:32] So let's look at this chart. So I'm going to plot your spending as a function of your age. So when you are age zero to age of 100 So everyone's spending pattern is different. So I'm not going to tell you this is the spending pattern. So obviously when kids are young, they probably don't have a lot of hobbies or other tuition, but they have some basic needs. So they

[15:02] they spend. Then the spending really goes up. Now your parents have to pay your tuition or you have to borrow loans, scholarships. And then you have this college. Then you have you're married, you have kids, you need to buy a house, buy a car, pay back student loans. You have a lot more spending. Then you go on vacation, you you buy investments, you you just have more spending coming up. So but it goes to a certain point, it will taper down, right? So you're not going to keep going forever. So that's

[15:34] your spending curve. And the other curve you think about is what's your income? What's your earnings curve? You don't you don't earn anything when you're just when you're just born. But you're earning. So this is spending. So let's call this 50. Your earning probably typically peaks around age of 50. But it really depends. Then

[16:07] you probably go down back up, right? So that's your earning. And do they always match well? They don't. So how do you make up the difference? Right? You hope to have a fund, have a investment on the side which can generate those cash flows to balance your earning versus your spending. So, that's only one simple way to put it. So, you got to ask about your situation.

[16:38] What's your cash flow look like? So, then so you say my objective is I'm going to retire at age of 50. Then after age of 50, I will live free. I travel around the world. Then I calculate how much money I need. So, that's one situation. The other situation is I want to graduate and I pay back all the student loan in one year. Right? So, that's probably another and typically people have to plan this out. And or if I'm managing um a university endowment, so I have to think about what the the

[17:09] university's operating budget is like. How much money they need every year drawing from this fund? And then by maintaining protecting the total fund for basically a perpetual purpose, right? Ongoing and keep growing it. You you ask for more you know contributions but at the the same time generate more return. So, that's if you're a pension fund, you have to think about at what time frame a lot of the people, the workers will retire, they will actually draw off from the pension.

[17:39] Right? And so every situation is very different. I mean let me even expand it. So, you think oh this is all about the investment. No no no this is not this not just about the investment. So, I was a a trader for a long time at Morgan Stanley and later on a trading manager. So, when I had many traders working for me the the question I was facing is how much money I need to allocate to each trader, let them trade. How much risk do they take? Right? So, they all said I

[18:10] have this winning strategy. I can make lots of money. You why don't you give me more limits? No, you're not going to have all the limits. You're not going to have all the capital we can give to you. Right? So I mean I'm going to explain you have to diversify. At the same time you have to compare the strategies with different parameters, liquidity, and many other parameters. And even you don't have you even you are not managing people. Let's say uh was giving so Dan, Dave, Martin, and

[18:43] Andrew. So they start a hedge fund together. So each of them had a you know great strategy and Dan has five, Andrew has four. So they all together have 30 strategies. But so they raise certain amount of money or they just pull together the savings. But how do you decide which strategy to put more money? Right? So on day one. So those questions are very practical. So that's all So you understand your goals. That's then you're really a lot clear on which how much risk you can take.

[19:15] So let's come back to that. So what is risk? As Peter explained in his lecture, right? So risk is actually very not very well defined. So in the modern portfolio theory we typically talk about variance or standard deviation of return. So today I'm going to start with that concept, but then try to expand it beyond that. So stay with that concept for now. Risk we use standard deviation for now. So

[19:45] so what we trying to do

[20:16] So this you are familiar with this chart, right? So return versus standard deviation. Standard deviation is not go going to go So, we stop at zero. But a return can go to go below zero. And I'm I'm I'm going to reveal one formula before I go into it. I think it's useful to reveal what the previously you learned. So, let's say you have I'm going to also clarify the notation as well so you don't get confused.

[20:47] So, let's say so Peter mentioned Harry Markowitz's modern portfolio theory which won him the Nobel Prize in 1990, right, along with Sharpe and a few others. So, it's a very elegant piece of work. And so but I today I was trying to give you some special cases to help you understand that. So, let's review one of the formulas here which is really the definition. So, let's say you have a portfolio.

[21:18] Let's call the expected return of the portfolio is all of P equal to the sum of weighted sum of all the expected returns of each asset. You basically linearly allocate them. Then the variance

[21:54] or let's or yeah, let's just look at the variance. Sigma P square So, these are vectors. This is a matrix. The the one in the sigma in the middle is the covariance matrix. Okay, that's all you need to know about the mass at this point. So, I want us to go through the exercise

[22:26] on that piece of paper I just collected back to put you choice of investment on this chart. Okay. So let's start with one. So what is cash? Cash Cash is cash has no standard deviation. You hold cash. So it's it's going to be on this axis. It's a positive return. So that's here. So let's call this cash. Where is uh let me think about another Where's lottery?

[22:57] So you buy um your power power ball, right? So where's lottery from? You put let's assume you put everything in lottery. So you're going to lose so your your expected value is very close to lose 100% and your standard deviation is probably very close to zero. So you'll be here. So you're somewhere Oh no no it's not exactly zero. So okay fine. So maybe it's somewhere here.

[23:29] Okay. So not 100% but you still have a pretty small deviation from getting losing all the money. What is coin flipping? So let's say you decide to put all your money to gamble on the fair coin flip. Fair coin. Zero. So expected return is zero. What is the standard deviation of that? Good. So 100%

[24:06] So we we kind of got the three extreme cases covered. Okay. So where's um where's US government bond? So let just call it five year note or 10 year bond. So it should returns better than cash with some volatility. Let's call it here. What is investing in startup venture capital fund?

[24:36] Like pretty up there, right? So you probably get a few very high return, but you can lose all your money. So probably somewhere here. VC. Uh Buying stocks, let's call it somewhere here. Our last application lecture you heard about investing in commodities, right? Trading gold, oil. So that has higher volatility. So sometimes higher returns.

[25:10] So let's call this commodity. And the ETFs is typically lower than single stock volatility. So because it's unlike just like index funds. So here. Are there any other choices you like to put on this map? Okay. So let me just look at what you you came up with. Real estate. Okay. Real estate, I would say probably

[25:40] somewhere around here. Private equity. Probably somewhere here. Or investing in hedge funds, right? Somewhere. So I think that's enough example to cover. So now let me turn the table around say ask you a question. How given this map, how would you like to pick your investments?

[26:13] So you learned about the portfolio theory. As a so-called rational investor, you try to maximize your return at the same time minimize your standard deviation, right? I I hesitate to use the term risk, okay? Because as as I said, we we need to better define it. But let's just say you try to minimize this but maximize this, the vertical axis. Okay, so let's just say you try to find the highest possible

[26:44] return for that portfolio with the lowest possible standard deviation. So would you pick this one? Would you pick this one? Okay, so then eliminate those two, but for this that's actually all possible, right? So then that's where we learned about the efficient frontier. So what is efficient frontier? It's really the

[27:16] the possible combination of those investments you can push out to the boundary that you can no longer find another combination given the same standard deviation. You you no longer have you can find a higher return. So you reach the boundary. And same is true that for the same return you can no longer minimize your standard deviation by finding another combination. Okay, so that's called efficient frontier.

[27:55] How do you find the efficient frontier? Right? That's what essentially those work were done and got them Nobel Prize. Obviously it is more than that but but you get the flavor from the previous lectures. So what I'm going to do today is really reduce all these to the special case of two assets. Then we can really derive a lot of intuition from that.

[28:53] So we have sigma R. We're going to ignore what's below this now, right? We don't want to be there and we want to stay on the upright. So let's consider one special case. Um so again, for that, let's write out for the two assets. So what is R of P? It's W 1 R 1 plus 1 - W 1 R 2, right? Very simple math. And what is sigma P? So the standard deviation of the

[29:26] portfolio or the variance of that which is a square, we know that's that's for the two asset class special case. So let me give you um further uh restriction which let's consider

[30:04] if R 1 equal to R 2. Again, here meaning expected return. All right, I'm simplifying some of the notations. And sigma 1 equal to 0 and sigma 2 not equal to 0. What is rho? What is the correlation? 0, right? Because you you have no volatility on

[30:35] Okay. So what is uh so What's that? It's really undefined. It's really undefined. Yes. Yeah. Yeah. There's no Yeah. That's right. Okay. So, let's look at this. Uh so, you have sigma two here. Sigma one is zero. And uh you have R one equal to R two. What is R of P?

[31:07] It's R, right? So, because the weighting doesn't matter. So, it's going to You know it's going to be fall along this line. So, here is when sigma weight one equal to zero. So, weight you weight everything on the second asset. Here, you weight the first asset 100%. So, you have a possible combination along this line along this flat line. It's very simple, right? So, I like to

[31:38] start with really a simple case. So, what if what if sigma one also is not zero, but sigma one equal to sigma two. And further I impose impose the correlation to be zero. Okay? What is this line look like? So, I have sigma two equal to sigma one.

[32:09] And all one still equal to all two. So, all P still equal to all one or all two, right? What is this line look like? So, volatility is the same. Return is also the same of each of the asset class. You have two strategies or two instruments. They are zero correlated. How would

[32:40] how would you combine them? So you take the derivative of this variance with regarding to the weight, right? And then you minimize that. So that's you what you find is so at this point is all one equal to zero or I I'm sorry, W one or W one equal to one. You are at this point. Right? Agree? So you choose either you will be ended up portfolio exposure in

[33:12] terms of return and variance will be right here. But what if you choose so when you try to find the minimum variance, you actually end up I'm not going to do the math. You can do it afterwards. You check by yourself. Okay? You will find at this point that's when they are equally weighted half and half. So you get

[33:48] square root of that. So you actually have a sig significant reduction of the variance of the portfolio by choosing half and half, zero correlated portfolio. So what's that called? What's that benefit? Diversification, right? When you have less than perfectly correlated, positively correlated assets, you can actually achieve the same return but having a lower standard deviation. I say, okay, that's fairly straightforward. So

[34:19] so let's look at a few more special cases. I want really to have you establish this intuition. So let's think about what if in the same example, what if row equals to one? Perfectly correlated. Then you can't, right? So you end up just at this one point. Agree? Okay.

[34:55] What if it's totally negatively correlated, perfectly negatively correlated? What does this line look like? Right? So if you weight everything to one side, you're going to still get this point.

[35:29] But if you weight half and half, you're going to achieve basically zero variance. I think we you showed that last time. You learned that last time. Okay? And so let's look beyond those cases. So what now let's look at so R1 does not equal to R2 anymore.

[36:09] Sigma 1 equal to zero. There's no volatility of the first asset. So that's cash. Okay. So that's riskless asset in the first one. So that so let's even call it R1 is less than R2. So that's the right? You have the cash asset and then you have a non-cash asset. Row equal to zero, zero correlation. So let's look at what this line looks like.

[36:54] So all one all two sigma two here. When you when you weight asset two 100% you're going to get this point, right? When you weight asset one 100% you're going to get this point, right? So what's in the middle of your return

[37:24] as a function of variance? Can someone guess? Zero. Try again. Yeah, I know I know. Thank you. Are there any other answers? Okay, this actually let me just derive very quickly for you, right? Sigma one equals zero, row equal to zero. What's sigma p?

[38:03] Right? And sigma p is essentially it's proportional to sigma two with the weighting. Okay. And what's all? All is a linear combination of all one and all two. So it's still

[38:36] so it's linear. Okay? So because in these cases you actually you essentially you return is a linear function. And the slope, what is what is the slope of this? Oh, let's let's wait on the slope so we can we can come back to this because this actually relates back to the so-called the

[39:07] capital market line or capital allocation line, okay. Cuz last time we talked about the efficient frontier. That's when we have no riskless assets in in the portfolio, right? Cuz when you add on cash, then you actually you can select you can combine the cash into the portfolio by having a higher higher boundary, higher efficient

[39:41] frontier and essentially higher return with the same exposure. So let's look at a couple more cases then I will tell you so I think let's look at so all one is less than all two and volatilities are not zero. Also sigma one is less than sigma two

[40:13] but it has it has a negative correlation of one. So you have asset one, asset two and as we know when you pick half and half this goes to zero. So this is a quadratic function. You you can verify and prove it later.

[40:44] And what if when row equal to zero and uh I actually I I want to So sigma one should be here, okay? So when row uh equal to zero, this no longer goes to the variance can no longer be minimized to zero. So this is your efficient frontier, this part.

[41:23] I think that's uh enough examples of two assets for the efficient frontier. So you you get the idea. So then what if we have three assets, right? So let me just touch upon that very quickly. If you have one more asset here, essentially you can you can solve the same equations and uh you is when the stream uh special case I want I can you can verify afterwards you know all the volatilities are equal and the zero correlation among the assets.

[41:54] You're going to be able to minimize sigma p equal to one over the square root of three of sigma one, okay? So it seems pretty neat, right? The math is uh not hard and straightforward, but uh it gives you the idea how answer your question, how to select them when you have you start with two. Right? So why two assets are so important? In what's what's the implication in practice?

[42:26] It's actually it's a very uh popular combination. A lot of the the asset managers they simply benchmark to uh bonds versus equity. And one famous combination is really 60/40. They call it 60/40 combination, 60% in equity, 40 in bonds. And even nowadays any fund manager you have that people still ask you to compare performance with that combination. So the two asset examples

[42:56] seem to be quite easy and simple, but actually it's uh it's a very uh important one to to compare. And that will lead me to get into the risk parity discussion. But before I get to risk parity discussion, I want to review the concept of beta and sharp ratio.

[44:20] So that's so your portfolio return you this is your benchmark return of M expected return. This is the RF is the risk free return. So essentially your cash return and alpha is what you can generate addition additionally. So let's even not to worry about this small other terms or not necessary small, but for the simplicity I just reveal that. So that's your beta. Now Uh is the Sharpe

[44:53] ratio? Okay and and you can you can So sometimes Sharpe ratio is also called risk weighted

[45:24] risk weighted return or risk adjusted return. Okay. And how many of you have heard Kelly's formula? So Kelly's formula basically gives you that when you have let say in the in the gambling example you know your winning probability is P.

[45:55] So how this basically tells you how much to size up, how much you want to bet on. This very simple formula. So if you have winning probability of 50 50 how much you bet on? So if you have P equal to 100% you you you bet 100% of your position. If you have a winning probability of negative 100%

[46:28] so that what does it mean? That means you 100% probability of losing it. What do you do? You bet the other way around, right? You bet the other side. So when P equal to negative I'm sorry I should why I said when P equal to zero you you losing probability becomes 100% right? So you bet 100% the other way. Okay. So that I leave to you to think about you know that's when you have discrete outcome case. And

[46:59] but when you construct a portfolio, this leads to the next question is in addition to the efficient frontier discussion, is that really all about asset allocation? Is that how we calculate our weights of each asset or strategy to choose from? The the answer is no, right? So let's look at the 60/40 portfolio example.

[47:42] So again, two assets, stock. Stock has let's say 60% 40% bonds. So on this

[48:27] so typically your stock I mean stock volatility is higher than the bonds and the return is expected return is also higher. So your 60/40 combination is likely fall on this on the higher return and the higher standard deviation part of the of the efficient frontier. So the question was so that's typically people do before 2000. You know, a real asset manager, the easiest way or the passive way is just to allocate 60/40. But,

[49:01] after 2000, what happened was, you know, when after the equity market peaked, and the bond had a huge rally, right? As you know, first, you know, Greenspan cut interest rate and before the Y2K in the year 2000, you think it's kind of funny. At that time, everybody worried about the year 2000 coming up. All the computers is going to stop working because all the software were not prepared for crossing this millennial

[49:34] event. So they had to cut interest rate for this event. But actually, nothing happened. So everything was okay. But then left the market with plenty of cash and also after the tech bubble burst it. So that was a good portfolio, but then obviously in 2008 when the equity market crashed, the bond market, the government bond, high-grade market had a huge rally. And so that made people question that is this 60/40 allocation of

[50:07] asset simply by the market value, the optimal way of doing it, even though you are falling on the efficient frontier. But how do you compare different points? Is that simple choice of your objectives, your situation, or there's actually another ways to other ways to optimize it? So that's where the risk parity concept was really The concept has been around, but the term was really coined in 2005, so quite recently by by a guy named Edward Chan.

[50:41] He basically said, okay, instead of allocating 60/40 based on market value, why why shouldn't we consider allocating risk instead of targeting return, targeting asset amount? Let's target Let's think about a case where we can have equal weighting of risk between the two assets. So, risk parity really means equal risk weighting rather than equal a market exposure. And then the further step he took was he said, okay, so this

[51:17] actually okay, so equal risk. So you have lower return and lower risk, lower standard deviation. But sometimes people really want a higher return, right? How do you how do you satisfy both? You know, higher return and lower risk. Is there a free lunch? So he was thinking, right? So there is actually. So not not quite free, but it's the closest thing you probably heard this phrase many times. The closest thing in

[51:48] investment of free lunch is diversification. Okay. And so he's he's using a leverage here as well. So but let me talk about a bit more about diversification, give you a couple of more examples. Okay. That that phrase about the free lunch and the diversification wasn't actually from Is that from Markowitz? People gave him that term. Okay. But anyway, so

[52:21] so let me give you another simple example. Okay. So let's consider two asset A and B. In year one A goes up to basically doubles. And year two goes down 50%. So where does it end up?

[52:58] So started with 100% it goes up to 200% then you you go 50% on the new base. So returns nothing, right? It comes back. So asset B in year one loses 50% then doubles uh up 100% in the year two. So asset B you basically goes down to 50%

[53:30] and it goes back up to 100% So that's when you look at them independently. But if what if you had a 50/50 weight of the two assets. So someone is quick on math can tell me what what does it change? So A goes up like that, B goes down like that. Now you have a 50/50 A and B. So let's look at the magic. So in

[54:01] in year one A you have only 50% so it goes up 100% so that's up 50% on the total basis. B you also weight 50% but it goes down 50% so you you have lost 25% so at the end of the year one you actually so this is the combine

[54:35] 50/50 portfolio year one and year two. So you start with one 100 you're up uh to 1.25 at this point. Okay. So at the end of year one you rebalance, right? So you you have to come back to 50/50. So what do you do? So this becomes 75, right? So you no longer have the 50/50 weight equal. So you have to sell A to come

[55:07] back to 50 and buy, use the money to buy B. So you have a new 50 50% weight asset. Again, you can you can figure out the mass. But what what it happens in the following year when you have this move, this comes back 50 %, this goes up 100%. You return another 25% positively without the volatility.

[55:39] So you have a straight line. You can keep so you this two year is a so that's so-called diversification benefit. And in the 60 40 bond market, that's really the idea people think about how to you know combine them. And so let me talk a little bit about risk parity and how you actually achieve them. I I try to leave plenty of time for for questions.

[56:12] So that's the return and so let's let's forget about these. So let's leave cash here. Okay. So the previous example I gave you, when you have two assets, one is cash, all one. The other is not. The other has a volatility sigma

[56:44] two. You have this point, right? So and I said what's in between is a straight line. That's your asset allocation, different combination. Did it occur to you why can't we go beyond this point? So this point is when weight W 2 equal to 1, W 1 equal to zero. Right? That's when you weight everything

[57:18] into the asset two. But what if you go beyond that? What does that mean? So okay, so let's say can we have W 1 equal to minus 1 W 2 equal to plus 2. So they still add up to 100% but what's negative 1 mean? Borrow. Borrow, right? So you you went short cash 100% you borrow money, you borrow 100% of cash then put into to buy equity or

[57:53] whatever risky assets here. So you have plus 2 minus 1. What is the return look like when you when you do this? So RP equal to W 1 R 1 plus W 2 R 2. So minus R 1 plus 2 R 2. That's your return. It's it's this point here.

[58:23] What's your variance look like or standard deviation look like? As as we did before, right? So sigma P simply equal to W 2 sigma 2. So in this case it's 2 sigma 2. So you're two times more risky two times as risky as the asset two. So this introduce the concept of leverage.

[58:56] Whenever you go short you introduce leverage. You actually on your balance sheet you have you have two times of asset two. You also short uh one of the other instrument, right? So that's your that your liability. So your net is still one. Um so what this uh risk parity says is okay so we can target on the equal risk uh waiting which will give you somewhere around

[59:29] let's call it 25 25% bonds, 75% 25% equity, 75% of fixed income. So or in other words 25% of stocks, 75% of bonds. So you have lower return but if you leverage it up you actually have higher return higher expected return given the same

[59:59] amount of uh standard deviation you achieved by leveraging up. Obviously you leverage up, right? Uh that's other implication of that. We haven't talked about the liquidity risk but that's a that's a different topic. So uh what's your Sharpe ratio look like for for risk parity uh portfolio?

[1:01:08] So you you essentially maximized the Sharpe ratio or risk adjusted return by achieving the risk parity portfolio. So 60-40 is here, you actually maximize that and um this is this leverage matter is when you leverage up the Sharpe ratio change or not.

[1:01:41] So let's look at that that straight line this example, okay. So we we said Sharpe ratio equal to right? So RP

[1:02:15] what is sigma P? Two sigma two, right? When you leverage up so this equals to R two minus R one divide by sigma two. So that's the same as you at this point. So that's essentially the slope of the the whole line. It doesn't change.

[1:02:46] Okay, so now you can see the connection, right? Between the slope of this curve and the Sharpe ratio and how that links back to beta. So let me ask you another question. When a when a portfolio is uh when a portfolio has higher standard deviation of sigma P will beta to specific asset increase or decrease?

[1:03:16] So how what's the relationship intuitively between beta? So let's say look at the 60/40 example, okay? Your portfolio you have stocks, you have bonds in it. So I'm asking you what is really the beta of this 60/40 portfolio to the equity market? When equity market it becomes when the portfolio becomes more volatile is your beta increase increasing or decreasing?

[1:03:48] So you can derive that um I'm going to tell you the result but uh I'm not going to do the math here. So beta equals to you can in this special case is sigma p over sigma 2. Okay? I I All right. So so much for for all these. I mean sounds like everything is nicely solved

[1:04:19] and uh so coming back to the real world let me bring you back, okay? So are we all set for portfolio management you know we can program make a robot to do this. Why do we need all these guys work on the portfolio management? All right. So or why do we need any anybody to you know to to uh to manage a hedge fund? You can just give money, right? So why do you need somebody anybody to put together? So before I answer this question let me

[1:04:51] show you a video.

[1:06:03] Okay. Um Anyone heard about the the London Millenium Bridge? So it was bridge built around that time and thought it it had the latest technology and would really perfectly absorb you know you heard about soldiers marching across bridge and crush the bridge. When everybody's walking in sync your force gets you know synchronized then the bridge was not

[1:06:37] designed to take that synchronized the force so the bridge collapsed collapsed in the past. So they when they designed this they took all that into full into account but what they haven't taken to what they hadn't taken to account was the the support of that is actually so they allowed the horizontal move to take take that tension away. But the problem is when everybody sees more people walking in sync then the whole bridge thought to sway,

[1:07:08] right? Then the only way to keep a balance for you standing on the bridge is to walk in sync with other people. So that's that's a survival instinct. And so I got the I mean that's actually my friend the Fidelity Ren Chan, Dr. Ren Chan brought this up to me. He said, oh, you're doing how do you how do you think about the portfolio risk, right? This is what happened in the financial market in 2008. When you think you got everything figured out, you have the optimal strategy.

[1:07:42] When everybody start to implement the same optimal strategy for your own as individual, the whole system is actually not optimized. It's actually in danger. Let me show you another one. Okay. These are metronomes, right? So if you start anyway you like Are they in sync?

[1:08:12] Not yet. What what is he doing? You just have to listen. You only have to listen to it. You don't have to see it. So what's going on here? This is not the

[1:08:47] metronomes don't have brains, right? They don't really follow the herd. Why why are they synchronizing? Okay. If you if you're expecting they are getting out of sync, it's not going to happen, okay? So I'm going to stop right here, okay?

[1:09:20] You can try as many How How I get out of this? Okay. So you can try you can look at there's actually a book written on this as well. So but the phenomena here is not nothing new but what when he did this what did he what's what's that mean when he actually raised that thing on the plate and put on the coke cans

[1:09:53] what happened why why why is is that is so significant? They are connected, right? So they are interconnected. Before they are individuals now they are connected and why did I show you the London Bridge and and this at the same time? What's what this to do with portfolio management? What's this to do with portfolio management?

[1:10:26] Right. Right. Very well said. So if you're looking for this stationary best way of optimizing your portfolio chances are everybody else is going to figure out the same thing and eventually you end up in this situation that you actually get killed. Okay. So that's the that's the that's the thing the last thing what you learned today

[1:10:59] what you walk away with this okay today is not what I want you know that all the problems are solved. Right? So you say oh the problem solved Nobel Prize were given. So let's just program them. No. You actually is a dynamic situation. You you have to so that makes the problem interesting right as a younger generation you're coming to the field the excitement is there are still a lot of interesting problems out there,

[1:11:31] unsolved. You can you can you can beat the others already in the field. And and so that's one takeaway. And what are the takeaways you think by by listening to all these? Diversification. There is there is a free lunch. Yeah, so not so free, right? In the end. It's free to a certain extent, but but it's something, you know, it's better than not diversified, right? It

[1:12:03] depends on how you do it, but there is a way you can optimize. And so it's I want to leave it with you. I actually want to finish a few minutes earlier so that you can ask me questions. You can ask, you know, it's probably better to have this open discussion. And so I want you to walk away to to to really keep in mind is in the field of finance and particularly in the quantitative finance it's not mechanical. It's not like solving physics problems. It's not like

[1:12:37] you get everything's figured out. It becomes predictable, right? So the the level of predictability is actually very much linked to a lot of other things. Physics, you solve Newton's equations. You have a controlled environment and you know what you're getting in the outcome. But here you when you participate in the market, you are changing the market. You're you're adding on other factors into it. So think more from a broader scope point of

[1:13:08] view rather than just solve the mathematics. That's why I come back to the original of if you walk away from this lecture, you remember what I said at the very beginning. Solving problems is about observe, collecting data, building models, then verify and observe again. Okay? So then with that I end right here? So, questions? So, does that Does this have anything to do with like

[1:13:39] It kind of sounds like game theory. I'm not exactly too sure cuz you have like a huge population and you have no stable really like no stable equilibrium. Does it have anything to do with game theory by any chance? It has a lot to do with game theory, but not only to game theory. Right? So, game theory you have pretty well defined set of rules then two people play chess against each other. That's where computer actually can become smarter. Right? So, in this market situation you have so many people participating

[1:14:13] with not without clearly defined rules. There are some rules, but not not always clearly defined. And so it's much more complex game theory and but but it's part of it. Yeah. Then Yeah. Can you talk a little about why some of the risk parity portfolios did so poorly in May and June when rates started to rise and what about their portfolio caused them to do that? Good question. Right? So, as you can see here what the risk parity approach

[1:14:47] does is essentially to weight more on the lower volatility asset. In this case the question is how do you know which asset has lower volatility? Right? So, you look at historical data which is you conclude bonds have the lower volatility. So, you overweight bonds. That's the essence of them. Right? So, then when bonds start to sell off after Bernanke, Fed Chairman Bernanke said he's going to taper quantitative easing so bond from a very low high yield

[1:15:20] a very low yield level the yield went much higher, interest rate went higher, bonds got sold off. So, so this get this portfolio did poorly. So, now the question is so does that prove risk parity approach wrong, or does it prove right? That's the financial crisis of 2008 prove the risk parity approach a superior approach, or does the June May experience prove this as a you know, less

[1:15:52] less favored approach? What what does it tell us? I mean, think about it, right? So it it really is inconclusive. So you you observe, you extrapolate from your historical data, but what you really what you're really doing is you try to forecast volatility, forecast return, forecast correlation, all based on historical data. It's like a lot of people use that example. It's

[1:16:22] like driving by looking at the the rearview mirror. That's what the only thing you look at. You don't know what's going to happen in front of you. Yeah, you have another question? Um given like all this new information, like do you find that people are still playing similar game like strategy with portfolio management? Very much very much true. Because why, right? So people should be smaller than that. It's very difficult to discover new asset classes. It's also very difficult

[1:16:56] to discover to invent new strategies and which you have a better winning probability. The other risk the other very interesting phenomena is most of the traders and the portfolio managers, the investors, they are career investors, meaning just like I'm if I'm the baseball coach, I'm hired to coach baseball team. Um my performance is really measured against the other teams when I win or lose, right? A portfolio

[1:17:27] manager or investor is also measured against the peers. So the the safest way for them to do is to to benchmark to a index to to the herd. So it's there's very little incentive for them to get out of the the crowd because if they are wrong they get killed first. They lose their jobs. So the tendency is to stay with the crowd. It's for survival instinct is again not the other example. It's actually your

[1:17:58] the optimal strategy for individual uh portfolio manager is really to do the same thing as other people are doing because you're you're staying with the force. And so you said that we have all these tools in the end it's not just that we could leave it to the computers we need managers. So I'm what different are the managers doing Can can you can you try to answer that question yourself? What's what's the

[1:18:29] difference between human and the computer? That's really it right? What can human add value to what computer can do? The market factors and then and news and what's going around. So taking more information, processing information, make a judgment on more holistic approach. So it's interesting question. I have to say that uh computers are beating human humans in many different ways. Can computer ever

[1:19:00] get to to the to the point actually beating human in investment? I can say confidently tell you uh that it's not going to happen. It may happen. So I don't know. Yeah. All right. Uh any other questions? Yeah. I think there is more to management than just investing. I think managers also have like key roles in human um in their HR

[1:19:32] key roles in just like managing people and ensuring that they're maximizing their talents It's just like not just oh how much money do you make, but I mean, are you moving forward in your career while you're there? So, I think management has a role to play in that as well, not just investment. Yep. I think that's a that's a good point. Yep. All right, so it's Oh, sure. Jesse. What is your portfolio breakdown? What is my personal portfolio? Well, I I'm actually very conservative

[1:20:03] at this point because um if you look at my curve of those uh uh spending and the earning curve, uh I'm basically I'm trying to protect principles rather than try to maximize return at this point. So, I would I would be sliding down more towards this this this part rather than try to go to this corner. Yeah. So, I haven't really talked much about risk. Um what is risk, right? So, I talk

[1:20:34] about volatility or standard deviation. But as we all know that uh as Peter mentioned last time as well, there are many other ways to look at risk. Value at risk or the half distribution or truncated distribution or simply maximum loss you can afford to take, right? And uh on So, but looking at a standard deviation or volatility is an elegant way. You can see we can we can I can really show you

[1:21:05] in a very simple math about the how the concept actually plays out. But in the end, actually volatility is really not the best measure in my view of risk. Why? Let me give you uh another simple example before we we leave. So, So, you let's say you have uh this is over time. This is your accumulative um return

[1:21:40] or your dollar amount. So you start from here. If you go flat, then Does anyone like to have this kind of a performance? Right? Of course, right? This is very nice. You keep going up. You never go down. But what's the volatility of that of that the volatility is probably not low, right?

[1:22:12] And then you know, on on the other hand, you could have you know, what I'm trying to say when you look at expected return, matching expected return and the volatility, you you can still really not selecting the best combination because what you really should care about

[1:22:43] is not just your volatility. And again, bear in mind all the discussion about the modern portfolio theory is based on one key assumption here is about Gaussian distribution. Okay? Normal distribution, you the two parameters, mean and the standard deviation categorize the distribution. But in reality, you have you know, many other sets of distributions and so it's a it's a it's a concept still for a

[1:23:17] lot of discussion and debate, but but I want to leave that with you as well. Yeah. Just going back to the same question about these guys asking about management and how do that they add value. I think the people who added value into there were some people who added a tremendous amount of value in the financial crisis and they were doing the same mathematics, but the difference was that their expected return of various assets was different from the entire the broad market. So if you can just know what expected return is that, probably that

[1:23:50] is the only answer to the whole portfolio management theory. Yes. If you can forecast expected return then that's yeah then you know the game. You solved yeah you solved the big part of the puzzle puzzle yeah. Good it can do the expected return full stop nothing more. Yeah I I disagree on that that's the only thing because given two managers they have the same expected return but you

[1:24:21] can still further differentiate them right? So that's yeah and that's where all all this discussion is about. Yeah. But yes expected return will drive a lot of these decisions. If you know one manager's good expected return three years later he's going to make 150% you don't really care what's in between right? You're just going to write it write it through. But if you but the problem is you don't know for sure. Yeah you you will never be sure.

[1:24:51] Yeah. I'd like to comment on that. looked at in simplified settings estimating returns and volatilities and the problem uh the conclusion from the problem was basically cannot estimate returns very well even with more data over an historical period but you can estimate volatility much better with more data. So there's really an issue of perhaps luck in getting the return estimates right with different managers which are

[1:25:24] you know hard to prove that there was really expertise behind that although with volatility you really can have have improved estimates. And I think possibly with the risk parity portfolio Mhm. those portfolios are focusing not on return expectations but saying we're going to consider different choices based just on how much risk they and equalize that risk and the expected return, you know, we should be comparable across those spreads. So. Yeah. So that's Yeah. So that highlights

[1:25:56] the difficulty of forecasting return, forecasting volatility, forecasting correlation. So risk parity appears to be another elegant way of proposing optimal strategy, but it has the same problems. Yeah. Actually, I also wanted to highlight you mentioned the Kelly criterion, which uh we haven't covered the theory for that Okay. previously, but I encourage people to look into that. It deals with issues of sort of multi-period investments as opposed to single-period investments.

[1:26:26] And most all this classical theory we've been discussing that I discussed covers just a single-period analysis, which is an oversimplification of investment. And when you are investing over multiple periods, uh the Kelly criterion tells you how to optimally basically bet with your bankroll. And the Actually, there is there's an excellent book At least I like it called Fortune's Formula that talks about where you said the origins of options

[1:26:59] theory and finance, but it does get into the Kelly criterion. And And there was a rather major discussion between Shannon, a mathematician at MIT, who advocated applying the Kelly criterion and Paul Samuelson, one of the major economists uh Yeah. Also from MIT. Also from MIT. There was great dispute about how you should do portfolio optimization and uh That's a great book. And a lot of characters in that book actually are

[1:27:30] from MIT. And Ed Thorp, for example, and it's really about I mean, people try to find the holy grail magic formula, but not really to that extent, but finding somebody you know, something other people haven't figured out. But it's very interesting history. You know, big names like you know, Shannon, very successful in other fields. In his later part of his career and life, really devoted

[1:28:00] most of his time studying this problem. You know Shannon, right? So Claude Shannon. He's the he's the father of information theory. Yeah. And has a lot to do with the later, you know, information age, invention of computers, and very successful. And yep. So anyway, so we'll end the class right here. No homework for today, okay? So you just need to Yeah. Okay. All right, thank you.
