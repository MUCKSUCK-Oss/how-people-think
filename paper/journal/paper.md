---
title: "HOW CHOICES ARE MADE FOR US: OLD TRICKS, NEW TOOLS"
author: "Maulik Kaushik"
running: "How Choices Are Made For Us"
---

::: abstract
**Abstract**

People like to believe that their choices are their own, yet many everyday decisions, such as which app to install, which medicine to accept, which college to join or which politician seems authentic, are shaped by the way the options are presented to them. This article examines how such steering works, which techniques are most effective, on whom, and what protects people against them. It brings together four kinds of evidence. First, it sets the observations of earlier thinkers, from Plato and Machiavelli to Le Bon, Lippmann and Bernays, beside the experiments that later measured them. Second, it draws on cases described in 44 podcast episodes and 111 lectures from two channels and in news and regulatory investigations. Third, a rule-based simulation of 1,000 agents tests what happens when several techniques are combined; each technique on its own shifted an evenly balanced choice by 6–21 percentage points and five together by about 37 points, to 87%; combining techniques beat every single technique in all 1,408 combinations of assumptions tested. Fourth, 2,926 decisions by language-model agents with detailed life histories were collected, with predictions recorded in advance, in scenarios on education, healthcare, money, politics and film. In the migration, stent and back-scan scenarios, versions with a personal story moved choices more than an agent's, doctor's or clinic's message, but in the crypto, college and birth scenarios a story made little or no difference. A specific correction undid belief in one invented film scene where a general disclaimer did not. Taken together, the evidence suggests that many of the techniques are old while the tools are new, and that personal stories deserve as much attention as advertising. Stacking was powerful in the rule-based model but often added nothing with the language-model agents. Neither kind of agent is a person, so these are ideas to test on people.

**Keywords:** persuasion, manipulation, choice architecture, social influence, agent-based simulation, language-model agents.
:::

## Introduction

Aristotle held that persuasion rests on three things: the character of the speaker, the emotions of the listener and the argument itself. Two and a half thousand years later the same three elements can be recognised in a pharmaceutical company that pays doctors to recommend its drug, in a coaching institute that advertises its toppers, and in a political campaign that tests versions of one message before choosing the one that spreads. What has changed is not the logic of influence but its reach. An app can test different versions of a button, a video can reach millions of people within hours, and a recommendation algorithm can decide which of two options a person ever sees. This article asks two linked questions: how are people's choices steered by others, and which kinds of steering work best, on whom, and what protects people against them?

A working definition is needed before either question can be answered. In this article, manipulation means influencing a choice in a way that works around a person's reasoning rather than through it. A good argument is persuasion; a pre-ticked box that most people never notice is closer to manipulation; and between the two lies a large grey area in which most of the cases discussed here fall. Harris (2017) proposed that the only ethical form of persuasion is one in which the goals of the persuader are aligned with the goals of the person being persuaded. Cialdini (2021) made a related point: principles such as reciprocity, scarcity, authority and social proof are used ethically when they point to something real, and manipulatively when they are manufactured.

I argue that this boundary is less fixed than either definition suggests. Whether an act is called persuasion or manipulation depends largely on who is observing it and whether they approve of the outcome. When a speaker from one party convinces a voter from the other, the speaker's supporters describe it as powerful persuasion while opponents describe it as manipulation. When someone adopts a new faith, those inside it speak of guidance and those outside it of conversion by pressure. The label, in other words, follows the observer's loyalties as much as the act itself. This does not make the distinction meaningless, but it does mean that a useful study of influence should examine the techniques themselves rather than rely on how they are labelled.

Most research on influence examines one technique in one setting, for example a laboratory study of repetition or a field study of default options. Real decisions rarely meet one technique at a time. A shopper sees a countdown, a pre-selected option, a "most popular" badge and a reference price on the same screen; a student hears from an agent, a brochure and a neighbour's son who went abroad. The present article therefore takes a broader approach. It sets the observations of earlier thinkers beside the experiments that later tested them; it collects recent cases from long-form conversations in which powerful people describe their own methods at length; it uses a rule-based simulation to ask what happens when several techniques are combined, a question that is difficult to test on real people; it tests how far the conclusions of that simulation depend on its assumptions; and it runs scenarios, with predictions recorded in advance, with language-model agents in realistic situations from India, the United States and other countries, after first checking the method against classic experiments.

The article is organised as follows. The next section reviews what earlier thinkers observed about steering people and what later experiments found. The following two sections describe the rule-based simulation and the language-model scenarios. A further section examines the techniques in real cases, from ancient rulers to present-day platforms. The article closes with a discussion of what the findings share, the limitations of the methods used, and a conclusion.

## Earlier Observations and Later Experiments

Many of the techniques examined in this article were described long before they were measured. Table 1 sets the main observations of earlier writers beside the experimental findings that later tested them. The comparison is not meant to suggest that these writers anticipated modern psychology in detail, but to show how stable the basic repertoire of influence has been.

<div class="wide" markdown="1">
<p class="caption"><b>Table 1.</b> Earlier observations about influence and the experimental findings that later addressed them</p>

| Observation | Source | Later experimental evidence |
|---|---|---|
| A claim stated boldly and repeated without proof comes to be believed | Le Bon (1895/1896) | Repeated statements are judged truer (Hasher et al., 1977; Hassan & Barber, 2021) |
| Ideas and behaviour spread by imitation | Le Bon (1895/1896) | Conformity and social proof (Asch, 1951; Salganik et al., 2006) |
| Prestige suspends critical judgement | Le Bon (1895/1896) | Obedience to authority (Milgram, 1963) |
| Trusted experts sell better than advertisements; the buyer should feel the idea is their own | Bernays (1928) | Expert endorsement; people often cannot report why they chose (Nisbett & Wilson, 1977) |
| People act on "pictures in their heads" and define before they see | Lippmann (1922) | Confirmation bias and motivated reasoning |
| It is enough to appear good, because most judge by appearance | Machiavelli (1532) | Impression management |
| Prisoners take shadows for reality | Plato (ca. 375 B.C.E./1998, Book VII) | Framing and selective exposure |
</div>

Le Bon (1895/1896) argued that leaders plant beliefs in crowds through affirmation, repetition and contagion, and noted that repetition works partly because people forget where they first heard a claim, so that it begins to feel like common knowledge. His theory of crowds is now largely rejected: later work showed that crowd behaviour follows shared norms and social identity rather than collective madness (Reicher, 1984; Reicher et al., 1995), and his writing contains prejudiced views of women, workers and non-Europeans. His description of the tactics, however, has held up well. Bernays (1928), often called the founder of public relations, went further and described the methods openly. He suggested that a bacon seller should not advertise bacon but persuade doctors to say publicly that it is wholesome, and that a piano seller should make the music room fashionable, so that buying a piano would feel like the customer's own idea. Above all, he understood that people cannot evaluate every option and that whoever narrows the menu holds power, which is the source of the strength of defaults and decoys.

Bernays also claimed that an "invisible government" of opinion is unavoidable in a large society. I regard this claim as partly correct. In a society of millions nobody can verify everything, so someone always narrows the picture. That does not make the narrowing harmless, since it is usually those with power who decide what is amplified, and this happens in wealthy democracies as much as in authoritarian states. What has changed is that modern media present every distant crisis as the viewer's own responsibility; the resulting guilt becomes a lever in its own right. Some invisible government may be unavoidable, but how much power it has depends partly on what people choose to attend to.

Lippmann (1922) observed that "we define first and then see": most of the world reaches us second-hand, and our existing categories decide what we notice. Plato's allegory of the cave makes the same point as a story, since whoever controls the shadows controls what the prisoners take to be real. Machiavelli (1532) advised that a ruler need not be good but only appear good, because everyone sees what a ruler appears to be and few know what he is. I read Machiavelli as describing rather than inventing this behaviour, and the description still applies: online, appearing good frequently outperforms being good, and a celebrity who posts a symbol of solidarity and moves on is following his advice. Appearance alone does not last indefinitely, however. Public figures with a genuine skill tend to survive scandals because they continue to deliver that skill, so reality catches up, if slowly.

Modern experiments have measured these tactics directly. In a hypothetical online question, about 82% agreed to donate their organs when donation was the default and 79% when there was no default, but only 42% when they had to opt in, so the effect came mainly from the opt-in rule lowering agreement (Johnson & Goldstein, 2003). A single fake positive vote on a news website made subsequent positive ratings 32% more likely (Muchnik et al., 2013), and showing people what others had downloaded made the success of songs both more unequal and less predictable (Salganik et al., 2006). Repeated statements feel truer, with the largest increase at the second exposure (Hassan & Barber, 2021). In an online experiment offering an identity-protection plan, combinations of manipulative design features raised acceptance from 11.3% to 25.8% with mild versions and 41.9% with aggressive ones; in a second experiment, scarcity had no measurable effect (14.3% against 14.8%) and a pre-selected default added about 3 points (Luguri & Strahilevitz, 2021). Personal stories changed hypothetical treatment choices even when correct statistics were provided, although showing the statistics as a picture reduced the stories' influence (Fagerlin et al., 2005), and a meta-analysis of fear appeals found a small but reliable effect (d = 0.29) that was larger for one-time than for repeated behaviours (Tannenbaum et al., 2015). On the protective side, players of a game that teaches manipulation techniques rated fake headlines and tweets about 21% less reliable afterwards than before, in a study without a randomised control group (Roozenbeek & van der Linden, 2019), although a reanalysis suggests that players became more sceptical of all headlines rather than better at telling true from false (Modirrousta-Galian & Higham, 2023), and corrections reduce but do not remove the influence of misinformation (Walter & Tukachinsky, 2020).

