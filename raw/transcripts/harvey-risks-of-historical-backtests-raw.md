# Raw capture: The Risks of Historical Backtests

- Channel: Campbell Harvey (https://www.youtube.com/channel/UCH18TQDVBIW8nmnMt0pE--g)
- URL: https://www.youtube.com/watch?v=B05Hs2pAAfE
- Uploaded: 2015-07-22
- Length: 1:12:53
- Retrieved: 2026-12-25
- Method: automatic captions downloaded from YouTube (10225 words), grouped into blocks of about 30 seconds. Each block starts with its timestamp.
- Note: automatic captions contain transcription errors, most often in names and numbers. YouTube creators also re-date video titles, so the upload date above is the date of the content.

## Chapters listed by the uploader

- 00:00 Intro
- 01:44 Theme
- 02:16 Types of Errors
- 20:12 Two Sigma Rule
- 27:06 Nonlinear Effect
- 27:46 SP Capital IQ
- 29:56 Momentum Strategies
- 30:30 Publication Bias
- 31:06 All Trials Net
- 32:23 Expected Return
- 33:32 Multiple Testing Adjustment
- 34:29 Bonferroni Adjustment
- 36:35 Rewriting History
- 37:40 Popular Factors
- 42:04 Outofsample
- 43:55 Lucky Factors
- 45:24 Types 1 and 2
- 51:47 Thought Leader
- 56:48 Asset Managers

## Description written by the uploader

> Prof. Campbell R. Harvey delivers the keynote address at the 18th Annual Portfolio Management Conference, June 10, 2015 in Frankfurt. The address is based on three of his research papers which can be downloaded for free: Evaluating Trading Strategies (http://ssrn.com/abstract=2474755),  Backtesting (http://ssrn.com/abstract=2345489) and Lucky Factors (http://ssrn.com/abstract=2528780).

## Transcript

Everything below this line is the caption text, unedited.

---

[00:14] TOA back testing is Professor kellway Duke University North Carolina is design president the American Finance [Music]

[00:50] [Applause] Association joural gr investment strategy um Professor harway we are very excited that you are here and we are

[01:26] looking forward to your presentation about the risk of the risks of historical back [Applause] test it is great to be here um thank you for that introduction and I guess we're going to continue along a theme uh and the basic theme is is data mining and I'm going to talk about back test but it's not the only

[02:00] I'm going to talk about indeed I didn't see those two questions before they were posed and I would posed them differently because question two had to do with the real track record and the real track record could be by luck also so we need to be careful so I'll focus on on U mainly looking at uh simulated back tests but I will also talk uh about uh real track records how to interpret them so let me start uh by saying that this is

[02:33] actually four papers um that I'm working on these are the links to the papers and a picture of my co-author and I will talk a little bit about each of the papers and they share a common theme so let's start with some terminology that I'm going to use throughout the presentation type one error and type two error this is a type one error where you get a diagnosis that is obviously not a

[03:03] correct diagnosis okay type two eror um kind of the same thing where it's it's uh expost obvious that um we've made a mistake so uh essentially the type one error is you think that there's a finding and it's it's actually false a type two error is that you miss the finding okay this is going to be very important because there's a trade-off between the two and it's especially important in Asset Management so I'm going to deviate from

[03:37] what's in your book uh by adding uh some new material to the presentation so let me uh talk a bit about some recent ideas that I've got in terms of The evolutionary Foundation of overfitting okay so overfitting is basically you fit something that uh um you think is true but it isn't it's just basically by chance it fits the data so let's go way back in time the serengetti

[04:12] and this is a gazelle the gazelle Hears A rustling sound in the grass and its reaction is to take off to use some energy okay cuz that rustling sound in the grass could have been uh danger it turns out that this was a type one error because in this particular case there was no danger it was just wind blowing the grass so the type two error in contrast

[04:48] is where the gazelle decides not to take off uh in the rustling in the grass and obviously um the consequence of the type two error is pretty substantial so you kind of see where I'm going here that the gazel that actually uh were very concerned uh about making a type one error so they're willing to make the type one error and not willing to make the type two error type two

[05:21] error means death so is it possible that this is kind of part of an evolutionary Foundation where we're willing to accept a type 1 error so we think there's a finding but there's no finding so is that possible um okay um what about the famous experiment by BF Skinner uh in 1947 so this is uh kind of experimental uh

[05:51] psychology and uh this is uh a classic experiment where he puts pigeons in a cage and the pigeons see no humans though there's ways to observe them and every 3 hours food is dropped for them to eat that exactly 3 hours and it does not depend upon their behavior it's mechanical so it's not like your dog comes up to you and you can you know and makes a face and then you feed it no

[06:26] this they're in a cage every 3 hours mechanically the food is dry so Skinner noticed something uh extraordinary that before the food was being dropped for one particular pigeon the pigeon would always do the same thing it would turn around every single time and then he noticed another pigeon that before the food was dropped it would do something with his head 1 2 3 before it was

[07:00] dropped so so basically uh what's Happening Here Is by random chance that first pigeon happened to turn around before the first food was dropped and basically made the inference based upon that one experience that there's a relation between turning around and actually getting the food the same thing with the other pigeon the pigeon going like this so again the paper is fascinating

[07:33] because uh it's on the origins of superstition okay that something random happens that you actually draw inference effectively this is overfitting okay in the very basic sense so um what else okay let's go to clous Conrad um so this is not a finance person also he is a person that studies uh schiz Fria and psychosis okay and he wrote a very

[08:03] famous paper on epony and this is the idea that you see a pattern and make incorrect inference so again it's very much related to overfitting we see something in the data and make some inference that's incorrect so I'll give you some popular examples of seeing something this is the famous picture of the Moon and and people actually thought that this was a sculpture by some ancient civilization

[08:36] like on the moon but it's random and it's possible to see something uh that That Is Random and maybe we give the benefit of the doubt because we hadn't been to the moon when this was discovered and and and and that's a real Factor but other examples like this one I'm not sure if you can see it that well but in the cloud is is basically God right so this is just a random occurrence in terms of the

[09:10] cloud but people will read into this uh something else and the most famous example I know uh we could probably poll on it and you're going to guess the most famous example and yes I'm going to show it uh it is Jesus in the toast okay okay so and and this is a very Ser serious one because people will have these it'll it's it's a miracle right uh for Jesus to appear in in the toast for a lot of people and uh of course if I if I Jam enough slices of

[09:46] bread in a toaster it's going to pixelate something like this or or some other familiar um sort of face or or shape okay so this again you're reading something into the data that really isn't there um okay so so apophony is a type one error so you look at some data and make a false Insight in contrast Epiphany is where you look at often uh different types of data and you come up with a

[10:19] revelation uh and that that is a true Insight okay so this is this is important and again let's uh let's go back to the evolutionary Foundation ations we've talked um about animals but we hav't talked about humans that much um there's a book that I highly recommend by Carl San in 1995 it's free on the internet right now and basically he was talking about um some Evol evolutionary foundations also of the same effect so uh his book is called the

[10:53] demon Haunted World and uh basically uh what he talks about is the uh the children's ability to do um facial recognition and how early that actually occurs and what the implications are and this is a very cute baby and basically he's going to argue given that baby is able to smile at the mother and maybe sometimes the father um that that affects the upbringing of that child

[11:30] so we could we could contrast this cute baby with another candidate and and San's idea again is is quite clear you're less willing to devote the time to a kid that doesn't recognize you get a picture of me as a kid also right [Laughter] there and and this one is the the classic right now this is an average effect it doesn't always work okay uh example Ray Delio

[12:06] CEO of Bridgewater I guess he's the exception here um but nevertheless um this is a situation where uh evolutionary Foundation of basically doing a very good job of of looking at a little bit of data and and basically making an inference so so that's what we're faced with now going to switch to finance and this is uh this is a slide from a seminar um at at man AHL so it's

[12:40] a it's a real slide I give them credit for it um and I've seen many different graphs like this but maybe not one as good as this okay this is a a cumulative uh profit on a trading strategy and uh it's basically 15% return 15% volatility sharp ratio of one it's got one year with a very slight negative return rate at the beginning and it's about minus 4% it does very

[13:13] well during the financial crisis it doesn't seem to slow down it's very consistent this looks this looks exactly like the back test that you would put uh Capital to work on but is it Jesus in the toast and it turns out that it is so what I did here is I generated 200 random series not even any real data

[13:47] used no real data I just set a random number generator going with as exactly a zero average return and a 15% volatility so each one of those 200 strategies that were generated are hardwired to have no skill because we're setting the return the expected return equal to zero so what I

[14:17] showed you was the very top the sharp one strategy just picked off the best I guess I could have showed the sharp uh minus one strategy also but you can see on average these strategies have a zero return but just by chance just by chance one of them is going to look really good so this is a challenge that we face it's a basic challenge in investment when you look at a back test how do you know how do you know it's just not a

[14:50] fluke how do you know how many things have been tried and this is just the best one that's picked off so this is a real challenge to deal with and I've got actually a way to deal with that so that's what I want to talk about uh today so I will not just kind of criticize what people have done in the past I've actually got a method to deal with this a new method okay so um it turns out that this idea of having many different tests is not just an issue in

[15:26] finance it's an issue in different fields and uh I talk in some my research I've got a paper that's actually not linked here and it it's about what we can learn in financial economics about the discovery of the higs Boston okay so higs is a great example because the paper the original paper papers were published in 1964 that's the same year as the famous uh Capital asset pricing model was published by Sharp

[15:59] and by 1972 you had a test of Sharp's model 1990 Nobel prizes I handed out but for higs it was a long road because you had to build a giant machine to actually do the testing and it turns out that it's very difficult um to do these tests because there's a lot of things that look like the Hig signature that are purely by chance so when they actually do this research they have a very high hurdle we're used to a hurdle the so-called two

[16:34] Sigma hurdle so something is significant if it's two standard deviations from zero so it's totally different with uh with um with particle physics in that the hurdle is five Sigma so it's very much more substantial so particle physics has dealt with the the issue of multiple testing and also another good example is um genetic research so so here basically people

[17:07] looking for correlations between uh genes and diseases so you can imagine if you got 20,000 genes there's going to be potentially a relation between some genes and disease just by chance there's 20,000 things that are tried I showed you 200 what about 20,000 and it gets even worse because we're talking one gene what about a sequence of

[17:37] genes so you start sequencing then it starts going 20,000 * 19,999 times 19,990 this is a massive number of tests that would be undertaken and again some of the findings will be purely by chance and indeed um the research in genetics It's Not Unusual to do 500,000 combinations of genes which is a

[18:07] fraction of what's available and again for them to declare something significant they use a five Sigma criteria just like what happens in particle physics okay so other areas of science have kind of figured this out but Finance has been very slow okay so let's switch to uh finance and um and basically what I'd like to do is

[18:37] to talk about significance talk about P values okay so the idea of the P value is it's a way to control the type one errors so type 1 error is in my 200 strategies if I put money on that sharp ratio one strategy that would be a type one error okay because that strategy going forward has got a zero expected return maybe you might get lucky out of sample and and do well for a year or two but in the long term it is a strategy with no skill it's

[19:12] a type one error and usually what you like to do is to control that error rate to be uh 5% or less or so-called 95% confidence that's what we would like so we're always looking for the P value or probability value to be 5% or less okay and then we would something significant so essentially it means that we've got 95% confidence and we've got a fairly low probability that we're making this type one air of allocating to a strategy uh or an investment that is uh basically

[19:47] an unskilled uh or false uh investment okay so that's the probability but and this is a a really big butt people in the past have not in financial economics literature uh allowed for this idea multiple tests okay so the two Sigma rule that generates the 5% is only appropriate if there's a

[20:17] single test so you've got something that you want to explain or forecast and you pick a variable you do that test it's a onot test so think of you've got some variable y that you're interested in forecasting you choose an X you do it and and you're done and the two Sigma rule is fine for a 5% um kind of P value or tolerance for a type 1 err as soon as you start trying

[20:49] different variables then you've got a big problem and this table shows that if we try to 20 things then there's a 64% chance that we will get something that is to Sigma 64% chance so essentially just by fluke something is going to look significant by the standard way that we think about it but it's not so you try 20 things one will have that two Sigma but it but it's

[21:24] but it's false okay so this is a real ch because we know um what happens in data mining so in data mining you're looking at potentially thousands or millions of variables trying to find a pattern okay so what this is saying is that you can be very misled if you use the standard ways that we think about doing uh statistics um I also highlight uh 26 and uh let me um

[21:59] let me explain that one in a minute first let me go back to 20 so I I note uh XKCD jelly beans and acne it's kind of a strange notation I should explain it um if you don't know XK CD uh go to the internet and and look it up it is a cartoon but it's a cartoon for us okay it is a cartoon for people that um know a little bit about uh quantitative

[22:29] stuff and the cartoon that I'm going to talk about is called significance so the idea is that somebody says well oh I hear the jelly beans cause acne and then the next frame is scientists go do an experiment so they do the experiment you can imagine what it looks like you've got a group that takes jelly beans you've got a control group that doesn't do the jelly beans it's called a random

[23:01] randomized control trial and then you look at the difference you count the acne essentially so they do it and it turns out that there's no significant difference so the P value is above 5% and that's the third frame so okay we dispose with this but then the fourth frame says oh well it's not just the Jelly Bean it's the color of the jelly being and then they're 20 frames where

[23:32] basically they go do 20 experiments the same thing but with different colors so a group gets red jelly beans and another group gets no jelly beans and they find well this not not significant not significant so keep on going down the list until the very last one is the Green Jelly Bean and the Green Jelly Bean they find that there's a significant relation okay so in the last frame is the classic it's the newspaper headline

[24:06] that says scientists find link between green jelly beans and acne and that's how a lot of science operates especially in pharmaceutical okay so so again there's a 64% chance that we're going to find by fluke a relationship in that particular example again let me go back to 26 why 26 well there's a paper floating around uh in the United States that basically makes the argument that stocks that have a ticker symbol or

[24:42] a company name that begins with the letter A outperform it's the same thing it's the same thing so it again there's a 74% chance that there's going to be a fluke finding just like that you can this could be ridiculous right we could not do the first letter we could do the second letter and we will find and who knows what that letter is maybe it's uh P just by random

[25:14] chance that sort of grouping uh could have perform in the past history going forward it's destined to fail okay so so again it gets ridiculous once we go um to 50 tests where's 92% chance of finding something purely by fluke okay um let's get on to um to factors and maybe we can call these alt betas if you want or investment strategies if you want and these are

[25:50] some examples from the academic literature um this is a recent paper by uh Nobel Lau at F and and French proposing a five Factor model um indeed I saw this paper presented early and interrupted F in the presentation and I said to him well what about the other five Factor model and he said what do you mean I said well the one you published in 1993 that had two additional factors from his famous three Factor

[26:25] model and he says oh I forgot about that I don't know how we forget about it it it's a famous paper so I he said well maybe it's seven okay so 3 + 2 + 2 uh is 7 so five factors could be 15 this is another recent paper and again we're trying to explain why some stocks outperform and other stocks um underperform msci 82 msci bar

[26:58] uh indeed some of these I'm a little suspicious of like uh I highlight the cube of size so I'm all for nonlinearity um and nonlinear effect usually it it works like this you put the level in you put the square in you put the cube in and you keep on going this is the cube without the square so I'm suspicious that this and and I don't know what the economic story is behind this Factor some suspicious so

[27:31] again when you've got so many factors some of these are going to look good purely by chance um this is 82 but this is not the worst this is this is um S&P Capital IQ and I just lifted some stuff from their website actually it's interesting because their website in one part of the website they talk about 400 factors um in another part they've got 450 and I think they're over 500 now 500

[28:03] separate ways that you can outperform the market indeed at some point you get the number of factors equaling the number of Securities out there you've got a real problem just by construction uh you're going to outperform so again outperform historically going forward is a different story indeed it says here access to 450 quantitative stock selection signals spanning seminal academic

[28:33] literature actually it it kind of implies there's 450 seminal papers in finance and no I don't think so maybe there's five of them and the one that I'm thinking of would be the capital asset pricing model for Factor number one okay so I think that this is uh not where we want to go and people that uh invest in these types of factors are going to be disappointed okay um so so basically what am I going to do U what I do in in one of my papers

[29:04] is to provide a way to relook at the history of Discovery in finance and make adjustments for these multiple tests that have gone on to allow for the fact that some of these will show up as significant just by random chance but I couldn't just go to the statistic literature and lift a technique because there's a few things that are very important in what we do in finance that are different than what's been studied in statistics number one is

[29:41] um the correlation amongst tests so it is a lot different if I look at 100 different momentum strategies than 100 independent types of strategies okay the momentum strategies are all going to be correlated indeed in in just as a thought experiment if they're perfectly correlated it's just one test okay so my technique allows for uh the researcher to input the level of correlation of the strategies and

[30:16] make an adjustment based upon that level of uh correlation the other thing I mentioned here is the so-called publication bias and what that means is many papers have been published showing that a factor supposedly works but we don't observe all of the research that didn't work it never made it to publication and that could be hundreds or could be thousands of ideas okay and and the way to count is

[30:49] the total number of tests the total number of tests is way higher than the actual published number of [Music] test okay this is an issue today in the pharmaceutical research so if you follow what's happening there um there is uh an organization called all trials. net and what they are pushing for is the

[31:21] publication of all randomized clinical trials BAS basically what happens is that the pharmaceutical company will do these trials if they don't work out they won't release them to the public when something does work out that's a different story it's released to the public and you can see where I'm going here you had 20 trials 19 of them fail and the 20th actually works then how do we interpret that data

[31:55] the pharmaceutical firms are very negative on this and basically making excuses like oh we lost um we lost the records of these trials which is ridiculous so it's to know the history of all the tests and um it provides a particular Challenge and what my research actually does is I propose a way to infer the total number of tests from what we actually discover I'm not going to go into that but um but it is in one of my papers

[32:28] okay so um one of my papers is called dot dot dot and the cross-section of expected returns and this is a play on the title of many papers so there are over a 100 papers with this exactly in the title so it'll be factor and the cross-section of expected returns indeed when I was editor of the Journal of Finance I was actually this is the motivation for my research I was struck by the number of papers with the same title effectively so again none of them

[33:02] controlled for multiple testing so this is what it looks like in terms of the number of factors that have been proposed starting um in 1964 with the uh famous Capital asset pricing model all the way to today and um what I'm showing is the cumulative um number of factors on the right and the actual production per year um on on the left and you can see that this is an industry in itself basically Factor

[33:34] Mining and and basically what I'm going to do is to propose a way to uh to take all of the tests into account and redo the significance level for all of these tests and for tests going forward okay so uh I'm going to use a multiple testing adjustment in my paper I actually go through three different methods going to pitch only one of them today and it's the uh the easiest to actually explain so this is the idea of um of a bon Ferron test so again with a

[34:11] single test we look for a 5% significance or two Sigma type of test so if we did the test and found that the factor had a P value of 05 then we would declare that significant in a single test so the bonferoni adjustment is really easy to do so if I tell you this is not a single test that I actually tried five different

[34:44] things then I take the P value that I observe 05 multiply by five and I get 0.25 which means essentially there's a 25% chance that the finding is by fluke and I would declare it insignificant so all you do is multiply the observe P value by the number of tests and you're done and that's the Bon feroni uh test so so think of the xkcd

[35:14] jelly beans uh example suppose it was the case that for the green jelly beans test when they looked at the difference they got a P value of 0.4 okay now we know that 20 tests have been conducted so multiply 04 by 20 you get 8 that is hardly significant okay so so you would declare using this adjustment you would declare

[35:49] that the Green Jelly Bean and uh the acne were uncorrelated okay so this is a very simple way uh to make an adjust and again if a lot of tests are but a lot of tests are happening you're going to need a very low P value to clear the Hurd so if you believe 5% is what you want then um if the if they're 10 tests that P value is got to be0 5% 5% time 10 is 5% okay so essentially what this does is

[36:25] it makes the hurdle more ringent which is exactly what we want to do in terms of multiple testing uh adjustments okay so this is um a graph for my paper um and uh other people have called it rewriting history and basically what I do in this graph is that I look at the factor production which I've already showed you that's below uh in that um that thick green line and then I extrapolate the factor production going

[36:58] forward the the line going across at two is basically the two Sigma rule okay that's the old rule that we used to use anything above two is significant and what I've done with these other lines the blue one is the Bon foroni adjustment so here what I'm doing through time is making adjustments for the number of tests that have actually occurred okay so and you can see that we jump

[37:29] above two immediately and I've highlighted some factors some uh popular factors that appear above or below this hurdle and for example um the famous F fren free Factor paper appears in 1992 and HML is a value SMB is size size was declared significant in 1992 but if you would use this correct statistics it

[38:00] would have been declared insignificant in 1992 so there's some famous factors that are insignificant by this uh analysis and some of them you recognize like momentum that are well above the line okay so so basically instead of using this two I'm using a hurdle that is elevated okay and when you do this the the conclusion of my paper is that I actually look at

[38:31] 316 factors that have been published we conclude that over half of them are insignificant over half of them so uh also by the way some of them I proposed okay so my colleagues this is not just an attack on my colleagues it's also an attack on my own research in the past okay so um that's important okay so so what I do as I said I allow for correlation uh

[39:03] Missing tests Al together and we actually um provide a technique let me go through uh a few uh additional ideas before I I get into the questions um and one of the ideas here is a sharp ratio adjustment the sharp ratio is directly linked to this uh this two uh Sigma idea okay so there's a relationship between the sharp ratio and uh and significance and uh what a lot of people

[39:36] do they see a back test and then they haircut the back test by 50% saying well we think the data's been overfit so let's do 50% haircut well it turns out that that is a very crude adjustment almost always incorrect so so basically what we should do is the following You observe it sharp ratio transform that sharp ratio it's very easy to do into a P value and suppose we observe a sharp ratio is pretty high the P value is 01 which looks pretty good then what you

[40:11] can do is figure out the number of tests that were actually executed to get that strategy with the sharp ratio that's high so suppose 10 things were tried so we would adjust the P value from 01 to 0.1 and then reverse engineer the sharp ratio and when you do that the sharp ratio is haircut and it's haircut by the number of tests so this is what it looks like and uh for my three different methods and notice that this is the 50%

[40:48] haircut and this is my proposed way of hair cutting and basically as you have a very high sharp ratio the haircut is small but when the hair when the sharp ratio decreases when it gets smaller the haircut gets severe and it could be 100% haircut so the sharp ratio goes to zero okay so this is a very simple way um to adjust sharp ratios and to get out of this mode of very crude uh statistics where we just cut them in half that's

[41:18] not what you should do that's a mistake okay and I've got a program that's available on the internet for free takes the sample size into account uh um any autocorrelation in the strategy Returns the number of tests you need to you need to input that so that's your judgment uh the number of tests and the correlation and it delivers um a haircut uh sharp ratio so again it's available on my website and the link is in my my research uh paper okay I've got uh just

[41:49] a few more things to say uh one is uh I get this question all the time what about out of sample as an alternative to what you're doing and a sample is is great but um as editor of the Journal of Finance I get a paper and it proposes a factor it looks significant and what do I say to the authors said well this looks interesting resubmit your paper in 10 years to see if it actually works I can't do that and it's also in

[42:20] Investment Management you're faced with the strategy and it's not clear you want to wait because maybe it's true and somebody else is going to do the same thing by the time you actually have got your out of sample uh it's too late and if you think that you can do the out of sample with the historical data it's a challenge it's a real challenge because you know the data you know what's happened you you know there was a global financial crisis so you need to be very careful um and indeed there's other issues like people split

[42:55] the data 50/50 so one part for the in Sample one part for the other sample but if you're using a small amount of data like 50% then you might miss some things because you don't have enough data well then you can say well let's use 90% of the data fit the model then use 10% for the other sample well in the 90% you're not going to miss anything but you're not going to validate stuff with only 10% of the data so again the ins sample out of

[43:25] sample is very complic at and um there's a number of hurdles to actually using it indeed I've seen something that is just awful where somebody will try a strategy in Sample and then try it out of sample it fails then they go back and tweak the strategy in Sample out of sample it fails tweak the strategy in Sample out of sample it finally works that's not out of sample that's just pure overfitting in data mining okay um I've got a recent paper

[43:58] called lucky factors and let me give the intuition in the original graph I showed you this one right here that if we use the Bon foroni adjustment we would say none of these strategies is true so we do the right thing none of them but what if you group the best strategies here together and form a portfolio that's a different story so these are independent there's no correlation in

[44:30] these strategies you put them together the best strategy here has got um uh it's almost three sigma from zero and when you put it together with um the next four it goes to 4.5 okay so this is a real issue and what my paper does is it provides a way to actually um select a group of true Str strategies okay so instead just looking on one at a time it actually looks at the contribution of the

[45:03] strategies to a portfolio and allows for um overfitting all of this stuff it's really simple method and uh again it's in a paper called um lucky factors and the idea of the paper the title is that some of these factors that are discovered are just by luck a fluke okay the um the last thing um that I'll mention is uh this idea between um type one and and type two errors for a manager and let me just pitch the idea

[45:37] very quickly so you've got a portfolio strategies you're looking at a back test for a new strategy and it looks pretty good you add it to your portfolio and it turns out that it was a false strategy so it didn't deliver anything maybe deliver negative return or zero return that's a type one error there's another type of error where you've got to again you start portfolio strategies thinking of adding a new one do your research and is

[46:09] that the margin in terms of the back test and you decide not to invest in that strategy and it turns out expost if you had invested that that would have been profitable that's a type two error so the idea of my research is we can actually do a psychometric survey on this and give scenarios what is the biggest mistake so maybe have two choices A and B a um you thought the strategy was going to deliver 10% per

[46:42] year it delivered zero and B um and and with a you actually made the investment and B you don't make the investment you thought it was zero and it would have delivered 10 % which is the biggest mistake okay everybody would choose a because that's what you actually invested in but then you change the question so we keep a as it is but change B to you thought it was going to

[47:13] be zero but delivers 25% and at some point people switch over that point of switch over is exactly the tradeoff between type 1 and type two it's something different that we haven't really thought about in finan like usually we think about a person's risk aversion in forming a portfolio this is a different type of uh of psychometric um attribute that is important it's your tolerance for either making a mistake or missing something

[47:47] that's true that could be the next big thing so I think it's very uh interesting to try to measure that um Okay so so let me uh conclude uh my research is about a mistake that people make in financial economics it's a basic mistake of ignoring the fact that we're trying many different things however there's other mistakes that are made there are many choices um and back test overfitting is only one of them so um the there's so many choices that could

[48:23] be made in research you decide to start your sample at a certain point in time you decide to exclude certain events I seen research that excludes the global financial crisis so well that's an outlier no you you have to include it okay so choices of data choices of standardization uh trimming and filtering the data all these are choices all these are choices that are in the

[48:54] same category as the over fitting um and the back testing that I've already described okay it leads to incorrect inference um this is from the American statistical Association and they explicitly warn about uh multiple testing so let me just um read the last sentence here so or the last two selecting one significant result from a multiplicity of parallel tests poses a grave risk of an incorrect conclusion failure to disclose the full

[49:30] extent of tests and their results in such a case would be highly misleading so this is part of their ethics that's not how we operate in finance it's routine not to show all the tests and as a result often what we have is misleading I hope that I will uh establish guidelines for academic Finance along these lines um that were proposed by the American statistical Association I can do only so much in terms of my uh academic work a lot of

[50:05] what's Happening Here is coming from the practitioner side is and and there's rampant overfitting going on and just the explosion of all these smart uh beta products is an example of a situation where um essentially many people will be disappointed because will be investing in something that they think is true but it's basically um a fluke so so let me uh conclude by saying that the two Sigma rule is is

[50:41] dead okay we just can't use that it's one test and everybody knows that there are many tests going on we just can't use that anymore um and and I think that what's important is to develop protocols I've got another paper that's not quite Rewritten uh written yet but it has to do with developing a protocol where you actually go and ask the investment manager a series of questions and you can infer from that what their their procedures are to minimize the overfitting and I think that's really

[51:14] what we want um again the inference my paper looks at academic studies that are published the uh the research that practitioners do is not published for a good reason okay so but I do think that is fair to conclude that the sort of insights that um that I uncover in the academic research applies to practitioner research also so I do make the statement that over half of the product that's sold to investors is likely

[51:46] false okay and that that's pretty serious um so finally I will say that uh the thought leader um in this area is is in medical science so 10 years ago there's a famous paper published in medical science that declared that half of the findings published in medical journals were false my finding is identical half of the findings in finance are false and you might think that oh um that's really serious in

[52:20] medicine it's a matter life and death and actually I've got a different opinion I'm willing to tolerate at a high type 1 error rate in medicine because we don't want to miss the the cure for cancer in finance I do not have a tolerance for a 50% error rate so we need to do things differently and I've advocated as one thing to move immediately from two Sigma to three if it's below three for get it and I'm trying to get the balance back in place

[52:55] and and at least allow uh for some of these uh statistical biases to be corrected and that is it uh I'll take some questions [Applause] now thank you very much for your excellent presentation Professor hoe so has anybody of you question hello Mr kle thanks for that uh excellent

[53:30] presentation I'd be very interested uh in two points one is you mentioned uh the number of factors you tested but for each factor there is like a million of U types to implement them like for example you choose just the top 10% the top uh 20 or whatsoever or quarterly rebalancing take relative uh or absolute uh rankings and so on so forth how do you deal with this would that just

[54:03] increase the number of of tests in a linear way or do you take some correlations there and the second one is uh transaction costs that transaction costs that's uh what I find is the biggest problem of all back tests and you just or in fact it was a short short time perod but that's the biggest problem how do you cope with this sure okay so um on the first point it's not linear uh because of the correlation so you can have a set of factors that are

[54:38] fairly independent and actually it's really interesting with the S&P Capital IQ factors I looked at the average crosscorrelations of all those factors and I thought it was going to be like 6 It was. 2 so those factors are relatively uncorrelated but you're correct that their momentum factors one momentum factor and there's a hundred or thousand different ways that you can actually do that but the key is you don't add 100 or th to the 400 because all of those are highly correlated so what my paper does is it allows you to

[55:12] to play with the correlation to allow for that correlation and and the hurdle increase is not linear as a result so definitely take that into account uh transactions costs this is something that uh is I've heard many times and it's important for me also we published these articles in academic Finance with no transactions costs okay so as soon as you put them in it reduces the significance level so that graph of rewriting history probably

[55:43] all those dots need to be um brought down so in contrast the graph that I showed from man AHL that is with transactions cost we don't look at any Factor without taking taking into account a conservative estimate of transactions costs that's just part of the process we would never look at anything uh without transactions costs so it is true the in terms of the practice of management practitioners much better at actually doing that and

[56:13] um it is essential what I'm saying do it after transactions costs but you need to take the multiple testing into account [Applause]

[56:43] no microphone there okay it's working um my question is now that you're um actually criticizing those back tests pretty much what's your suggestion for asset managers to actually be creative and um yeah make up new strategies or or develop new strategies how could you do that then uh so so basically what we

[57:13] need to do for for asset managers there's many things to do and they're actually in my research papers so it means that in order to actually put money on a strategy there has to a higher hurdle for declaring a true strategy so the old hurdles need to be raised uh and that's important that's going to reduce the chance that um that client money is put on something that disappoints the clients indeed uh this is exactly aligned with what asset

[57:48] managers want to do you don't want to go to a client sell a strategy to that client and then it underperforms that's the last thing you want because your reputation damage you don't make any fees all these things uh are important so actually I've been very surprised by the reception in terms of asset manager asset managers at least in in the US where I've interacted with with many of them they've embraced this immediately and basically they have changed their

[58:19] research protocols so that they no longer use a two Sigma hurdle so they're at three or even higher and again what this does is maximize the chance that the client is not going to be disappointed that's good for them um there's also many other things that I've suggested again I've got this paper uh in terms of that explores the the research protocol at firms that are doing quantitative research for example I'll just give you a few examples

[58:51] um a standard question is do you have a repository a record of every single strategy tried yes or no and if they say no red flag second question even if they do you ask what is your failure rate and they should know immediately what the answer is so things like that are really important um and really what we're trying to do again is to give clients uh the actual investors uh something that they can

[59:24] actually believe in a higher chance that what is sold to them actually performs over the longer term uh according to their expectations um a quick question relating I'm not sure if you saw the earlier talk by Professor Schmid H about neural networks and artificial intelligence so if we now move from human research into machines doing it and this is endless tests we're not talking about Millions this is going to

[59:54] be endless in terms of increasing computing power what what would be your opinion on that in terms of statistical significance practical relevance and application INF Finance yes so it is very important um what's happening in machine learning and there's many different ways to actually do machine learning there's six popular ways um and it is just a classic situation where if you do not uh essentially correct for all of the things that you're looking

[1:00:25] for are then you overfit the data okay so built into those techniques and the ones I'm most familiar with are are basian types of techniques um and uh KNN types of techniques built into that is a way to minimize the chance of actually uh just overfitting the data if you don't do that then it it just doesn't mean anything it's not going to be predictive that said I think that the best sort of applications of of machine learning are probably not the

[1:00:57] applications that that we would think um in finance like if you give like stock returns to these algorithms they're just so noisy that you're not going to find that much there it's better to operate on uh machine learning to develop measures of sentiment and and and things like that rather than just applying it to to the actual returns uh you know nevertheless this is all related to my research because it's so easy it's so easy to do many different tests today in

[1:01:30] the past I had this exchange with um with Jee F where he said I don't think your paper's right because data mining has been going on forever and basically what he was saying was I was doing data mining in the gene Farm in the 1970s right I'm doing it today so why should we treat it differently because notice the hurdle goes up through time and and basically it was way different in 1970s shooting power was limited uh the data was limited and you had to go after the low hanging fruit the things you really had

[1:02:03] high priors were going to actually work whereas today you can have almost no model you just give it um you to the computer and and let it uh let it actually um figure out what what's there so so I think that uh it is an issue but the machine learning definitely takes into account U multiple tests by construction for all all techniques there's one question from the audience would it help to repeat the tests with subsamples of the original

[1:02:33] test population and look for stability of the results yes so um again you need to have them you need to have a metric uh in terms of how to evaluate a strategy so I look at many different things and I mainly talked about let's say a sharp ratio that's one metric uh there's another another metric where you might look at draw down uh that metric is somewhat problematic but it only looks at a bit of the data um you might look

[1:03:05] at consistency within the sample um you there's many different things that you could actually look at uh you might look at recent performance versus historical performance but uh this basic idea of looking at subsamples one problem is that when you look at these smaller samples it might not work just by chance because the sample is small and who knows what actually happens this is kind of a method of cross validation it is important there is another uh paper that

[1:03:35] I recommend by Lopez depra that uh develops using a technique like this um a measure of back test overfitting uh and it's very elegant so there's a number of people working in this area this is important uh I I said in Sample out of sample is problematic but you should do it anyways and the way that we do it at manl is that uh if an idea is approved so before looking at the data if the idea is approved then we give the

[1:04:09] researcher a random partition of the data so it's not like the first half and the second half it's randomly selected put together the researcher does the work we look at the uh the output have a seminar and discuss whether to take it out of sample and then the other sample the researcher has given um the missing partitions and that's the other sample and we would also look at the most recent performance so there's different ways to do this you need to have what I call a decision theoretic protocol for evaluating any

[1:04:44] investment you need to sit down and figure out what's important how much weight actually put on each of the dimensions that you consider important the key thing the key thing is repeatability that's the most important thing all of what I'm talking about is a method to maximize the chance of repeatability repeatability being you see something within your sample and

[1:05:14] then that applies uh to the other sample okay again I said at the beginning that my test was focused on back testing this is also uh this also applies to real track records the real track record can be just by chance it will occur that a manager can outperform year after year after year purely by chance it's easy to demonstrate that okay so this type of critique also

[1:05:49] applies to Real Track just because you've got a real track record uh that that is better than a back test but again it is problematic because it could be due to chance and and let me also say that this is a classic mistake investors make that you invest in the manager you look at the track record you're satisfied with it and then all a sudden there's a couple years of underperformance you fire the manager okay it's also possible it's also possible that a good skilled manager suffers some bad luck

[1:06:26] so the minimum you should do if you are comfortable with the track record of that manager take that track record and basically um look at all of the possible permutations of that record so what we do is kind of randomly reconstruct alternative histories with that track record and you take this alternative history and figure out what the draw down is the maximum draw down in 2

[1:06:57] years and then do another alternative history and figure out what the maximum draw down is and just keep on doing that do it a thousand times so a thousand times you rerun the history with the actual track record that you were um actually comfortable with and then you can get the distribution of all of the maximum draw Downs then what you do is you look at what's happened and see where it is in the distribution of all possible histories if it's never occurred in any of those histories that manager should

[1:07:29] be fired but what you're going to find is oh gee this is actually pretty common like 30% of the time I see something like this so there's a so you need to understand the track record in a different way and again what we're controlling for here is is chance so it it's unfortunate sometimes what happens is investors will drop that manager and you know what happens the next year manager is great okay so you need to be careful on

[1:08:00] both sides so it's not just um that a a manager looks good because of luck a good manager can look bad because of bad luck you need to control both sides so well I'm not sure whether I can really share all of your concerns and critics uh especially when it comes to you know back testing from from Quant managers and so on most Quant managers that I'm aware of use factors that have been discovered 20 30 40 years ago and

[1:08:37] it proved to be that these factors you know once to apply them continue to be significant and if you have the five or 10 factors that have been all around in the industry and what we find out if you try to find the 11th or the 12th factor that add value to your forecast it gets very very very difficult so um I think there is some value in back test once you use things that have been around for many years I think so that that's I think that's a very important Point uh

[1:09:07] when when you judge you know back tests so I totally agree with you so that graph I showed you um half of the factors would be declared true so and you see the ones that are very significant those have worked fine um uh in in out of sample so I guess what I'm talking about there's a lot of factors 316 and these factors are being produced new ones every year those new ones uh

[1:09:39] there's a high chance that they're not true so so so I think I agree with you that if you've got something that's been proposed and actually it's very interesting the F paper um he proposed the value Factor two right his new paper has got two factors that kind of split the value into two components and he argues that these two are better than the old value factor and and the statistics just don't support it because the old value factor it's got this large

[1:10:14] out of sample track record and it's easy to find something using all of the data that does a little bit better is that little bit better going to be sustained out of sample probably not probably not yeah it's interesting paper nevertheless um and I don't mean to pick on him he's actually my dissertation adviser so uh I don't mean to pick on him at all but but I guess I am um but uh but I think we agree on this that if you've got

[1:10:45] something that has got this long track record that has survived uh there's a another academic paper that's very interesting that has a different approach than mine where it looks at what happens to Performance of of uh factors after they're published and and uh it's really interesting because I think they have about 80 factors that they look at and the degradation in performance from what was promised to what actually happens is about 30% so I looked at that and said well

[1:11:17] that's actually not bad only 30% degradation and then when you read the paper you notice they start with 80 but the degradation is only for 60 so I said what about the other 20 or yeah so you said 80 you investigate but this degradation of performance only for 60 well they said well they couldn't even replicate the insample result for those 20 so those 20s were zero and if you put it all together with the 80 it's over 50%

[1:11:50] degradation okay so uh so again even even uh if it works uh in Sample um there's going to be degradation in medical science this is called the Winner's curse let me explain it to you you have a finding in medicine you publish the paper now all of a sudden people get excited there's people trying to replicate your finding there's two possibilities number one in the replication the effect is

[1:12:22] smaller and number two in application the effect goes away it was a fluke and the paper's got to be retracted so the first one to publish is basically taking some of this luck into account um you publish basically the finding with the the highest so there will be degradation Professor Jai thank you very much it was excellent thank you okay thank you [Applause]