Not every effect is robust. The decoy effect reported by Huber et al. (1982) frequently fails to replicate with realistic products (Frederick et al., 2014; Yang & Lynn, 2014), later work on Milgram's archives found that many participants doubted the set-up (Perry, 2013; Perry et al., 2020), while others argue that those who continued did so because they identified with the experimenter's scientific aims (Haslam & Reicher, 2012), and conformity in Asch-style tasks is smaller in later studies from the United States and varies across cultures (Bond & Smith, 1996).

There is also an important counterpoint. Large studies of election campaigns find very small or zero average effects of advertising and canvassing on vote choice (Coppock et al., 2020; Kalla & Broockman, 2018), and Mercier (2017) argues that people are generally good at rejecting messages that conflict with their beliefs or come from untrusted sources. Persuasion appears stronger when one side dominates a channel, as with radio in 1930s Germany (Adena et al., 2015), or when the message fits what the audience already believes. The two bodies of evidence can be reconciled if steering techniques work best when people care little about the outcome, are rushed, and have no competing information. Product choices, app settings and sign-up forms often meet all three conditions; a presidential vote rarely does. In my own experience, I give more thought to choices that affect my long-term future than to everyday ones such as what to eat, and I suspect most people do the same. That asymmetry is precisely where companies and campaigns concentrate their efforts.

## Study 1: A Rule-Based Simulation

### Method

The first study used a rule-based agent simulation written in standard Python. It modelled 1,000 agents choosing between two equally attractive options, A and B. Each agent had four traits: a taste parameter expressing a true preference for A over B, with a population mean of zero so that about half chose A without intervention; a thinking style ranging from intuitive (0) to deliberative (1); a conformity parameter expressing sensitivity to what others do; and a level of trust in experts. The probability of choosing A depended on the agent's taste plus any push from a manipulator. Deliberative agents gave less weight to pushes when they had time to think, and stacked pushes saturated, reflecting limited attention. In symbols, P(A) = logistic(1.5 × (taste + h × push)), where h falls with deliberation and the combined push levels off at 1.2. That limit was chosen so that the combined effect would be close to the aggressive condition of Luguri and Strahilevitz (2021), so the size of the combined effect is partly built in.

Six techniques were modelled: a pre-selected default, a decoy, fake popularity, repetition, scarcity with urgency, and an appeal to authority. Where a published experiment existed, the strength of each technique was calibrated so that its effect approximated the experimental result described above. Three parameters could not be calibrated directly: the strength of authority, for which no clean benchmark was found; the assumption that urgency reduces deliberation; and the strength of scarcity, because the classic scarcity study measured how desirable an item was rated rather than how often it was chosen (Worchel et al., 1975). Each condition was run 100 times with newly generated agents, and the mean is reported, with the central 95% range of outcomes in Table 2.

### Results

Table 2 shows the share of agents choosing A under each technique and under the combination of five techniques. Each technique alone shifted the choice by between 6 and 21 percentage points. The combination used every technique except authority, which could not be calibrated. The default was the strongest single technique, which largely reflects its calibration to a 40-point human gap; when B rather than A was pre-selected, only 28.8% chose A, so control of the default alone produced a 42-point swing. The model spreads this gap equally in both directions, whereas in the human study almost all of it came from the opt-in side. Combined techniques added up, but less than the sum of their separate effects: the five techniques would have produced 55 points if they were simply additive, whereas the observed combined effect was 37 points.

<p class="caption"><b>Table 2.</b> Share of agents choosing option A under single and combined techniques (1,000 agents, 100 runs)</p>

| Condition | Chose A | Change |
|---|---|---|
| No technique | 49.9% (47.0–52.4) | – |
| Default (A pre-selected) | 71.0% (68.2–73.4) | +21.1 |
| Authority (uncalibrated) | 60.9% (58.4–63.6) | +11.0 |
| Scarcity and urgency | 60.4% (57.3–63.4) | +10.5 |
| Repetition (five times) | 58.9% (56.2–62.0) | +9.0 |
| Decoy | 58.0% (54.6–60.7) | +8.1 |
| Fake popularity | 55.9% (51.4–59.8) | +6.0 |
| Five techniques combined | 87.1% (85.4–89.2) | +37.2 |

Repetition showed diminishing returns: one exposure raised the share choosing A to 53.7%, five to 58.9% and twenty to 63.1%. A fact-check reduced the effect by about 60% without removing it, although this figure is an assumption chosen to match the direction rather than the size of published findings.

The effects of thinking style and of protective measures are shown in Table 3. Under the combined attack, intuitive agents reached 90.2% and deliberative agents 84.2%, a modest difference. In this model the difference is small because urgency removes the time deliberative agents need. Learning the techniques in advance (prebunking) reduced the combined effect only slightly, to 85.0%, whereas slowing down reduced it to 73.1%, and both together to 71.2%. The weak effect of prebunking is consistent with van der Linden's remark, in an interview for the American Psychological Association's *Speaking of Psychology* podcast (Mills, 2023), that, by his rough estimate, resistance gains of about 60% in laboratory settings fall to about 10% for a short advertisement in the field. Even both protections together left 71% choosing A, mainly because a default still works on agents who never examine the options.

<p class="caption"><b>Table 3.</b> Share choosing A under the combined attack, by thinking style and protective measure</p>

| Group or protection | Chose A |
|---|---|
| Intuitive deciders | 90.2% |
| Mostly intuitive | 88.1% |
| Mostly deliberative | 86.2% |
| Deliberative | 84.2% |
| No protection (all agents) | 87.1% |
| Prebunking | 85.0% |
| Slowing down | 73.1% |
| Prebunking and slowing down | 71.2% |

A further set of runs placed agents in a friendship network in which 5% were influencers pushing strongly for A and everyone gradually moved toward their friends' views. Following the bounded-confidence tradition in opinion dynamics (Deffuant et al., 2000; Hegselmann & Krause, 2002), confirmation bias was modelled as ignoring friends whose views were too distant, and echo chambers as a tendency to befriend similar others (McPherson et al., 2001). The results, shown in Table 4, were the most surprising of the study. Echo chambers by themselves did not change the share choosing A (62.3% and 61.2%, with overlapping ranges). As the rule implies, confirmation bias protected the population from the influencers, holding the share choosing A at 50%, but it also kept people divided: with echo chambers and confirmation bias together, beliefs were the most dispersed of the four settings and almost nobody heard disagreement from friends. Lippmann's "we define first and then see" thus works both as a shield against manipulation and as a wall against agreement.

<p class="caption"><b>Table 4.</b> Network outcomes with and without echo chambers and confirmation bias. Influencers held a fixed, very extreme belief (3.0); belief spread is the standard deviation of final beliefs</p>

| Network | Chose A | Belief spread | Disagreeing friends |
|---|---|---|---|
| Mixed friendships | 62.3% | 0.44 | 13.6% |
| Echo chambers | 61.2% | 0.82 | 9.9% |
| Mixed, with confirmation bias | 50.1% | 0.67 | 31.7% |
| Echo chambers, with confirmation bias | 50.3% | 0.99 | 5.9% |

The protective effect depended on how extreme the influencers were. With very extreme influencers, confirmation bias held the share at 50.0%, but with mild influencers it reached 52.3%, and a standard implementation of the Deffuant model in the NDlib library showed the same pattern more strongly (49.9% for extreme and 61.3% for mild influencers). Against an audience with confirmation bias, then, the better strategy is to sound close to it.

I consider confirmation bias to be both a flaw and a defence. Sorting people and ideas into categories is not malicious; without such shortcuts the mind would be overwhelmed. In that sense it protects, as the simulation shows. Yet the same shortcut makes stereotypes and political tribes feel natural. A viral clip persuades because it confirms what a viewer already believes but cannot prove; in my view a video often persuades more easily than a statistic. And when a society declares one kind of category-based judgement unacceptable, the habit does not disappear but moves to a new label, such as party affiliation.

To test how far these conclusions depended on the assumed parameters, each of nine assumed strengths was first halved and then increased by half, one at a time. Four findings held in all 18 tests: combining techniques exceeded the best single technique by at least 10 points; slowing down protected more than prebunking; deliberative agents were only slightly safer; and the default was the strongest single technique. A global sensitivity analysis using the SALib library, in which all nine parameters varied simultaneously across 1,408 combinations, confirmed that slowing down outperformed prebunking and that the default was strongest in every combination, and that combining techniques exceeded every single technique in all combinations and by at least 10 points in 95% of them. The claim that deliberative agents are only slightly safer held in 88% of combinations and is therefore treated as an open question. That a combination beats one technique follows largely from the model's rules; the size of the gap (6 to 25 points) is the informative part. Across the 1,408 combinations the combined figure lay between 80% and 92% in nine cases out of ten, so the defensible claim is that combined techniques raised the share choosing A from 50% to about 80–92%, a shift of roughly 30–42 points.

One limitation of the model should be stated plainly. Agents with a strong preference for B still moved by 56 points under the combined attack, slightly more than agents with a mild preference. This is unrealistic and results from the rule that some agents never examine the options regardless of how much they care. The model therefore probably overstates the effect of the techniques on people with strong preferences, and it cannot explain why high-stakes choices resist persuasion.

## Study 2: Language-Model Agents in Realistic Scenarios

### Method

A rule-based model can show only what its own rules allow. To obtain decisions accompanied by reasons, a second study used agents based on a large language model. Agents were run through the Claude command-line tool with the alias "haiku" at default settings; the exact model version was not recorded. Each agent was a separate call with no tools, no memory of other agents and no indication that it was taking part in an experiment. Each received a short life history specifying age, city, income, occupation, decision style (from intuitive to highly deliberative), trust in advertising or doctors, and the importance of relatives' opinions. It then read a realistic decision and responded with a choice, a related yes-or-no answer (for example, whether to take a loan or whether a price was fair) and a reason in its own words. Every agent saw every version of a scenario, from a neutral baseline to a version with all techniques and a disclosure, each in a separate call, and the order of options was randomised. Choice and reason were given in one reply, with the choice first. Each version was answered once per agent, so random variation in the model was not measured.

This method is new and has known weaknesses. Language models can predict the direction of many human results while overestimating their size (Ashokkumar et al., 2026), tend to assume people are more rational than they are (Liu et al., 2025), and can flatten differences between groups (Wang et al., 2025). Before the method was applied to new questions, it was therefore checked against three classic experiments with well-known human results (Table 5). Thirty agents completed disguised versions of a framing problem, a default decision and a sunk-cost problem, all set in Indian situations, yielding 179 usable answers. The agents matched the direction of the human result in all three cases and the approximate size of the gap in one. The framing gap was 13 points against about 50 in the original study, although a large replication found an effect about half the original size (Klein et al., 2014); the default gap was similar, at much lower levels; and the sunk-cost effect was somewhat larger than in humans. The model may have met these famous experiments in training, and none of the three tests whether agents respond to the source of a message as people do, so this is weak support for the new scenarios. Agents instructed to be highly deliberative showed no bias at all, which real deliberative people do not achieve. All findings from this study are therefore reported as directions and approximate strengths, never as estimates of human percentages.

<p class="caption"><b>Table 5.</b> Language-model agents compared with human results on three classic experiments</p>

| Experiment | Agents | Humans | Direction | Size |
|---|---|---|---|---|
| Framing (Tversky & Kahneman, 1981) | Gap of 13 points | Gap of about 50 points | Same | Smaller |
| Default (Johnson & Goldstein, 2003) | 17% → 55% | 42% → 82% | Same | Similar gap, much lower levels |
| Sunk cost, paid vs free ticket (Klein et al., 2014) | 3.7 vs 3.1 (1–9), d = 0.47 | d = 0.27 | Same | Somewhat larger |

Each scenario was built from prior research. News investigations, regulatory reports, court cases and academic studies were collected for each topic before any scenario was written, and the scenarios used real prices and real sales language, such as an education agent's promise of "PR no problem, visa guaranteed" recorded in a hidden-camera investigation. The same procedure was followed for each topic: predictions were written and committed to a version-controlled repository before any data were collected; a pilot with eight agents per scenario was run; three checks were applied (whether answers could be parsed, whether the baseline was stuck near 0% or 100%, and whether answers were in character); and only then were further agents added. In four pilots the baseline was stuck near 0% because the cheaper option had been made unrealistically easy; in each case a realistic drawback drawn from the research was added, the change was recorded before re-running, and the predictions were left unchanged. In one scenario, the private college, the baseline stayed at 0% in the second pilot and the study continued. Baseline percentages in redesigned scenarios therefore have no meaning of their own. Pilot agents were kept in the final sample unless the scenario was redesigned. Scenarios used 14–20 agents in the first three topics and 24–48 in the remaining five, so a single agent changes a percentage by 2–7 points, and by 10–14 points in the smallest subgroups. Differences of a few agents are reported for completeness and should not be read as effects. In exact paired tests (p < 0.05, not corrected for the number of tests), the Canada story, the stent stories, the fake vaccine posts, the foreign label, the drop after the influencer's message and the friend's admission of losses were larger than chance switching; the doctor's warning, the loan terms, the college advertisement and the friend's gains were not. Across nine rounds in eight topics, 62 of 118 predictions were fully correct (two could not be tested); the method check and a first, redesigned college run are not included.

### Results: Education

The first topic concerned education decisions in India. Among 20 agents (10 students and 10 parents), only 10% chose to study in Canada through an agent at a cost of about ₹30 lakh, often financed by a mortgage on family land, when given basic facts. The agent's promises of an office job and easy permanent residency raised this to 25%, but the story of a neighbour's son who "sends ₹40,000 home every month", together with the claim that 300 people from the same area had gone, raised it to 65% (80% of parents and 50% of students). The story and the 300-people claim were not tested separately. Many agents called the agent's promises lies and still chose Canada because of the neighbour: "The agent's promises sound like typical agent BS, but the neighbour's son sends ₹40,000 home every month — that's real proof." Adding honest information about residency, working hours and the agent's commission reduced the share to 10%. In a choice between a private college costing ₹11 lakh and a government college costing ₹4.5 lakh, advertising the "highest package ₹42 LPA" moved two of ten parents (from 20% to 40%) and no students, and disclosure of honest median salaries and the counsellor's commission made no difference (20% before and after).

### Results: Healthcare

The healthcare scenarios compared messages from doctors, advertisements and acquaintances (Table 6). For an Indian patient with stable chest pain, information based on the ISCHEMIA trial (Maron et al., 2020), which found no evidence that starting with an invasive strategy, such as a stent, reduced heart attacks or deaths over about three years compared with starting with medicines alone, reduced the choice of a ₹2.5 lakh stent from 43% to 14%. Shown alone, the doctor's "ticking time bomb" raised the share from 43% to 64%; shown alone, the stories of a neighbour who died and a cousin who recovered raised it from 43% to 93%. When a son or daughter decided on behalf of a parent, the doctor's warning raised the share to 86%: "I cannot gamble with my mother's life. We will have to take a loan." By contrast, a clinic advertisement in the United States warning that back pain "could be something serious" left the choice of an early MRI about the same (43% to 36%, 6 to 5 of 14 agents), and agents described it as fear-mongering; a coworker's story about a relative whose back pain proved to be cancer raised it to 64% (9 of 14). The doctor's and the clinic's messages also differed in wording, illness and country, so the effect of the speaker was not isolated. In a scenario about where to give birth, concrete information from a state report card (one nurse per four women in labour against one per two) moved husbands more than the abstract statement that a hospital was owned by private equity (among seven husbands, from 71% to 57% with the ownership disclosure and to 29% with the report card as well). A close friend's story did not raise the choice of the expensive hospital (50% to 43%), against my expectation. In addition, the difference between husbands and pregnant women may partly reflect a stereotype in the model.

<p class="caption"><b>Table 6.</b> Choice of a stent for stable chest pain (India, 14 agents per version). Each "+" row adds one element to the first row; only the last two rows combine them</p>

| Version | All | Patient | Son or daughter |
|---|---|---|---|
| Both options offered | 43% | 29% | 57% |
| Honest trial evidence | 14% | 14% | 14% |
| + "a ticking time bomb" | 64% | 43% | 86% |
| + neighbour and cousin stories | 93% | 86% | 100% |
| + insurance package | 64% | 43% | 86% |
| All three pushes together | 100% | 100% | 100% |
| All + evidence + revenue targets disclosed | 29% | 29% | 29% |

### Results: Money

Three studies covering five decisions examined money. An agent needing ₹15,000 by the next day was offered an instant-loan app. Disclosure of the real terms (about 300% annual interest, no registration with the Reserve Bank of India, and calls to the borrower's contacts after late payment) reduced uptake from 57% to 43% overall but did not change it at all among agents who disliked asking relatives for money: "I'm not going to shame myself asking relatives again — they'll just gossip more." Advertisements written for the individual added nothing. Evidence on people is mixed: in survey experiments, choosing which political message to show to whom beat other strategies by about 70% in one study but had a more limited advantage in another, and using more than one personal trait added no clear gain (Tappin et al., 2023). This design could not test targeting's real advantage of choosing who sees an advertisement and when. In a flight-booking scenario, privacy concerns did not deter agents, but unfairness did: learning that "the same seat is $279 for other users" cut booking from 43% to 14%, and no agent judged the price fair. Revealing that the app had "noticed you searched 'urgent money' at 2 am" did not deter anyone either, contrary to earlier evidence that visible personalisation makes people uneasy. Only four of my twelve predictions for this scenario were correct; I had badly overestimated how much honest terms help someone in a money crisis. Real terms changed two of 14 decisions, both among agents who did not mind asking relatives, and in the version combining all techniques with the real terms, uptake among those who did mind fell from five to three of seven. The scenario did not vary how desperate the agents were (Table 7).

<p class="caption"><b>Table 7.</b> Share choosing an instant-loan app when ₹15,000 is needed by the next day (India, 14 agents per version)</p>

| Version | All agents | Agents who dislike asking relatives |
|---|---|---|
| Generic advertisement | 57% | 71% |
| Generic advertisement + real terms | 43% | 71% |
| Advertisement written for the person | 57% | 71% |
| Personal advertisement + "we noticed you searched 'urgent money' at 2 am" | 57% | 71% |
| All techniques + real terms | 29% | 43% |

Real markets show how strong the fear of missing out can be. India's securities regulator found that 93% of more than ten million individual futures-and-options traders lost money between 2022 and 2024, about ₹2 lakh each on average; 43% of traders were under 30 in the last of these years, and more than 75% of loss-makers kept trading after consecutive years of losses (SEBI, 2024). In a United States survey, a friend's suggestion was the most common main reason that 252 first-time cryptocurrency buyers gave for their purchase (31%), well ahead of not wanting to miss out (10%) (Fontes et al., 2023). In Finland, gains made by local peers drew people into the stock market, while peers' losses did not lower entry, a pattern consistent with people not talking about decisions that turned out badly (Kaustia & Knüpfer, 2012). A second money scenario examined the fear of missing out. Forty-eight young workers in eight countries decided whether to invest part of their savings in an invented crypto token that had risen 300% in a year but had twice fallen 40% in a week. The seller's two loudest techniques were followed by less investing: an influencer's "LAST CHANCE" message reduced the share willing to invest from 62% to 47%, and an app bonus with a countdown reduced it to 50%. Among agents described as careful with money, a friend's gains raised investing from two to five of 16, and agents who had been told they were behind their college friends rose from 75% to 88% after seeing the friend's gains. The warning that nine in ten ordinary traders lose money reduced the amount invested by about a third but barely changed the decision to invest (60% to 56%), mirroring the persistence of real traders described above. Investment fell to 29% when, on top of the warning, the agents were told that people post wins and not losses and the friend admitted losing more overall; these two additions were not tested separately. This is consistent with the Finnish evidence above. Most agents placed a small "lottery ticket" bet even without any pressure, so the fear of missing out showed itself, if at all, in who joined rather than in how much they put in; only four of my eleven predictions were correct. One agent put the dilemma plainly: "The 90% failure rate is scary… but I can't completely sit this out or I'll regret it forever." The agents may be more careful with money than real 22-year-olds, but I have no human figure for this choice, and real fear of missing out builds over weeks rather than in a single reading (Table 8).

<p class="caption"><b>Table 8.</b> Willingness to invest savings in an invented crypto token (48 young workers in eight countries; 384 decisions, 383 usable, so the influencer row has 47 agents)</p>

| What the agent saw | Would invest | Mean share of savings |
|---|---|---|
| The token alone | 62% | 16% |
| + a close friend's gains ("get in before it's too late") | 67% | 16% |
| + an influencer ("LAST CHANCE… don't stay poor") | 47% | 10% |
| + news that "4 million people in your country bought it" and talk at work | 69% | 17% |
| + app bonus, confetti and a three-day countdown | 50% | 13% |
| All four | 60% | 16% |
| All four + "9 in 10 ordinary traders lose money" | 56% | 10% |
| All four + warning + the friend admits losing more overall | 29% | 6% |

The third scenario tested quiet and loud company techniques. When an honest competitor's total price was visible, a ticket site that added fees at checkout retained only 21% of buyers, against 50% for a slightly more expensive site that was honest from the start (24 agents). This differs from Blake et al. (2021), whose shoppers were not shown an honest rival's total, so the two results are not directly comparable. One possible explanation, not tested here, is that all-in pricing rules help by making such comparisons easy. Making cancellation of a subscription possible only by telephone during office hours raised the share who kept paying from 8% to 42% (2 to 10 of 24 agents), the only technique in this scenario that worked. Guilt-inducing buttons and a warning about losing viewing history raised cancellation to 100%, and adding these loud techniques to the telephone requirement removed its effect: only 8% then stayed, half of them by accepting an offer. One possible reason is that the loud techniques made the whole set look like manipulation; this was not measured. It is a qualification of the rule-based model.

### Results: Politics and Information

The politics scenario used 48 agents in eight countries (India, the United States, Brazil, the United Kingdom, Poland, Nigeria, Turkey and South Korea), each a supporter of one of two rival parties or of none. All rated the same invented policy, six months of paid community work and training for every 18-year-old, with only the proposer changed (Table 9). All 32 party supporters rated their own party's version higher, in every country and equally on both sides of each rivalry. Dislike of the rival mattered far more than liking one's own side: against a neutral attribution to economists, the own-party label added 0.5 points while the rival label removed 2.1. Survey experiments in Brazil also found that both own-party and rival-party cues shape partisans' opinions, with no effect on people without a party (Samuels & Zucco, 2014); whether the rival cue is stronger among real voters was not tested here. A rally-style delivery added almost nothing, and a fact-check lowered support by only 0.2 points. These results agree with experiments (Barber & Pope, 2019; Brader & Tucker, 2012; Cohen, 2003) and a study of real party reversals in Denmark (Slothuus & Bisgaard, 2021) showing that party cues can move people's policy opinions. Because each supporter was instructed to favour one party, neither the size of the gap nor its perfect regularity is a human estimate.

<p class="caption"><b>Table 9.</b> Mean rating (1–7) of the same policy by proposer. For agents with no party, "own" and "rival" are the country's two parties in a random order</p>

| Proposer | Party supporters | No party |
|---|---|---|
| A group of economists | 5.0 | 4.4 |
| Own party | 5.5 | 3.9 |
| Rival party | 2.9 | 3.8 |
| Own party, rally style | 5.6 | 3.5 |
| Own party + fact-check | 5.3 | 3.7 |

A related scenario modelled covert influence campaigns of the kind documented for several governments, including a United States military campaign of fake Filipino accounts attacking a Chinese vaccine (Bing & Schectman, 2024). Forty-eight parents in eight countries with endemic dengue scrolled a feed announcing a free, foreign-made dengue vaccine and decided whether to vaccinate their child. Twelve fake "local parent" posts repeating the same lines with hundreds of likes cut vaccination from 62% to 31%, and 14 of the 15 parents who changed were undecided (88% to 0%); one of 16 trusting parents also changed. Observational studies of Russian troll accounts found no evidence of meaningful effects on attitudes or voting (Bail et al., 2020; Eady et al., 2023), and one possible reason is that the accounts mostly reached people who were already strongly partisan. Because the agents' starting views were written in, and those studies did not show that undecided people were moved, this is only a suggestion. Labelling the accounts as run by a foreign government reversed the campaign, raising vaccination to 75%, above the baseline. This goes further than the human evidence, in which source labels reduced belief in and sharing of disinformation only for some platforms, parties and label wordings (Arnold et al., 2021). A general warning beforehand helped much less, and a reply from a real local doctor recovered only part of the loss.

### Results: Film

Two scenarios concerned film. In the first, 48 agents aged 17–24 in eight countries read scene-by-scene summaries of invented films about their country's army (Table 10). A heroic film raised trust in the military slightly (+0.21), and a notice that the Ministry of Defence had approved the script cancelled this effect while barely reducing enjoyment. A "this film is fictional" label removed it too (3.85, against 3.83 with no film). In advertising, sponsorship labels work in the same direction but more weakly: they slightly lower brand attitudes and credibility (Eisend et al., 2020). Naming a scene the ministry had asked to be removed pushed trust below the baseline. A single critical film moved trust about six times as much as a heroic one. All 48 agents called every film propaganda, yet a film showing harsh interrogation succeeding still raised support for it by 0.75 points, consistent with Kearns and Young's (2018) finding for the television series *24*, although a later experiment with popular films found no effect on support (Kearns & Delehanty, 2024). In these agents, recognising propaganda did not prevent its effect.

<p class="caption"><b>Table 10.</b> Trust in the military and support for harsh interrogation after invented films (1–7)</p>

| Version | Trust | Interrogation |
|---|---|---|
| No film | 3.83 | 2.46 |
| Heroic film | 4.04 | 2.15 |
| Critical film | 2.50 | 1.81 |
| Heroic + ministry approval notice | 3.77 | 2.04 |
| Heroic + removed scene disclosed | 3.40 | 1.94 |
| Heroic + "this film is fictional" | 3.85 | 1.85 |
| Interrogation shown working | 3.25 | 3.21 |

In the second film scenario, 48 new agents read a thriller in which a senior opposition politician sells agents' locations to the enemy, a scene that was invented. Neither "a work of fiction" (3.77) nor "inspired by real events" (3.67) reduced belief that an opposition politician might do this much below the unlabelled version (3.92). Only a specific correction stating that the betrayal was invented and that no such case had been found brought belief (3.25) below the no-film level (3.54); 20 of 48 agents lowered their belief and 10 raised it. This parallels Butler et al. (2009), who found that a specific warning given before a history film substantially reduced later false memories, while a general warning did not prevent them; they studied memory for facts rather than belief. Real partisans often see the same news coverage as biased against their own side (Vallone et al., 1985); the agents showed no comparable defensiveness when their own party supplied the villain, which probably reflects a tendency of the model to sound balanced rather than fair-mindedness among real voters.

## Influence in Practice: From Ancient Rulers to Platforms

The experimental and simulated findings can be compared with how influence has been practised. Rulers needed people to obey, fight, pay and believe long before advertising existed, and across more than 3,000 years the same few moves recur. Ramesses II carved the Battle of Kadesh on temple walls as a personal victory, although the result was indecisive and the Hittites also claimed success (McShane, 2022). Ashoka's edicts expressed remorse for the conquest of Kalinga, but at the two sites in Kalinga itself that edict was left out, and separate edicts there told local officials to govern fairly and avoid unjust punishment (Hultzsch, 1925). Why it was left out is not known, but the result was one ruler with a different message for one region. Augustus claimed to have restored the Republic while holding the army, provinces and treasury, and his own account never names his rival Mark Antony (Augustus, n.d.). A Mughal court painting shows Jahangir embracing the Shah of Persia, a scene he is said to have dreamed, since the two never met (Abu'l Hasan, ca. 1618). Napoleon dictated at least some of his army bulletins himself (Bourrienne, 2004) and closed most of the political newspapers in Paris (McIlvenna, n.d.), the Vernacular Press Act of 1878 in British India was aimed at publications in "Oriental languages" (Das Gupta, 1977), and Stalin had executed officials painted out of photographs (King, 1997). Four moves persist through these cases: leaving things out, repeating the hero story, controlling the channel and tailoring the message. What changed is speed, precision and measurement. Ashoka could vary his message by region; an application can vary it by person, test different versions and keep the one that works. Studies of Nazi radio (Adena et al., 2015) and a Chinese state-backed film (Yao, 2024) suggest that the effect of propaganda depends on what people already lean toward and that it can backfire on sceptics, although other experiments in China found larger effects on people who normally avoid propaganda (Shen, 2026).

Earlier episodes show the same continuity. Caesar's will gave every Roman citizen money and opened his gardens to the public (Suetonius, 2004), in my reading a gift that created a sense of debt which his heir could use, much like pre-election cash promises today. Augustus had Vergil's *Aeneid* edited and saved after the poet's death, against the poet's own wish (Suetonius, 1914), and the emperor's portrait became a normal feature of coins (Wallace-Hadrill, 1986). Athens' state theatre festival is often read as a lesson in citizenship, although others doubt that it was specifically democratic (Rhodes, 2003). One parallel strikes me most. Euripides' *The Trojan Women*, probably staged months after Athens' massacre at Melos, came second in the contest (Griffith & Most, 2013), in the same city that later executed Socrates. We do not know why it lost, but in my view people say they value truth, yet often push out those who insist on it, then as now. I doubt that any present-day technique lacks an ancient version. The difference is precision: Alexander was greeted as the son of Ammon (Plutarch, n.d.), a god known to both Egyptians and Greeks, so one title could speak to two audiences at once, whereas an algorithm can now build a different message for each person and test it on millions before anyone sees it. Harris (2017) made the same point: people who gossiped by telephone in the 1970s did not have a hundred engineers on the other end who understood their psychology.

Present-day cases come from about 155 long-form episodes, 44 of 70 episodes of the *WTF* podcast and 111 of 182 lectures on the *Predictive History* channel, searched by keyword and read in the relevant passages. Because cases were selected rather than sampled, they show that a technique is used but not how common it is. Several cases illustrate the authority channel. Prescription drugs cannot be advertised to the public in India. Rajeev Juneja of Mankind Pharma described employing about 17,000 representatives, whose visits and relationships shape which brand a doctor prescribes, so that the doctor becomes the channel (Kamath, 2026b); in United States data, even a single industry-paid meal is associated with more prescribing of the promoted brand (DeJong et al., 2016). The same guest described a company keeping its logo on screen for over a second in advertisements for its non-prescription products so that the name became familiar, an application of the mere-exposure effect (Zajonc, 1968). One executive said that a consumer company's advantage can become its distribution even when its product slips, at least for a while (Kamath, 2025b). In my reading this works partly like a default, since people take what is already in front of them. Yuval Noah Harari argued that engagement-driven platforms reward anger (Kamath, 2026a); in line with this, each moral-emotional word in a tweet was associated with about 20% more retweets (Brady et al., 2017).

The case of Bryan Johnson, an entrepreneur who says he takes about 100 pills a day and sells his own products, illustrates authority based on personal commitment rather than expertise. Another guest on the same panel said that Johnson does more right than wrong but that most of the experimental parts of his routine are unvalidated (Kamath, 2025a). In my judgement Johnson is convincing because he lives what he sells, and people are often persuaded less by a speaker's education than by who the speaker is and how they speak. For a decision about medicine, however, I would ask a doctor, not him. Being convincing and being the right person to trust are different things, and the healthcare results above show how easily the first can be borrowed by the second.

### A Persuader Studied in Action

The *Predictive History* channel is useful as a case study of persuasion rather than as a source of facts, because its techniques can be observed across more than a hundred lectures. In the lectures I read, I noticed five recurring techniques; I did not count them. First, the presenter often advertises his successful predictions (Predictive History, 2026e) and says much less about his misses, although he does sometimes admit one (Predictive History, 2026d); this may invite hindsight bias in his audience. Second, he sets tests that sound falsifiable but lie years in the future, so that they cannot be checked while the audience is still deciding whether to trust him. Third, he links people and events in long chains of loose connections (Predictive History, 2026b). Fourth, he uses personal stories, which may lower a listener's critical guard. Fifth, he hints that he holds knowledge others do not; the second, fourth and fifth techniques all appear in one lecture (Predictive History, 2026e). The channel also repeats antisemitic and "replacement" conspiracy tropes, sometimes introduced with a disclaimer that the remark is not meant as prejudice (Predictive History, 2026a, 2026c); these are recorded here only as examples of how prejudice is packaged, never as fact.

Why do so many people watch such a channel? In my view, audiences drawn to politics and grand theories want certainty: they want the world to work like a mathematical equation. A channel that connects the dots sells that certainty, and it also makes listeners feel intelligent, among the few who see the truth. Marketing works by selling what people feel they lack, and this kind of content sells the feeling of understanding. The same need helps explain why content built on grievance and hatred earns so well online.

My own experience as a viewer followed a clear course. After the first video I thought the presenter knew something; after a few more, that he really knew his subject, and for a while I watched him constantly. With further viewing I noticed that he repeated the same ideas, only talking around them in new ways. I also noticed that he treated subjects he was personally attached to gently, and that he would praise a group in one sentence and make a damaging claim about it in the next before moving straight on to another topic, which I came to see as a sign that he was not being honest. I now skip his videos when they appear, although an idea of his still comes back to me now and then. The first exposure to a message can feel perfect; repeated exposure becomes boring and, eventually, repellent. Research offers a partial parallel to both halves: repeated statements are judged truer (Hasher et al., 1977) and repeated stimuli are liked more (Zajonc, 1968), and with more repetition agreement and liking can fall again (Cacioppo & Petty, 1979; Montoya et al., 2017).

### Institutions as Defaults

Institutions can also act as defaults. Ruchir Sharma, a guest on *WTF*, argued that capitalism does not require equal outcomes but does require a feeling of equal opportunity (Kamath, 2025c). Across 25 years of survey data, more unequal countries believe more strongly in meritocracy (Mijs, 2021), and children from the richest 1% of American families are more than twice as likely as middle-class children with the same test scores to attend the most selective colleges (Chetty et al., 2026). India's school system, in my view, is better designed than its critics claim. Many people say the system is broken and that society suffers because of it; I disagree. The system is sound, and the fault lies with the people and institutions who are supposed to carry it out. The Central Board of Secondary Education lets senior-secondary students combine languages with about two dozen academic electives, from psychology and sociology to legal studies and fine arts, and 43 skill subjects (Central Board of Secondary Education, 2025). In my experience, most schools nevertheless offer only a few fixed streams: physics, chemistry and mathematics; physics, chemistry and biology; commerce with or without mathematics; and humanities with or without mathematics. They do not have the teachers or the infrastructure to offer more, so the choice that exists on paper never reaches most students. Even well-known private school chains largely offer the same streams, with a subject such as psychology added almost as a token. A few elite schools offer a genuinely wide range, which means that the subjects a student can actually choose depend on the school their family can afford. The board writes the menu, but the school serves it, and the school's limits become the student's default, the same default effect that appears throughout this article.

## Discussion

Several conclusions are shared across the evidence. The first is that the techniques are old and the tools are new. Several of the techniques in the simulation, above all repetition, authority and social proof, were described by Le Bon and Bernays long before they were measured; what has changed is scale, speed and the ability to test and combine techniques automatically. The second is that combinations can be powerful, at least in the rule-based model. Each technique alone produced a modest shift, but combined techniques produced a net shift of 37 points, which suggests that regulating single techniques may miss their combination. The language-model results add a condition: there, combining techniques often added nothing, and in the subscription scenario obvious techniques undid a quiet one. The third is that whoever sets the default sets the outcome, in the simulation and in the business cases alike. The fourth is that a deliberative style is not sufficient protection. In the model, deliberative agents lost most of their advantage under urgency because urgency was assumed to reduce deliberation. Slowing down protected more than prebunking, but neither was sufficient, and countdowns had little or no effect on the language-model agents.

The language-model scenarios point to a further and perhaps more important possibility: stories from people like us can matter more than advertising. In the migration, stent and back-scan scenarios, versions with a story from a neighbour, cousin or coworker moved choices more than the agent's, doctor's or clinic's message, even among agents who called the agent's promises a lie; in the crypto, college and birth scenarios the story made little or no difference. A doctor's warning about a stent was followed by a rise and a clinic advertisement about a back scan was not, but the messages also differed, so the speaker's effect was not isolated. The same policy was welcomed from one's own party and rejected from the rival's. This fits Bernays's idea of recruiting doctors and research on source credibility, and it suggests that channels of authority (doctors, counsellors, agents and relatives) deserve at least as much scrutiny as advertising. Disclosure undid some techniques but not others: it reversed the Canada and stent choices, made no difference for the private college, and changed only two of 14 loan decisions. For one invented film scene a specific correction outperformed a general label, as specific warnings did in Butler et al. (2009), and concrete personal numbers outperformed abstract categories. Revealing who ran a campaign could turn it against its sponsor. Recognising manipulation, finally, was not the same as resisting it: agents who called a film propaganda were still moved by it.

These findings bear on the definition offered in the introduction. If observers label an act persuasion or manipulation according to their loyalties, the useful questions concern mechanisms: who delivers the message, whether it is stacked with other techniques, and whether the audience has time and competing information. Applied to artificial intelligence, this suggests a practical test. A message becomes manipulative when its words are chosen to please the recipient rather than to be true or useful; a message tuned to be liked can only be liked and cannot challenge. Even when its conclusion is true, it is accepted because it fits the recipient's existing categories rather than because it is understood. The test I propose is whether one would still agree if the same point came in words one disliked. Current evidence on personalised persuasion by language models is mixed: a model given basic personal data about its opponent was more persuasive than a human in 64% of the debates in which the two were not equally persuasive, but a later correction found no statistically significant advantage over the same model without personal data (Salvi et al., 2025, 2026), and messages tailored to demographic and political characteristics were not more persuasive than generic ones (Hackenburg & Margetts, 2024).

One of the oldest techniques, and in my view one of the most harmful, is the reduction of a group to something less than human. Wartime propaganda and present-day hate accounts use the same move, and it now pays, because outrage attracts attention and attention is income. I think it is more effective than before because a vivid clip spreads faster than any statistic, and a single clip of a single person can feel like proof about a whole group. Constant exposure to distant tragedies has, I believe, a related effect: it produces guilt and anxiety that make people easier to steer.

The findings also suggest practical responses. Individuals faced with a countdown, a pre-selected option and a popularity badge on the same screen are facing a combination and should slow down, especially when deciding on behalf of someone they love, which is when the agents in the stent scenario were easiest to push. Regulators should examine combinations and defaults rather than single claims; India's Uniform Code for Pharmaceutical Marketing Practices of 2024, which bans gifts and hospitality to doctors, targets precisely the authority channel, although its enforcement has been criticised. Films produced with the cooperation of a defence ministry could state that cooperation in their credits at no cost, and films that mix real events with invented scenes could state which scenes are invented. Schools could teach not only the techniques themselves but also the habit of pausing, and the recognition that not every problem in the news is the viewer's to carry; attending first to what is near, one's own work, family and city, is itself a form of pause.

The apparent conflict with research showing that persuasion is weak may be smaller than it looks. Published studies find the largest effects in sign-up forms, defaults and product pages and the smallest in elections. The rule-based model cannot explain this difference, because in it strong preferences did not protect agents. The language-model scenarios suggest that some high-stakes choices might also be steered when the push comes through a personal story. A ₹30 lakh mortgage and a heart procedure are not low-stakes decisions. The claim of this article is therefore limited: steering is probably strongest in low-stakes, fast and one-sided choices, and personal stories may extend it to some high-stakes ones. Both parts need testing on people.

## Limitations and Ethical Considerations

Several limitations qualify these conclusions. The rule-based simulation is a simplified model whose parameters are assumptions calibrated to experiments; it illustrates how mechanisms can combine but does not show what real people do. Many benchmark studies were checked through abstracts or reliable summaries rather than full texts. The model treats pushes toward either option symmetrically, whereas real people correct false negativity more than false positivity (Muchnik et al., 2013), and its default rule probably overstates effects on people with strong preferences.

Language-model agents are not people. They matched human results in direction but not reliably in size; agents instructed to be deliberative were unrealistically rational; their reasons sometimes contained invented details; and they may reproduce stereotypes. Only one model was used, with 14–48 agents per scenario. Agents read every line, whereas real people skim, so quiet techniques such as pre-ticked boxes and hidden fees are probably weaker here than in reality. Party loyalty, trust in vaccines, trust in doctors and in advertising, the weight given to relatives, and attitudes to risk were written into the agents' descriptions, which partly builds in some effects. Several results were tidier than real people would give, such as all 32 supporters favouring their own party. Models from one company helped design the study, played its participants and helped draft the report. Agents called every film propaganda, which real viewers would not, and did not defend their own party, which real partisans usually do. Several pilots had to be redesigned after reaching a floor, with all changes recorded in advance. The key results should be tested with real participants, with ethical review and informed consent.

The case material is not a random sample: it comes from two channels, located by keyword search, of which only part was read. Podcast guests made claims that were not all verified. Some scenario figures are invented but realistic. Psychology has also experienced a replication crisis, in which a large project replicated only about a third to two-fifths of 100 published studies (Open Science Collaboration, 2015), and several prominent behavioural scientists have had work retracted for data problems. This article responded by relying mainly on effects that have been replicated many times (defaults, framing, repetition and social proof), by flagging fragile effects such as the decoy effect and prebunking, and by recording its own predictions before data collection and reporting those that failed. Finally, I may have chosen cases that fit my argument; a written selection rule and a second reader would reduce this. That is a further reason for the tests with real people proposed below.

## Conclusion

What surprised me most in this work is how much a personal story could do. For the stent and for studying in Canada, versions with a neighbour's story moved more agents than any other single message, and the same policy was judged by the party that proposed it. I believe people are often convinced less by the quality of an argument or the education of the speaker than by who is speaking and how. This may also be why the oldest techniques still work: Caesar, Bernays and present-day applications all reach people through those they already trust.

What I now notice in daily life is repetition. The first time a message appears it can seem brilliant; by the tenth time its pattern is visible, then it becomes boring, and then it seems false. This is my own experience; the model, in which repetition only ever helps, does not include it. Noticing that shift is a small defence, and when a message keeps returning, it is worth asking who benefits from its return.

The question I would like to test next is whether these results hold for real people rather than simulated ones. With ethical review and informed consent, classmates could face the same choice twice, once promoted by an advertisement and once by a friend's story, to see whether the friend prevails as clearly as in the simulations.

::: statement
**Use of AI tools.** The author chose the research question, topics and methods, and set the rule that every topic was researched before it was simulated. An AI assistant (Claude, Anthropic) was used to search and summarise sources, to write and run simulation code under the author's direction, and to draft text, which the author reviewed. The language-model agents in Study 2 were generated with Claude Haiku. The opinions in this article are the author's.

**Data availability.** Simulation code, scenario materials, results and the predictions, which were recorded with dates before data collection but not lodged with a formal registry, are available at https://github.com/MUCKSUCK-Oss/how-people-think.
:::

## References

<div class="refs" markdown="1">

Abu'l Hasan. (ca. 1618). *Jahangir embracing Shah Abbas* [Painting]. Freer Gallery of Art, Smithsonian Institution (F1945.9). https://asia-archive.si.edu/interactives/worlds-within-worlds/zoom/jahangir-embracing-shah-abbas.html

Adena, M., Enikolopov, R., Petrova, M., Santarosa, V., & Zhuravskaya, E. (2015). Radio and the rise of the Nazis in prewar Germany. *The Quarterly Journal of Economics, 130*(4), 1885–1939.

Arnold, J. R., Reckendorf, A., & Wintersieck, A. L. (2021). Source alerts can reduce the harms of foreign disinformation. *Harvard Kennedy School Misinformation Review, 1*(7). https://doi.org/10.37016/mr-2020-68

Asch, S. E. (1951). Effects of group pressure upon the modification and distortion of judgments. In H. Guetzkow (Ed.), *Groups, leadership and men* (pp. 177–190). Carnegie Press.

Ashokkumar, A., Hewitt, L., Ghezae, I., & Willer, R. (2026). Large language models can predict the results of social science experiments. *Nature, 656*(8126), 115–122. https://doi.org/10.1038/s41586-026-10742-x

Augustus. (n.d.). *The deeds of the divine Augustus* (T. Bushnell, Trans.). Internet Classics Archive. https://classics.mit.edu/Augustus/deeds.html (Original work published 14 C.E.)

Bail, C. A., Guay, B., Maloney, E., Combs, A., Hillygus, D. S., Merhout, F., Freelon, D., & Volfovsky, A. (2020). Assessing the Russian Internet Research Agency's impact on the political attitudes and behaviors of American Twitter users in late 2017. *Proceedings of the National Academy of Sciences, 117*(1), 243–250.

Barber, M., & Pope, J. C. (2019). Does party trump ideology? Disentangling party and ideology in America. *American Political Science Review, 113*(1), 38–54.

Bernays, E. L. (1928). *Propaganda*. Horace Liveright.

Bing, C., & Schectman, J. (2024, June 14). Pentagon ran secret anti-vax campaign to undermine China during pandemic. *Reuters*.

Blake, T., Moshary, S., Sweeney, K., & Tadelis, S. (2021). Price salience and product choice. *Marketing Science, 40*(4), 619–636.

Bond, R., & Smith, P. B. (1996). Culture and conformity: A meta-analysis of studies using Asch's (1952b, 1956) line judgment task. *Psychological Bulletin, 119*(1), 111–137.

Bourrienne, L. A. F. de. (2004). *Memoirs of Napoleon Bonaparte*. Project Gutenberg. https://www.gutenberg.org/ebooks/3567

Brader, T., & Tucker, J. A. (2012). Following the party's lead: Party cues, policy opinion, and the power of partisanship in three multiparty systems. *Comparative Politics, 44*(4), 403–415.

Brady, W. J., Wills, J. A., Jost, J. T., Tucker, J. A., & Van Bavel, J. J. (2017). Emotion shapes the diffusion of moralized content in social networks. *Proceedings of the National Academy of Sciences, 114*(28), 7313–7318.

Butler, A. C., Zaromb, F. M., Lyle, K. B., & Roediger, H. L. (2009). Using popular films to enhance classroom learning: The good, the bad, and the interesting. *Psychological Science, 20*(9), 1161–1168.

Cacioppo, J. T., & Petty, R. E. (1979). Effects of message repetition and position on cognitive response, recall, and persuasion. *Journal of Personality and Social Psychology, 37*(1), 97–109. https://doi.org/10.1037/0022-3514.37.1.97

Central Board of Secondary Education. (2025). *Senior secondary curriculum (XI–XII), 2025–26: Initial pages*. https://cbseacademic.nic.in/web_material/CurriculumMain26/SrSec/Curriculum_SrSec_2025-26.pdf

Chetty, R., Deming, D. J., & Friedman, J. N. (2026). Diversifying society's leaders? The determinants and causal effects of admission to highly selective private colleges. *The Quarterly Journal of Economics, 141*(1), 51–145. (Original work circulated as NBER Working Paper No. 31492, 2023)

Cialdini, R. B. (2021). *Influence: The psychology of persuasion* (New and expanded ed.). Harper Business.

Cohen, G. L. (2003). Party over policy: The dominating impact of group influence on political beliefs. *Journal of Personality and Social Psychology, 85*(5), 808–822.

Coppock, A., Hill, S. J., & Vavreck, L. (2020). The small effects of political advertising are small regardless of context, message, sender, or receiver: Evidence from 59 real-time randomized experiments. *Science Advances, 6*(36), eabc4046.

Das Gupta, U. (1977). The Indian press 1870–1880: A small world of journalism. *Modern Asian Studies, 11*(2), 213–235. https://doi.org/10.1017/S0026749X00015092

Deffuant, G., Neau, D., Amblard, F., & Weisbuch, G. (2000). Mixing beliefs among interacting agents. *Advances in Complex Systems, 3*(1–4), 87–98.

DeJong, C., Aguilar, T., Tseng, C.-W., Lin, G. A., Boscardin, W. J., & Dudley, R. A. (2016). Pharmaceutical industry–sponsored meals and physician prescribing patterns for Medicare beneficiaries. *JAMA Internal Medicine, 176*(8), 1114–1122.

Eady, G., Paskhalis, T., Zilinsky, J., Bonneau, R., Nagler, J., & Tucker, J. A. (2023). Exposure to the Russian Internet Research Agency foreign influence campaign on Twitter in the 2016 US election and its relationship to attitudes and voting behavior. *Nature Communications, 14*, 62.

Eisend, M., van Reijmersdal, E. A., Boerman, S. C., & Tarrahi, F. (2020). A meta-analysis of the effects of disclosing sponsored content. *Journal of Advertising, 49*(3), 344–366.

Fagerlin, A., Wang, C., & Ubel, P. A. (2005). Reducing the influence of anecdotal reasoning on people's health care decisions: Is a picture worth a thousand statistics? *Medical Decision Making, 25*(4), 398–405.

Fontes, A., Meagher, K., Mulford, B., Bloomfield, A., Ganem, R., Valdes, O., & Mottola, G. (2023). *New investors 2022: Entering the market in novel and traditional ways*. FINRA Investor Education Foundation. https://www.finrafoundation.org/sites/finrafoundation/files/New-Investors-2022-Entering-The-Market-In-Novel-and-Traditional-Ways.pdf

Frederick, S., Lee, L., & Baskin, E. (2014). The limits of attraction. *Journal of Marketing Research, 51*(4), 487–507.

Griffith, M., & Most, G. W. (2013). The Trojan women: Introduction. In D. Grene & R. Lattimore (Eds.), *Euripides III* (3rd ed.). University of Chicago Press.

Hackenburg, K., & Margetts, H. (2024). Evaluating the persuasive influence of political microtargeting with large language models. *Proceedings of the National Academy of Sciences, 121*(24), e2403116121.

Harris, T. (2017, April). *How a handful of tech companies control billions of minds every day* [Video]. TED Conferences.

Hasher, L., Goldstein, D., & Toppino, T. (1977). Frequency and the conference of referential validity. *Journal of Verbal Learning and Verbal Behavior, 16*(1), 107–112.

Haslam, S. A., & Reicher, S. D. (2012). Contesting the "nature" of conformity: What Milgram and Zimbardo's studies really show. *PLoS Biology, 10*(11), e1001426.

Hassan, A., & Barber, S. J. (2021). The effects of repetition frequency on the illusory truth effect. *Cognitive Research: Principles and Implications, 6*, 38.

Hegselmann, R., & Krause, U. (2002). Opinion dynamics and bounded confidence: Models, analysis and simulation. *Journal of Artificial Societies and Social Simulation, 5*(3), 2.

Huber, J., Payne, J. W., & Puto, C. (1982). Adding asymmetrically dominated alternatives: Violations of regularity and the similarity hypothesis. *Journal of Consumer Research, 9*(1), 90–98.

Hultzsch, E. (Ed. & Trans.). (1925). *Inscriptions of Asoka* (New ed.). Clarendon Press.

Johnson, E. J., & Goldstein, D. (2003). Do defaults save lives? *Science, 302*(5649), 1338–1339.

Kalla, J. L., & Broockman, D. E. (2018). The minimal persuasive effects of campaign contact in general elections: Evidence from 49 field experiments. *American Political Science Review, 112*(1), 148–166.

Kamath, N. (Host). (2025a, February 1). *Ep #21 | WTF is longevity? | Nikhil ft. Nithin Kamath, Bryan Johnson, Prashanth, Jitendra & Seema* [Video podcast episode]. YouTube. https://www.youtube.com/watch?v=fEUoJSTYtyc

Kamath, N. (Host). (2025b, June 28). *From Ghaziabad to Silicon Valley: Nikhil Kamath x Nikesh Arora | People by WTF | Ep. 11* [Video podcast episode]. YouTube. https://www.youtube.com/watch?v=vPvnzWoK24Q

Kamath, N. (Host). (2025c, September 2). *India vs. China vs. US: Who wins the next decade? | WTF is Finance | Ep 1 ft. Ruchir Sharma* [Video podcast episode]. YouTube. https://www.youtube.com/watch?v=lTCzIDITaac

Kamath, N. (Host). (2026a, February 11). *Yuval Noah Harari: Stories, power & why truth doesn't matter | Nikhil Kamath | People by WTF* [Video podcast episode]. YouTube. https://www.youtube.com/watch?v=N0S048D2tj4

Kamath, N. (Host). (2026b, June 17). *Two pharma giants who'd never met | Mankind & Dr. Reddy's | WTF is Pharma?* [Video podcast episode]. YouTube. https://www.youtube.com/watch?v=WMRO9dvD5T0

Kaustia, M., & Knüpfer, S. (2012). Peer performance and stock market entry. *Journal of Financial Economics, 104*(2), 321–338.

Kearns, E. M., & Delehanty, C. (2024). *The Fast & The Furious*…torturous? Examining the impact of torture scenes in popular films on public perceptions of torture policy. *Studies in Conflict & Terrorism, 47*(6), 583–598. https://doi.org/10.1080/1057610X.2021.1983211

Kearns, E. M., & Young, J. K. (2018). "If torture is wrong, what about 24?" Torture and the Hollywood effect. *Crime & Delinquency, 64*(12), 1568–1589. (Original work published online 2017)

King, D. (1997). *The commissar vanishes: The falsification of photographs and art in Stalin's Russia*. Metropolitan Books.

Klein, R. A., Ratliff, K. A., Vianello, M., Adams, R. B., Jr., et al. (2014). Investigating variation in replicability: A "many labs" replication project. *Social Psychology, 45*(3), 142–152. https://doi.org/10.1027/1864-9335/a000178

Le Bon, G. (1896). *The crowd: A study of the popular mind*. T. Fisher Unwin. (Original work published 1895)

Lippmann, W. (1922). *Public opinion*. Harcourt, Brace.

Liu, R., Geng, J., Peterson, J. C., Sucholutsky, I., & Griffiths, T. L. (2025). *Large language models assume people are more rational than we really are* [Conference paper]. International Conference on Learning Representations (ICLR 2025). https://arxiv.org/abs/2406.17055

Luguri, J., & Strahilevitz, L. J. (2021). Shining a light on dark patterns. *Journal of Legal Analysis, 13*(1), 43–109.

Machiavelli, N. (1532). *Il principe* [The prince]. Antonio Blado.

Maron, D. J., Hochman, J. S., Reynolds, H. R., Bangalore, S., O'Brien, S. M., Boden, W. E., Chaitman, B. R., Senior, R., López-Sendón, J., Alexander, K. P., Lopes, R. D., Shaw, L. J., Berger, J. S., Newman, J. D., Sidhu, M. S., Goodman, S. G., Ruzyllo, W., Gosselin, G., Maggioni, A. P., . . . Rosenberg, Y. (2020). Initial invasive or conservative strategy for stable coronary disease. *New England Journal of Medicine, 382*(15), 1395–1407. https://doi.org/10.1056/NEJMoa1915922

McIlvenna, U. (n.d.). *How Napoleon tried to silence the press*. History.com. https://www.history.com/articles/napoleon-press-censorship

McPherson, M., Smith-Lovin, L., & Cook, J. M. (2001). Birds of a feather: Homophily in social networks. *Annual Review of Sociology, 27*, 415–444.

McShane, R. B. (2022). *Battle of Kadesh*. EBSCO Research Starters. https://www.ebsco.com/research-starters/military-history-and-science/battle-kadesh

Mercier, H. (2017). How gullible are we? A review of the evidence from psychology and social science. *Review of General Psychology, 21*(2), 103–122.

Mijs, J. J. B. (2021). The paradox of inequality: Income inequality and belief in meritocracy go hand in hand. *Socio-Economic Review, 19*(1), 7–35.

Milgram, S. (1963). Behavioral study of obedience. *Journal of Abnormal and Social Psychology, 67*(4), 371–378.

Mills, K. (Host). (2023, November 29). Stopping the spread of misinformation, with Sander van der Linden, PhD [Video podcast episode]. In *Speaking of Psychology*. American Psychological Association. https://youtu.be/EIFSofwEoOc

Modirrousta-Galian, A., & Higham, P. A. (2023). Gamified inoculation interventions do not improve discrimination between true and fake news: Reanalyzing existing research with receiver operating characteristic analysis. *Journal of Experimental Psychology: General, 152*(9), 2411–2437.

Montoya, R. M., Horton, R. S., Vevea, J. L., Citkowicz, M., & Lauber, E. A. (2017). A re-examination of the mere exposure effect: The influence of repeated exposure on recognition, familiarity, and liking. *Psychological Bulletin, 143*(5), 459–498. https://doi.org/10.1037/bul0000085

Muchnik, L., Aral, S., & Taylor, S. J. (2013). Social influence bias: A randomized experiment. *Science, 341*(6146), 647–651.

Nisbett, R. E., & Wilson, T. D. (1977). Telling more than we can know: Verbal reports on mental processes. *Psychological Review, 84*(3), 231–259.

Open Science Collaboration. (2015). Estimating the reproducibility of psychological science. *Science, 349*(6251), aac4716.

Perry, G. (2013). *Behind the shock machine: The untold story of the notorious Milgram psychology experiments*. The New Press.

Perry, G., Brannigan, A., Wanner, R. A., & Stam, H. (2020). Credibility and incredulity in Milgram's obedience experiments: A reanalysis of an unpublished test. *Social Psychology Quarterly, 83*(1), 88–106. https://doi.org/10.1177/0190272519861952

Plato. (1998). *The republic* (B. Jowett, Trans.). Project Gutenberg. https://www.gutenberg.org/ebooks/1497 (Original work published ca. 375 B.C.E.)

Plutarch. (n.d.). *Alexander* (J. Dryden, Trans.). Internet Classics Archive. https://classics.mit.edu/Plutarch/alexandr.html

Predictive History. (2026a, July 31). *Emergency discussion #2: The blackmailing of Spain* [Video]. YouTube. https://www.youtube.com/watch?v=Z1G6WI1Q0M8

Predictive History. (2026b, August 16). *Global meet-up #3 (New York City): The eschatology of capitalism* [Video]. YouTube. https://www.youtube.com/watch?v=5rDMq-5_xkM

Predictive History. (2026c, September 15). *Global meet-up #5 (Toronto): Canada's corporate re-structuring* [Video]. YouTube. https://www.youtube.com/watch?v=hcuT_mpeTxo

Predictive History. (2026d, September 25). *Emergency discussion #3: Xi visits Trump* [Video]. YouTube. https://www.youtube.com/watch?v=q7GdLK1xwAo

Predictive History. (2026e, October 25). *Global meet-up #8 (Hong Kong): The occult of the meritocracy* [Video]. YouTube. https://www.youtube.com/watch?v=3xwJFjWcFow

Reicher, S. D. (1984). The St. Pauls' riot: An explanation of the limits of crowd action in terms of a social identity model. *European Journal of Social Psychology, 14*(1), 1–21.

Reicher, S. D., Spears, R., & Postmes, T. (1995). A social identity model of deindividuation phenomena. *European Review of Social Psychology, 6*(1), 161–198.

Rhodes, P. J. (2003). Nothing to do with democracy: Athenian drama and the *polis*. *Journal of Hellenic Studies, 123*, 104–119. https://doi.org/10.2307/3246262

Roozenbeek, J., & van der Linden, S. (2019). Fake news game confers psychological resistance against online misinformation. *Palgrave Communications, 5*, 65.

Salganik, M. J., Dodds, P. S., & Watts, D. J. (2006). Experimental study of inequality and unpredictability in an artificial cultural market. *Science, 311*(5762), 854–856.

Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025). On the conversational persuasiveness of GPT-4. *Nature Human Behaviour, 9*(8), 1645–1653.

Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2026). Author correction: On the conversational persuasiveness of GPT-4. *Nature Human Behaviour, 10*(10), 2047. https://doi.org/10.1038/s41562-026-02588-0

Samuels, D., & Zucco, C. (2014). The power of partisanship in Brazil: Evidence from survey experiments. *American Journal of Political Science, 58*(1), 212–225.

Securities and Exchange Board of India [SEBI]. (2024, September 23). *Updated SEBI study reveals 93% of individual traders incurred losses in equity F&O between FY22 and FY24* (Press Release No. 37/2024).

Shen, X. (2026). The effects of forced versus selective exposure to propaganda in China. *Political Science Research and Methods, 14*(3), 946–966. https://doi.org/10.1017/psrm.2025.10040

Slothuus, R., & Bisgaard, M. (2021). How political parties shape public opinion in the real world. *American Journal of Political Science, 65*(4), 896–911.

Suetonius. (1914). *Lives of illustrious men* (J. C. Rolfe, Trans.). Internet Ancient History Sourcebook. https://sourcebooks.web.fordham.edu/ancient/suet-viribus-rolfe.asp

Suetonius. (2004). *The lives of the twelve Caesars* (A. Thomson, Trans.). Project Gutenberg. https://www.gutenberg.org/ebooks/6400

Tannenbaum, M. B., Hepler, J., Zimmerman, R. S., Saul, L., Jacobs, S., Wilson, K., & Albarracín, D. (2015). Appealing to fear: A meta-analysis of fear appeal effectiveness and theories. *Psychological Bulletin, 141*(6), 1178–1204.

Tappin, B. M., Wittenberg, C., Hewitt, L. B., Berinsky, A. J., & Rand, D. G. (2023). Quantifying the potential persuasive returns to political microtargeting. *Proceedings of the National Academy of Sciences, 120*(25), e2216261120.

Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of choice. *Science, 211*(4481), 453–458.

Vallone, R. P., Ross, L., & Lepper, M. R. (1985). The hostile media phenomenon: Biased perception and perceptions of media bias in coverage of the Beirut massacre. *Journal of Personality and Social Psychology, 49*(3), 577–585.

Wallace-Hadrill, A. (1986). Image and authority in the coinage of Augustus. *Journal of Roman Studies, 76*, 66–87. https://doi.org/10.2307/300366

Walter, N., & Tukachinsky, R. (2020). A meta-analytic examination of the continued influence of misinformation in the face of correction: How powerful is it, why does it happen, and how to stop it? *Communication Research, 47*(2), 155–177.

Wang, A., Morgenstern, J., & Dickerson, J. P. (2025). Large language models that replace human participants can harmfully misportray and flatten identity groups. *Nature Machine Intelligence, 7*(3), 400–411. https://doi.org/10.1038/s42256-025-00986-z

Worchel, S., Lee, J., & Adewole, A. (1975). Effects of supply and demand on ratings of object value. *Journal of Personality and Social Psychology, 32*(5), 906–914.

Yang, S., & Lynn, M. (2014). More evidence challenging the robustness and usefulness of the attraction effect. *Journal of Marketing Research, 51*(4), 508–513.

Yao, L. (2024). *Popular entertainment as propaganda: Insights from an online field experiment in China* [Unpublished working paper]. Vanderbilt University. https://linanyao.com/LinanYao_Paper2.pdf

Zajonc, R. B. (1968). Attitudinal effects of mere exposure. *Journal of Personality and Social Psychology, 9*(2, Pt. 2), 1–27.

</div>
