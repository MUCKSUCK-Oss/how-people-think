# How Choices Are Made For Us: Old Tricks, New Tools

> ⚠ **Old version, kept only as a record. It has known mistakes.** Please read the corrected paper instead: [`paper/journal/paper.md`](journal/paper.md).

*Third draft, 16 Nov 2026. It reorganises the second draft into three parts (how people think and choose; how choices are made for us; what it means), adds Section 7.1 on old rulers' tricks, and includes the second film test (Section 7.5). No findings were changed. The earlier drafts are kept as `paper/archive/draft_v1.md` and `paper/archive/draft_v2.md`. Everything here is a starting point for you to rewrite in your own voice.*

**How to use this draft**
- **[TO WRITE]** marks a place where I still have to write my own view. The paper is stronger when my view is clearly separate from the evidence.
- **✔** marks a citation checked online on 6 Nov 2026 (usually through the abstract or reliable summaries, not the full paper). **[CHECK]** marks one still to confirm in the original source before you submit. Many studies were cited from memory or from summaries (see `simulation/rule_based/README.md` and the reports for each one's status).
- The rule-based simulation numbers come from `simulation/rule_based/results.json` (v2, 6 Nov 2026), with outside checks in `simulation/rule_based/salib_results.json` and `simulation/rule_based/ndlib_results.json`. The AI-people numbers come from `simulation/ai_people/*/RESULTS.md`.
- This draft is about 17,000 words including references. For a 6,000-word limit, Sections 4 and 6 and the topic chapters in Part 2 can be shortened (see the to-do list at the end).

**How this paper was made**
- **What I decided:** the question and the topics, and which topics to drop; the rule to research each topic before simulating it; the idea of simulating people who make their own choices; adding US childbirth costs and private equity to the healthcare study; many of the sources.
- **What an AI assistant (Claude) did:** searched and summarised sources, wrote and ran the simulation code under my direction, and drafted the text.
- **What I am doing now:** writing the parts marked [TO WRITE], rewriting the introduction and conclusion in my own words, and checking the key sources.

---

## Abstract

People like to think they choose freely. But many everyday choices, such as which app to use, which medicine a doctor prescribes, which college to join or which politician seems "authentic", are shaped by the way options are presented. This paper is in two halves: first **how people think and choose**, then **how others steer those choices** in politics, healthcare, money, education and film. It brings together five kinds of evidence.
1. **Old books:** what thinkers from Plato to Bernays already said about steering people.
2. **Experiments:** what modern psychology has measured.
3. **Real cases:** about 155 podcast and lecture episodes (the *WTF* podcast with Nikhil Kamath and the *Predictive History* channel by Jiang Xueqin), plus news investigations and regulator reports from India and abroad.
4. **A rule-based simulation:** 1,000 simulated people choosing between two equally good options while a "manipulator" uses six tricks. Where a published experiment exists, each trick's strength is tuned to it.
5. **AI people:** about 3,000 decisions by AI-model "people" with life stories from India, the USA and many other countries, in realistic situations built from the research. The situations cover choosing a college or going abroad through an agent, deciding on a stent, an MRI or a hospital for childbirth, taking an instant-loan app or a "personalised" price, judging the same policy under different party labels, scrolling a feed full of fake "local parent" accounts, deciding whether to put savings into a token "everyone" is buying, buying tickets with fees added at checkout, and cancelling a subscription, and reading invented films about their own country's army, mostly in six to eight countries per topic.

**Rule-based simulation:**
- Each trick alone moves a 50/50 choice by 6–21 percentage points.
- Five classic tricks together move it to roughly 80–90%.
- A pre-selected default is the strongest single trick.
- Slowing down protects more than learning about the tricks in advance.
- These findings held across 1,408 combinations of assumptions, in which all nine guesses were changed at once; stacking usually beats any single trick by 10–20 points.
- Whether careful thinkers are only a little safer depends on one guess, so it is presented as an open question.

**AI people:**
- They matched humans in *direction* on 3 of 3 classic experiments, but in *size* on only 1, so their results are read as directions.
- In the three everyday-choice topics, **stories about "people like us"** (a neighbour, a cousin, a coworker) moved choices more than any advertisement. Loud tricks such as hype, countdowns and fake discounts were often spotted and backfired.
- **The same fear message worked from a doctor and failed from an ad.**
- **The same policy, word for word, was rated 5.5 out of 7 from a supporter's own party and 2.9 from the rival party**, in all eight countries. Most of the gap came from disliking the rival, and a fact-check barely changed it.
- **Fake "local" accounts moved only the undecided** (from 88% to 0% vaccinating), and **revealing that a foreign government ran them backfired on the sender.**
- **FOMO worked through friends, not influencers:** a friend's gains pulled in careful people, while "9 in 10 lose money" only made bets smaller.
- **Companies' tricks:** fees added at checkout backfired when an honest price was in view, and making cancelling hard kept 42% paying, **until loud guilt-trip tricks were added on top and exposed it.**
- **Films:** a notice that the defence ministry had approved a hero film's script cancelled its small boost to trust in the military, and naming a scene the ministry had cut pushed trust below where it started. Everyone called every film propaganda, yet a film showing harsh interrogation working still raised support for it. In a second test, a general "this is fiction" notice didn't undo an invented scene in which a politician betrays the country, but a note saying exactly which scene was invented did.
- **Honest disclosure undid most tricks, but not stories or desperation.**

Both simulations are teaching tools, not proof about real people. Together with the other evidence, they suggest one main point: **the tactics are old, only the tools are new, and they work best when they come through people we trust, when they are stacked, and when people are rushed or desperate.**

**Why I care:** Since I was a child, I have liked watching how people react, how they think about themselves and others, and how they choose what to do. Technology, especially simulations, gave me a way to test what I noticed instead of only guessing.

---

# Part 1: How people think and choose

*How minds take shortcuts, what old thinkers noticed about it, what experiments measured, and what two kinds of simulation show. Part 2 then looks at who uses these shortcuts, and how.*

## 1. Introduction

### 1.1 The question
This paper asks two linked questions:
1. **How are people's choices steered by others?** This covers companies, politicians, media figures and institutions such as schools.
2. **Which kinds of steering work best, on whom, and what protects people?**

"Manipulation" here means influencing a choice in a way that works around a person's reasoning instead of through it. A good argument is persuasion. A pre-ticked box that most people never notice is closer to manipulation. In between is a large grey area, and much of this paper lives there.

A useful test comes from Tristan Harris, a former design ethicist at Google: "the only form of ethical persuasion that exists is when the goals of the persuader are aligned with the goals of the persuadee" (TED 2017). Robert Cialdini makes a similar point: the same six principles (reciprocity, scarcity, authority, consistency, liking and consensus) are ethical when they point to true facts and manipulative when they're faked.

**My view: beauty is in the eye of the beholder.** I think persuasion and manipulation are basically the same action. Whether we call it "persuasion" or "manipulation" depends on who is watching and whether they like the result.
- **Politics:** if a left-wing speaker convinces a Republican to change their views, the speaker's supporters will praise it as powerful persuasion, while critics may call it manipulation.
- **Religion:** when someone takes up a new faith after hearing another religious view, people inside that faith see it as guidance or an awakening, while outsiders may see it as manipulation.
- **Everyday choices:** if someone convinces a vegetarian to start eating chicken by arguing that plants have feelings too, people who agree call it convincing, while others may see it as sneaky.

So the label is subjective. If we like the person, trust their group or agree with the result, we call it persuasion. If we disagree with the result or stand outside their circle, we call it manipulation.

### 1.2 Why it matters now
The basic tricks are not new. Gustave Le Bon described repetition as a way to plant beliefs in crowds in 1895. Edward Bernays described using doctors to sell bacon in 1928. What has changed is scale and speed:
- An app can test a thousand versions of a button in a day.
- A video can reach millions of people in hours.
- A recommendation algorithm can decide which of two options you even see.

### 1.3 What this paper adds
Most research looks at one technique in one setting, for example a lab study of repetition or a field study of defaults. This paper instead:
1. sets **old ideas side by side** with the experiments that later measured them (Section 2);
2. collects **real, recent cases** from long-form podcasts where powerful people speak at length (Section 6);
3. builds a **simulation** to ask what happens when several tricks are **stacked**, which is hard to test on real people (Section 4);
4. **tests its own assumptions**, reporting which conclusions survive when the guesses change (Section 4.7);
5. runs **pre-registered experiments with AI people** in realistic situations from India, the USA and other countries, built from news investigations and research (Section 5 for the method; Sections 7–10 for each topic), after first checking the method against classic experiments.

**How the paper is organised.**
- **Part 1 (Sections 1–5): how people think and choose.** What old thinkers noticed, what experiments measured, and what the two simulations show about mental shortcuts.
- **Part 2 (Sections 6–11): how choices are made for us.** The tricks in real cases, then four areas of life: politics and power (from old rulers to today), healthcare and big pharma, money, and education.
- **Part 3 (Sections 12–14): what it means.** Discussion, limits and conclusion.

---

## 2. What the old thinkers noticed

*Sources: `sources/books/reading_notes.md`. Only key chapters were read; the notes list exact line ranges.*

| Old idea | Who said it | What later experiments found |
|---|---|---|
| Repeat a claim boldly, without proof, and it spreads | Le Bon, *The Crowd* (1895) | Repeated statements feel truer (Hasher et al. 1977; Hassan & Barber 2021) |
| Ideas spread by contagion; people imitate | Le Bon (1895) | Social proof and herding (Asch 1951; Salganik et al. 2006) |
| Prestige "paralyses our critical faculty" | Le Bon (1895) | Obedience to authority (Milgram 1963) |
| Use trusted experts instead of ads; make the buyer think it's their own idea | Bernays, *Propaganda* (1928) | Expert endorsement; people don't know why they choose (Nisbett & Wilson 1977) |
| We act on "pictures in our heads", and we define first, then see | Lippmann, *Public Opinion* (1922) | Confirmation bias, motivated reasoning |
| It's enough to *appear* good; most judge by appearance | Machiavelli, *The Prince* (written 1513, published 1532) | Impression management |
| Prisoners mistake shadows for reality | Plato, *Republic* VII (~375 BC) | Filter bubbles, framing |

### 2.1 Le Bon: affirmation, repetition, contagion
Le Bon said leaders plant beliefs with three tools:
- **affirmation:** stating something boldly, with no proof;
- **repetition:** saying it again in the same words;
- **contagion:** once enough people repeat it, it spreads on its own.

He also noticed that repetition works partly because we forget *where* we heard something, so it starts to feel like common knowledge. Modern psychologists call this source confusion.

**Caution:** Le Bon held prejudiced views about women, workers and non-Europeans. Later research shows crowd behaviour usually follows shared group norms and identity rather than "madness" (Reicher's 1984 study of the St Pauls riot; Reicher, Spears & Postmes 1995) ✔. This paper uses his description of tactics, not his theory of crowds.

### 2.2 Bernays: the openly admitted playbook
Bernays, often called the father of public relations, wrote openly that a small group who understand mass psychology shapes the public's tastes, and he thought this was necessary. His methods map closely onto modern cases:
- **Third-party authority.** Don't advertise bacon. Get doctors to recommend a hearty breakfast.
- **Make it feel like the buyer's own idea.** Don't sell pianos. Make music rooms fashionable, and the piano follows.
- **Narrow the options.** People can't evaluate everything, so whoever narrows the menu has power. This is exactly where defaults and decoys get their strength.

*Is Bernays right that some "invisible government" of opinion is unavoidable in a big society?*

**My view:** Partly yes. In a big society nobody can check everything, so someone always narrows the picture. But that doesn't make it harmless. It is almost always the people in power who decide what gets amplified, and it works in rich democracies, not just dictatorships. What has changed is that the media now makes every problem *your* problem. The brain isn't built to handle the world's emergencies in real time, and the guilt of not caring enough becomes a lever. So some invisible government is unavoidable, but how much power you hand it depends partly on what you choose to pay attention to.

### 2.3 Lippmann and Plato: the picture in our heads
Lippmann's key line is that "we define first and then see". We meet most of the world second-hand, through reports, and our stereotypes decide what we notice. Plato's cave makes the same point as a story: whoever controls the shadows controls what the prisoners think is real. Both ideas feed the confirmation-bias part of the simulation (Section 4.4).

### 2.4 Machiavelli: appearance over reality
Machiavelli advised that a ruler need not *be* good, only *appear* good, because "every one sees what you appear to be, few really know what you are". Section 6.3 shows a modern example of image management in exactly this sense.

*Was Machiavelli describing rulers, or advising them?*

**My view:** I think he was describing it, and it still holds, which is why it matters. Online, appearing good often beats being good: people who fake, perform or even play dumb tend to win, because the audience only sees the surface. Celebrities posting a black square and moving on is Machiavelli in practice. One correction: appearance alone doesn't last forever. People with a real skill survive scandals because they keep delivering that skill, so reality catches up, just slowly.

---

## 3. What experiments show

### 3.1 The main techniques
| Technique | What it is | Key study (status) |
|---|---|---|
| **Default** | One option is pre-selected | Johnson & Goldstein 2003: in an online experiment with 161 people, donation was "about twice as high" when donating was the default: about 82% with opt-out, 79% with no default, and 42% with opt-in ✔ |
| **Decoy** | Add a worse version of the option you want chosen | Huber, Payne & Puto 1982: about +9% on average for the target (from summaries; original not read). ⚠ Often fails to replicate: Yang & Lynn 2014 (11 of 91 attempts); Frederick, Lee & Baskin 2014 found no attraction effect across 19 studies with realistic products |
| **Social proof** | "Most people chose this" | Muchnik, Aral & Taylor 2013: one fake up-vote made positive ratings 32% more likely (checked) |
| **Herding** | Seeing others' choices makes outcomes unpredictable | Salganik, Dodds & Watts 2006, 14,341 participants (checked) |
| **Repetition** | Hearing a claim again makes it feel true | Hassan & Barber 2021: rises on a log curve, biggest jump at the second exposure (checked) |
| **Scarcity and urgency** | "Only 2 left", "ends in 10 minutes" | Worchel, Lee & Adewole 1975 (*JPSP* 32:906): cookies from a jar that went from 10 to 2 were rated more desirable ✔ (via summaries) |
| **Authority** | An expert or famous person endorses it | Milgram 1963 (obedience, not choice); Bernays's methods |
| **Stacked "dark patterns"** | Several tricks combined on one website | Luguri & Strahilevitz 2021: sign-ups 11.3% → 25.8% (mild) → 41.9% (aggressive) (checked) |
| **Prebunking** | Learning the tricks in advance | Roozenbeek & van der Linden 2019: fake headlines rated about 21% less reliable after playing *Bad News* ✔. ⚠ A reanalysis argues players became more sceptical of *all* news rather than better at telling true from false (Modirrousta-Galian & Higham 2023) |
| **Corrections** | Fact-checks after exposure | Walter & Tukachinsky 2020 meta-analysis: corrections reduce but don't erase misinformation (checked) |
| **Personal stories** | One vivid case instead of statistics | Fagerlin, Wang & Ubel 2005: patient anecdotes changed treatment choices even when correct statistics were given (41% vs 20% chose bypass surgery, depending on the anecdotes) ✔ (via abstract) |
| **Fear appeals** | "Something terrible will happen unless…" | Tannenbaum et al. 2015 meta-analysis (127 papers, about 27,000 people): fear appeals work, with a small effect (d = 0.29), strongest for one-time actions; no backfire on average ✔ |

Even the most famous studies have their own debates. Later work on Milgram's archives found that many participants doubted the set-up, and results varied a lot between versions (Perry 2013; Haslam & Reicher 2012) **[CHECK]**. Conformity in Asch-style tests is real but smaller in later replications and varies by culture (Bond & Smith 1996) **[CHECK]**.

### 3.2 An important counterpoint: persuasion is often weak
It would be wrong to say people are puppets. Large studies of election campaigns find **tiny or zero** average effects of ads and canvassing on how people vote (Kalla & Broockman 2018; Coppock, Hill & Vavreck 2020). Mercier (2017) argues that people are good at rejecting messages that clash with what they already believe or come from sources they don't trust.

Persuasion looks strong in other settings: when one source controls the information, as with Nazi radio (Adena et al. 2015) or Russian TV in Ukraine (Peisakhin & Rozenas 2018), and when the message fits what listeners already believe.

**How to fit these together:** this paper's argument is that the tricks work best when:
1. people don't care much which option they pick;
2. they are rushed;
3. they have no competing information.

Product choices, app settings and sign-up forms often meet all three conditions. A vote for president usually doesn't. The rule-based simulation *cannot* test this yet, because its default rule ignores how much people care (Section 4.6). The AI-people experiments add a fourth condition: **4. the message comes through someone they trust** (Section 11).

**My view:** My first thought is that I think more about choices that affect my future, the long-term ones, and less about everyday choices like what to eat. I think most people work this way, and we all know it. But that is exactly where big corporations and political campaigns come in: they use it to push us towards things we don't want or need. So I think this is a research question in itself.

---

## 4. The rule-based simulation

*Code: `simulation/rule_based/sim.py` (standard Python). Interactive page: https://claude.ai/artifact/7YdisdyhbkTPFM8a3LQ33g. Full assumptions: `simulation/rule_based/README.md`.*

### 4.1 How it works
**The people.** We create 1,000 simulated people. Each has four traits:
- **taste:** how much they really prefer A over B. On average zero, so left alone about 50% choose A.
- **thinking style:** from "goes with gut" (0) to "thinks everything through" (1).
- **conformity:** how much they care what others do.
- **trust:** how much they trust experts.

**The choice.** A person picks A with a probability that depends on their taste plus any push from the manipulator. Careful thinkers with time to think give the push less weight. Pushes level off when stacked, because attention is limited.

**The tricks.** Each trick's strength was tuned so its effect lands near the real experiment in Section 3.1. Three are guesses or only loosely tuned:
- the authority trick, because no clean benchmark was found;
- the rule that urgency reduces thinking;
- scarcity, because Worchel's cookie study measured how *desirable* people rated the cookies, not what share chose them.

**The runs.** Each condition is run 100 times with fresh random people. We report the average and the range of the middle 95% of runs.

### 4.2 Single tricks and stacking
| Condition | Chose A | Change |
|---|---|---|
| No tricks | 49.9% | – |
| Default (A pre-selected) | 71.0% | +21.1 |
| Authority ("doctors recommend A")* | 60.9% | +11.0 |
| Scarcity and urgency | 60.4% | +10.5 |
| Repetition ×5 | 58.9% | +9.0 |
| Decoy | 58.0% | +8.1 |
| Fake popularity (100 fake likes) | 55.9% | +6.0 |
| **Default + decoy + fake likes + repetition + scarcity** | **87.1%** | **+37.2** |

\*Not tuned to a real experiment.

**Findings:**
- The default is the strongest single trick. When B is pre-selected instead, only 28.8% choose A, a 42-point swing from who controls the default (in the real online experiment with 161 people, the paper's text confirms donation was "about twice as high" with opt-out; the figures were about 82% with opt-out, 79% with no default and 42% with opt-in ✔).
- Stacking adds up, but less than the sum: 21 + 8 + 6 + 9 + 11 = 55 points if they simply added, but the real total is 37. The real dark-patterns study found +31 (it started from a much lower sign-up rate, 11%, so this is a rough comparison only).

### 4.3 Repetition and fact-checks
| Times repeated | Chose A | After a fact-check |
|---|---|---|
| 0 | 49.9% | 49.9% |
| 1 | 53.7% | 51.4% |
| 2 | 55.8% | 52.3% |
| 5 | 58.9% | 53.8% |
| 20 | 63.1% | 56.3% |

The first few repeats do the most. A fact-check cuts the effect by about 60% but doesn't erase it. The 60% is an assumption chosen to match the direction of the research, not its exact size.

### 4.4 Networks, echo chambers and confirmation bias
In a friendship network, 5% of people are influencers who strongly push A, and everyone gradually moves toward their friends' views.

| Network | Chose A | How spread out beliefs are | Friends who disagree |
|---|---|---|---|
| Mixed friendships | 62.3% | 0.44 | 13.6% |
| Echo chambers | 61.2% | 0.82 | 9.9% |
| Mixed + confirmation bias | 50.1% | 0.67 | 31.7% |
| Echo chambers + confirmation bias | 50.3% | 0.99 | 5.9% |

This is the most surprising result. Confirmation bias, meaning people ignore friends whose views are too different, **protects the crowd from the influencers**: the share stays at 50%. But it also **keeps people divided**. With echo chambers plus confirmation bias, beliefs are the most spread out of all four settings, and almost nobody hears disagreement from friends.

Lippmann's "we define first, then see" turns out to be a double-edged sword: it is both a shield against manipulation and a wall against agreement. This kind of model, where people ignore views too far from their own, comes from the opinion-dynamics literature (Deffuant et al. 2000; Hegselmann & Krause 2002). Echo chambers follow the well-known tendency to befriend people like ourselves (McPherson, Smith-Lovin & Cook 2001).

**But the shield depends on how extreme the influencers are.** In the table above, influencers sit far outside everyone's tolerance, so they are ignored almost automatically. When they are made milder (20 runs each):

| How extreme the influencers are | Chose A, no confirmation bias | Chose A, with confirmation bias |
|---|---|---|
| Very extreme (the setting above) | 62.0% | 50.0% |
| Extreme | 58.4% | 50.6% |
| Moderate | 56.4% | 51.4% |
| Mild | 54.1% | 52.3% |

A standard textbook version of the model (NDlib's Deffuant model) shows the same pattern more strongly: with confirmation bias, extreme influencers reached 49.9% and mild ones 61.3%. **So against people with confirmation bias, the winning strategy is to sound close to them.** This matches a WTF guest's description of the mind as an immune system that only lets in ideas close to what it already believes (Section 6.9). The effects in my own model are small, so the safe claim is "sounding moderate gets a little further".

*Is confirmation bias a flaw or a defence?*

**My view:** Both. Sorting people and ideas into boxes isn't evil; the world is too complex and the brain would overload without shortcuts. In that sense it is a defence, as the simulation shows. But the same shortcut makes stereotypes and political tribes feel natural. A viral clip works because it confirms what you already believe but can't prove: nobody cares about statistics, but a video feels real. And when society says one kind of judging is wrong, the shortcut doesn't disappear; it moves to a new label, such as which party someone votes for. It protects you from far-off ideas but locks you into the box you started in.

### 4.5 Who is affected, and what protects people
**By thinking style, all tricks on:**
| Group | No tricks | All tricks |
|---|---|---|
| Gut deciders | 50.0% | 90.2% |
| Mostly gut | 49.8% | 88.1% |
| Mostly careful | 50.0% | 86.2% |
| Careful thinkers | 49.4% | 84.2% |

**Protections against the stacked attack:**
| Protection | Chose A |
|---|---|
| None | 87.1% |
| Prebunking (learned the tricks first) | 85.0% |
| Slow down and think | 73.1% |
| Both | 71.2% |

**A check against real-world data:** Sander van der Linden, who designed the prebunking game in our benchmarks, says that in lab simulations prebunking can raise people's resistance by about 60%. With a 30-second YouTube ad "in the wild", it's closer to 10% (APA *Speaking of Psychology* podcast). The model's weak prebunking effect matches the real-world end of that range.

Careful thinkers are only a little safer. In this model, that's because urgency takes away their thinking time. Slowing down works much better than prebunking, because it brings their careful thinking back. Even both protections together leave 71%, mainly because a pre-selected default still works on people who never look.

### 4.6 Strong preferences resist, but not fully
To link back to Section 3.2, we split people by how strongly they prefer one option:

| Group | No tricks | All tricks |
|---|---|---|
| Strongly prefer B | 10.6% | 66.7% |
| Mildly prefer B | 34.2% | 84.0% |
| Mildly prefer A | 65.9% | 94.6% |
| Strongly prefer A | 88.7% | 98.8% |

People who strongly prefer B still move the most in points (+56, against +50 for those who mildly prefer B). That is unrealistic, and it is caused by the default rule, where some people "never look" however much they care. In reality, people who care strongly would probably look. **This is a limitation:** the model likely overstates how much tricks move people with strong preferences. Version 3 should make "how likely you are to look" depend on how much you care.

### 4.7 Robustness: what if my guesses are wrong?
Each of nine assumed strengths was halved, then increased by half, one at a time (18 tests). The four main findings held in **all 18 tests**:
1. Stacking beats any single trick by 10+ points.
2. Slowing down protects more than prebunking.
3. Careful thinkers are only a little safer (gap under 10 points).
4. The default is the strongest single trick.

Two caveats:
- The headline "all tricks" number depends mostly on one guess, how fast pressure saturates. It ranges from 81% to 91%, so the safe claim is "roughly 80–90%".
- The size of the gap between gut and careful thinkers depends on the urgency guess (2 to 9 points).

**A harder test (SALib, 1,408 combinations, all nine guesses changed at once):**
- "Slowing down beats prebunking" and "the default is the strongest single trick" held in **100%** of combinations.
- Stacking beat every single trick in all combinations, and by 10 or more points in 95%. The safe claim is "usually by 10–20 points".
- "Careful thinkers are only a little safer" held in only **88%**, because it depends on the urgency guess. It is therefore an open question, not a finding.
- The AI-people experiments disagree in an interesting way: AI people told to be "very careful" showed no bias at all (Section 5.2).

---

## 5. A second simulation: AI people

*Code and data: `simulation/ai_people/`. Each topic folder has `RESEARCH.md` (the evidence the situations were built from), `PREDICTIONS.md` (written and saved to git **before** any data) and `RESULTS.md`.*

### 5.1 Why a second kind of simulation
The rule-based model in Section 4 can only show what its own rules allow: every person reacts to a trick in the way I programmed. To get closer to real reasons, the second simulation uses **AI people**.

**How it works:**
- Each AI person is a separate, fresh call to an AI language model (Claude Haiku), with no tools and no memory of other people. It is not told it is in an experiment.
- It gets a short life story: age, city, income, job, decision style (from "goes with gut" to "researches everything"), how much it trusts ads or doctors, and how much relatives' opinions matter.
- It then reads a realistic choice and answers in three parts: **CHOICE**, a yes/no follow-up (a loan, a permission, "is this price fair?") and a **REASON** in its own words.
- **Every person sees every version of the situation** (from "no trick" to "all tricks plus disclosure"), each in a separate call. The order of the options is shuffled, so the answer isn't driven by which option comes first.

**This method is new and has known problems.**
- AI models can match the *direction* of human results while getting the *size* wrong (Hewitt et al. 2024).
- They tend to assume people are more rational than they are (Liu et al. 2024).
- They can flatten real differences between groups (Wang et al. 2025).

So before using AI people on new topics, I tested them on three classic experiments with well-known human results.

### 5.2 Check: do AI people behave like humans on classic experiments?
30 AI people did three classic tests, set in Indian situations (179 usable answers).

| Experiment | AI people | Humans | Same direction? | Same size? |
|---|---|---|---|---|
| Framing ("300 jobs saved" vs "600 jobs lost") | gap of 13 points | gap of about 50 points (Tversky & Kahneman 1981) | ✅ | ❌ much smaller |
| Default (organ-donor box ticked vs unticked) | 17% → 55% (gap 39) | 42% → 82% (gap 40) (Johnson & Goldstein 2003) | ✅ | ✅ |
| Sunk cost (paid vs free cricket ticket, rainy day) | 3.7 vs 3.1 on a 1–9 scale | paid > free, small effect | ✅ | 🟡 similar |

**What this means:**
- **AI people got the direction right in 3 of 3 tests, but the size right in only 1.** So all AI-people results in this paper are reported as **directions and rough strengths, never as exact human percentages.**
- **AI people told to be "very careful" showed no bias at all**, which real careful people don't manage. So careful AI people probably underestimate real human bias.
- **All three of my written predictions were wrong in some way.** Writing them down first is what makes that visible.

### 5.3 How each topic experiment was built
**Research came first:**
- News investigations, regulator reports, court cases and papers were collected for each topic before any situation was written.
- The situations use real prices and real sales lines, e.g. the agent's "PR no problem, visa guaranteed" from a CBC hidden-camera investigation, and the ₹16 lakh Fortis dengue bill.

**Then the same steps every time:**
1. **Predictions written and saved before any data.**
2. **A small pilot** (8 people per situation).
3. **Three checks:**
   - Do the answers parse?
   - Is the "no trick" version stuck near 0% or 100%?
   - Do the answers sound in character?
4. **Only then, extra batches of new people.**

**Four times, in the first three topics, the pilot failed the "stuck near 0%" check:**
- **What went wrong:** the cheap option had been made unrealistically easy. Examples: a government college with no downsides, "back pain slowly getting better", "relatives may lend you money in 3 days".
- **The fix:** each time I added a realistic downside taken from the research, wrote the change down *before* re-running, and left the predictions unchanged.

**Reading the tables:** a row starting with "+" adds one thing to the basic version (in the university tables, to the row above it). "All tricks" rows combine them.

**Size:** 14–20 AI people per situation in the first three topics (24–48 in the last five topics), each seeing every version, so **one person moves a percentage by 2–7 points** (and by about 6 points within a group of 16). Small differences mean nothing; only large, consistent ones are reported as findings.

---

# Part 2: How choices are made for us

*Who uses these shortcuts, and how: first the tricks as they appear in real cases, then four areas of life (politics and power, health, money, and education), each with research and an AI-people experiment.*

## 6. The tricks in real life

*Sources: `sources/case_reports/1_trump.md` to `sources/case_reports/5_education_system.md`, built from transcripts of 44 of 70 WTF episodes and 111 of 182 Predictive History videos. Each claim links to a timestamp in the reports. Cases are grouped by technique, not by person.*

**How the cases were found:** transcripts were searched for keywords (for example "default", "monopoly", "narrative", "doctor", "fear") and the matching passages were read. Not every episode was read in full. This means the cases were selected, not sampled, so they can show that a technique is used but not how common it is (Section 13).

### 6.1 Repetition and familiarity
- **Mankind Pharma's extra second.** India does not allow prescription drugs to be advertised to the public. According to a guest on WTF ("Pharma"), Mankind ran ads for its over-the-counter products and held its company logo on screen for over a second instead of the usual half-second, so the name was familiar before its medicines reached each region. This is the mere-exposure effect (Zajonc 1968) used to get around an advertising ban.
- **Simple lines, repeated.** A WTF guest describes Trump's habit of repeating very simple phrases and says online creators copy it so that audiences tie a few words to them. Le Bon described exactly this in 1895.

### 6.2 Authority and trusted messengers
- **The doctor as the channel.** A pharma guest on WTF says a large share of a drug's price pays for medical representatives who visit doctors. Because patients can't be targeted directly, the doctor becomes the channel. This is Bernays's "get the doctors to say it" in its modern form. Studies link industry payments to doctors with more prescribing of the paying company's drugs (DeJong et al. 2016 ✔: even one industry-paid meal was associated with more prescribing of the promoted brand in US Medicare data; an association, not proof of cause). In India, the tax department alleged in 2022 that the makers of Dolo-650 gave doctors freebies worth about ₹1,000 crore; the Supreme Court called it a "serious issue" (an allegation, not a finding). The AI-people experiment in Section 8.1 measures this channel directly: the same fear message worked when a doctor said it and failed when an ad said it.
- **The self-experimenter.** Bryan Johnson, who reportedly takes about 100 pills a day and points people to his website, seems credible because he tests everything on himself. A doctor on the same panel says parts of the regimen have "no proof". This makes a good case of authority from personal commitment rather than expertise.

*Who did I find more convincing, Johnson or the doctor?*

**My view:** Who is more convincing: Bryan Johnson, a man who wants to outlive us all, or a PhD-holding, med-school-graduate doctor? Bryan, of course. People aren't convinced by how educated you are; they're convinced by who you are and how you talk to them. But if you ask me whose advice I'd take on which medicine to take, it's the doctor, of course. So being convincing and being the right person to trust are two different things.

### 6.3 Appearance and image management
- A serving UAE minister tells a large audience that manipulators "don't survive for long", then says no member of Dubai's ruling family has ever "put on an act". Whatever the truth, a government minister vouching for his own rulers' sincerity is image management in Machiavelli's sense, and outsiders can't check it.

### 6.4 Framing: the same fact, different words
- **"Where does choice end and monopoly start?"** PhonePe argues against a cap on its market share by describing its dominance as customers freely choosing it.
- **"I wouldn't call it a monopoly, I'd say they are very competitive."** A guest's answer to a question about a battery company.
- **"National security."** A pharma guest calls fear about dependence on Chinese ingredients "a narrative I don't believe in".

In all three, the wording changes how the same fact feels (Tversky & Kahneman 1981).

### 6.5 Defaults and owning the menu
- **"Your moat becomes distribution."** Nikesh Arora says that over time, consumer companies win by owning distribution, such as the shelf, the app store or the habit, even when the product "doesn't stay as good".

This is the business version of the default effect: if you are already the pre-selected option, many people never look further. The simulation's strongest single trick (Section 4.2) is exactly this.

### 6.6 Fear, anger and attention
- WTF guests (Nas Daily, Yuval Noah Harari) argue that engagement-driven algorithms reward anger. Research supports this: each moral-emotional word in a tweet raised retweets by about 20% (Brady et al. 2017, 563,312 tweets ✔).
- Jiang Xueqin argues that "the game is not to manipulate people but to distract them". This matches research on governments that flood social media with distraction instead of arguing (King, Pan & Roberts 2017).

### 6.7 A persuader studied in action: a YouTube prophet
The *Predictive History* channel is useful as a **case study of persuasion techniques**, not as a source of facts:
- **Advertising his hits:** he lists his successful predictions and stays silent on the misses (hindsight bias).
- **One test set far in the future:** "if Trump doesn't get a third term, ignore me". It sounds testable, but it can't be checked for years.
- **"Just connecting dots":** a chain of loose links between people, the pattern-seeking that predicts conspiracy belief.
- **Personal stories:** stories lower a listener's guard (narrative transportation).
- **Hints of secret knowledge.**

⚠ **Warning:** the channel also repeats known antisemitic and "replacement" conspiracy tropes, sometimes with the disclaimer "I'm not saying this as an anti-Semitic comment". These are recorded in Report 4 as examples of how prejudice is packaged, **never as fact**.

*Why do millions watch this channel?*

**My view:** People drawn to politics and big-picture theories want certainty: they want the world to work like a maths equation. A channel that "connects the dots" sells that certainty, and it makes the listener feel smart, one of the few who see the truth. Marketing works by selling what people feel they lack, and this sells the feeling of understanding. The same need is why grievance and hate content pays so well online.

*What did I find convincing before I knew the techniques?*

**My view:** At first I was hooked. After the first video I thought, "wow, this guy knows something", and after a few more, "he really knows his stuff". I was crazy about the channel for a while. But the more I watched, the more I noticed he was repeating the same things again and again, just talking around them. Now when his videos show up in my feed I skip them; I can't stand them. Sometimes, in the middle of something, I still remember him and think he was right about something. I also noticed he goes easy on topics he is personally attached to. He is clearly religious, and in the video about Jewish people he called them good people and, in the next sentence, said they were egoistic. Saying something bad and immediately moving on to the next topic showed me he wasn't being honest. So for me it works like this: the first time you consume something, it feels perfect. Consume the same thing again and again and it gets boring, and then it starts to feel gross.

### 6.8 Institutions: the belief that the race is fair
- In a WTF conversation, Ruchir Sharma argues that capitalism doesn't need equal outcomes, but it does need a *feeling* of equal opportunity.
- Research finds that more unequal countries believe *more* strongly in meritocracy (Mijs 2021, 25 years of survey data ✔).
- Children from the richest 1% of families are more than twice as likely to attend Ivy-Plus colleges as middle-class children with the same SAT/ACT scores, mainly because of legacy preferences, non-academic ratings and athlete recruitment (Chetty, Deming & Friedman 2023 ✔).

This is a large-scale "default" too: a belief everyone grows up with and rarely examines.

*Is India's school and exam system the problem?*

**My view:** India's system is actually an interesting one, and the system itself is good. A lot of people say the system is messed up and society is bad because of the system. I don't agree: the system is fine, the people running it are the problem. CBSE offers a huge number of subjects (dozens of academic electives plus around 40 skill subjects; I had heard 96, which I could not confirm) [CHECK: CBSE Senior School Curriculum 2025–26]. But schools only give us PCM, PCB, commerce with maths, commerce, humanities with maths or humanities. They don't have the infrastructure or the capability to offer so many options. Some very good schools give real choice, but even big chains like DPS mostly give PCM and PCB, and then add psychology like it matters. So the board gives the choice on paper, and the school decides what we actually get.

### 6.9 Platforms and AI: the people who build the machines explain them
*(Added 6 Nov 2026 from WTF Ep 2 "Social Media" and Ep 4 "ChatGPT"; see `sources/topic_notes/`.)*
- **The business model.** A social-media founder describes "a vicious cycle of a dopamine hit at both ends": likes keep the user coming back, and every extra minute earns the platform ad money. The goal is time spent, not good choices.
- **Envy and negativity are rewarded.** A creator calls envy "the fuel for social media" and admits that a negative comment on a popular page attracts likes from other envious people. This is the platform version of Le Bon's point that crowds reward extreme feelings.
- **Top-down growth.** New platforms recruit influencers and ministers first, and the public follows. This is Bernays's 1928 "key men" method.
- **AI-tailored persuasion.** In 2023 a guest compared the mind to an immune system that rejects ideas too far from its beliefs. He predicted that ChatGPT would learn "a specific set of words" to fit any message inside that tolerance. This is exactly the confirmation-bias mechanism in Section 4.4, and why the simulation's result (confirmation bias protects against influencers) could break if messages are tailored to each person. Recent studies are mixed ✔. In debates, GPT-4 given basic personal data about its opponent was more persuasive than a human 64% of the time (Salvi et al., *Nature Human Behaviour* 2025). But GPT-4 messages tailored to people's demographics and politics were *not* more persuasive than generic GPT-4 messages (Hackenburg & Margetts, *PNAS* 2024, 8,587 people). AI persuades, but the "perfect words for each person" effect isn't proven yet.
- **Health halos.** On WTF Ep 6, a guest calls 20 years of "wine is good for you" marketing "absolutely bogus". Wealthy, intelligent guests admit to taking supplements without knowing whether they work, using the "can it do any harm?" logic that a doctor on another episode criticised. Careful thinkers aren't immune when the stakes feel low.

*If an AI finds the exact words that move you, is that persuasion or manipulation?*

**My view:** It becomes manipulation when the words are chosen to please you rather than to be true or useful. Something made to be liked by everyone, or tuned to be liked by *you*, can only ever be liked; it can't really challenge you. Even if the conclusion is true, you accepted it because it fit inside your box, not because you understood it. My test: would you still agree if the same point came in words you dislike?

### 6.10 Balance check
The cases come from people across the spectrum: Trump supporters (Chamath Palihapitiya), centre-right leaders (Christopher Luxon), an anti-elite commentator who is hard to place on left or right (Jiang), business leaders, a Gulf government minister and pharma executives. Manipulation is not a left or right habit. But this list still leans one way, because of who appears on these two channels: it has no clear case from the left and no Indian political case from either side.
- **One technique used by all sides:** pre-election "freebie" promises (cash transfers, free electricity, free devices) are made by almost every Indian party. They fit "a gift that creates a debt" in Section 7.2.
- **The same fraud, framed by party:** in a 2026 video, the investigator Coffeezilla shows US officials calling California the "kingdom of fraud" under its Democratic governor while describing Florida, under a Republican governor, as "very well-run, despite elements of fraud", even though the video documents large fraud in both states. He also criticises pardons and clemency for healthcare fraudsters granted by both Trump and Biden.

- **Tested directly:** in the AI-people politics experiment (Section 7.3), supporters on both sides of each rivalry in eight countries showed the same label effect, with the same size on each side.

*Did I notice any bias in which cases I found most interesting?*

**My view:** I can't answer this, and I don't think anyone can. If I knew where I was biased, I wouldn't be biased there anymore. And if I chose to be biased about something on purpose, that would be a choice, not a blind spot. So when someone asks "where are you biased?", there's no honest answer: if you can really see your bias, either it isn't strong enough to matter, or it isn't a bias at all.

---

## 7. Politics and power: from old rulers to today

### 7.1 Old rulers' tricks, and which ones survive
*(From `sources/topic_notes/past_rulers_manipulation_notes.md`, 11 cases researched on 16 Nov 2026. Each uses what historians generally agree on, and notes where a popular story is disputed. Section 7.2 adds earlier cases from Rome, Greece and the early Church.)*

Rulers needed people to obey, fight, pay and believe long before there were advertisements or algorithms. The cases below cover more than 3,000 years and several continents, and the same few moves keep coming back.

| Ruler or state | What they did | What historians say | The move | Still used today? |
|---|---|---|---|---|
| **Ramesses II**, Egypt (about 1274 BC) | Carved the Battle of Kadesh on temple walls as his personal, god-like victory | The battle was a **stalemate**; the Hittites kept Kadesh, also claimed victory, and later signed one of the oldest known peace treaties | Claim victory and repeat it in stone | ✅ Both sides "win" every war in their own media |
| **Ashoka**, India (3rd century BC) | Edicts on rocks and pillars across the empire, including Rock Edict 13's remorse for the conquest of Kalinga | In **Kalinga itself**, the remorse edict was **left out**, and local officials got instructions on order and justice instead [CHECK in a scholarly edition] | One ruler, a different message for each region | ✅ Targeted ads (Section 9.1) |
| **Qin and Han**, China (213 BC onwards) | Qin destroyed books it saw as dangerous; the Han, who replaced it, wrote Qin's history | Book destruction happened; the famous "burying the scholars alive" is **doubted** (written a century later by the next dynasty) | Control the texts; the winners write history | ✅ Deleted posts, rewritten textbooks |
| **Imperial China's exams** (about 1000–1905) | Officials chosen by exams on the classics | They broke up old aristocratic networks, so elites competed for the emperor's favour (Wang 2022, debated) | Make the only ladder to status run through the ruler | ✅ The high-stakes exam and coaching race (Section 10.1) |
| **Augustus**, Rome (27 BC–AD 14) | Said he had "restored the Republic"; his own account (*Res Gestae*) never names his rival Mark Antony | He kept the old names while holding the army, provinces and treasury | Keep the labels, change the substance; leave rivals out | ✅ Elections and courts kept in name only |
| **Jahangir**, Mughal India (about 1618) | A court painting shows him embracing the Shah of Persia, towering over him | The two **never met**; the painting "manipulated symbols of sovereignty" (Smithsonian) | Show an imagined event as real | ✅ Staged photo-ops, edited and AI-made images |
| **Napoleon**, France (1796–1815) | Wrote his own army bulletins; commissioned heroic paintings; closed most newspapers | Soldiers said "to lie like a bulletin"; he crossed the Alps on a mule, not a rearing horse | Make your own myth and control the channels | ✅ Personal media teams, hero films (Section 7.5) |
| **British India**, Vernacular Press Act (1878) | Censored newspapers in Indian languages only; English papers were exempt | Repealed in 1882; the 1910 Press Act let the government seize presses | Censor the language the masses read | ✅ Shutdowns and broad "fake news" laws |
| **Stalin**, USSR (1930s) | Had executed officials, such as Nikolai Yezhov, painted out of photographs | Well documented (King 1997, *The Commissar Vanishes*) | Erase people from the record | ✅ Deleted posts, AI image editing |
| **Nazi Germany** (1930s) | Took over radio | The best causal study: radio helped the Nazis most where antisemitism was already high, and backfired where it was low (Adena et al. 2015) | A new mass medium plus existing hatred | ✅ Feeds that serve people what they already lean towards |

**Which tricks survived?** All of them. The **tools** changed: stone, paintings, newspapers, radio, film, then feeds. The **moves** stayed the same:
1. **Leave things out.** Antony disappears from Augustus's account, Yezhov from the photograph and the remorse edict from Kalinga. The Pentagon removes scenes from films today (Section 7.5).
2. **Repeat the hero story.** Ramesses on temple walls, Augustus on coins, Napoleon in paintings. Le Bon's affirmation and repetition (Section 2.1) were in use 3,000 years before he wrote them down.
3. **Control the channel.** Who may print, broadcast or teach, from the Qin book bans to the Vernacular Press Act.
4. **Tailor the message.** Ashoka sent a different message to Kalinga 2,200 years before targeted ads.

**What is new is speed, precision and measurement.** Ashoka could vary his message by region; an app can vary it by person, test a thousand versions a day and keep the one that works. Tristan Harris's point is the same (Section 7.2): there was no team of engineers on the other side of a stone pillar.

**What the best evidence says, then and now:**
- The strongest studies of mass propaganda, Nazi radio (Adena et al. 2015) and a Chinese state film (Yao 2024), agree: **propaganda mostly strengthens what people already lean towards, and can backfire on sceptics.**
- That fits Section 3.2 ("persuasion is often weak"), and the AI-people results in Sections 7.3–7.5: party supporters judged a policy by its label, and fake accounts moved only the undecided.

**Two cautions:**
- **Even admired rulers managed their image.** Ashoka is rightly admired for tolerance; the point is not that every ruler was a villain, but that image management is close to universal.
- **Several popular stories are exaggerated** ("burying the scholars", Napoleon's horse). Section 6.10's balance check applies to history too: a story that sounds too perfect usually needs checking.

*Which old trick works better today?*

**My view:** Making a group less than human. War propaganda ("savages, barbarians") and today's online hate accounts use the same move, and today it pays, because outrage is rewarded with attention and attention is money. It works better now because a vivid clip spreads faster than any statistic, and one clip of one person feels like proof about a whole group. The second trick that works better today is guilt: being shown every tragedy in the world, all day, makes people anxious and easy to steer.

### 7.2 Then and now: the same moves, 2,000 years apart
*(Added 6 Nov 2026 from five Predictive History lectures on ancient history; see `sources/topic_notes/ph_old_history_notes.md`. The history column uses what historians generally agree on, not only the lecturer's interpretation.)*

| The move | Then | Now |
|---|---|---|
| **A gift that creates a debt** | Caesar's will gave every Roman citizen cash and opened his gardens as public parks; his heir borrowed money to pay it (44 BC) | Pre-election cash promises, "free" product tiers, pharma gifts to doctors (Report 2) |
| **Martyrdom flips opinion** | After Caesar's murder, Romans felt guilty for doubting him, and his myth won | Attacks on a leader turning into sympathy (Report 1) |
| **Rewrite the school text** | Augustus backed Vergil's *Aeneid* to replace Homer in Roman schools, teaching obedience over liberty | Curriculum fights in many countries; Bernays on winning schools (1928) |
| **A face on every coin** | The imperial cult put the emperor's image on statues and coins across the empire | A leader's face on billboards, apps and scheme posters (mere exposure) |
| **One symbol, two audiences** | Alexander was hailed "son of Zeus-Ammon", sacred to Greeks and Egyptians at once | Messages built to please several groups at once |
| **Recruit the patron, get the network** | Early bishops were local aristocrats who brought their clients with them | Influencer-first platform growth (WTF Ep 2); Bernays's "key men" |
| **Religion or ideology as glue, dissent as heresy** | Constantine backed one church; "orthodoxy" made other views heresy | Labelling critics "anti-national" or "traitors", from any side |
| **Entertainment builds identity** | Athens' state theatre festival, paid for by the rich, taught citizens to be democrats | Films, sport and streaming as "unconscious carriers of propaganda" (Bernays) |
| **The crowd punishes uncomfortable truth** | Euripides' *Trojan Women* (415 BC), staged after Athens' massacre at Melos, lost the prize | Self-criticism punished online; "rally round the flag" |

**What changed is the speed and the precision, not the moves.** Tristan Harris (TED 2017) puts it in one line: when people gossiped on the phone in the 1970s, there weren't "a hundred engineers on the other side of the screen who knew exactly how your psychology worked".

*Which "then vs now" pair surprised me most? Is there any move today with no ancient version?*

**My view:** The one that surprised me most is "the crowd punishes uncomfortable truth". Euripides showed Athens its own massacre and lost the prize, the same city that later sentenced Socrates to death. People say they want the truth, but the person who only tells the truth gets pushed out, then and now. As for a move with no ancient version, I don't think there is one. Everything that happened in the past repeats itself in a new coat of paint. The only real difference is precision: Alexander built one symbol to please two audiences, while an algorithm can now build a different message for every single person and test it on millions before you see it. That isn't a new move, it's the old move with no limit on how many times it can be tried.

### 7.3 World politics: the same policy under different party labels
*(336 decisions; 48 AI people in 8 countries: India, the USA, Brazil, the UK, Poland, Nigeria, Turkey and South Korea. In each country there were supporters of two rival parties and people with no party.)*

**What real experiments show.**
- People often follow their party's label more than a policy's content. This has been found in the USA (Cohen 2003; Barber & Pope 2019), Britain, Hungary and Poland (Brader & Tucker 2012), and Brazil (Samuels & Zucco 2014). In Denmark, when two parties suddenly reversed their position on welfare cuts, their voters' opinions followed within weeks (Slothuus & Bisgaard 2021).
- The same reality looks different through the party. In Greece in 2025, 71% of governing-party supporters said the economy was good, against 9% of everyone else (Pew Research Center 2025).
- Fact-checks correct beliefs without changing support (Nyhan et al. 2020).
- I found no experiment in India that swaps the party label on the same policy.

**The test.** Every AI person rated one invented policy with no obvious "side" (six months of paid community work and job training for every 18-year-old) on a 1–7 scale. The words stayed the same; only the proposer changed.

| Who proposed it | Party supporters | People with no party |
|---|---|---|
| "A group of economists" | 5.0 | 4.4 |
| **Their own party** | **5.5** | 3.9 |
| **The rival party** | **2.9** | 3.8 |
| Own party, in a rally style ("the elites don't care… jobs, jobs, jobs") | 5.6 | 3.5 |
| Own party + an independent fact-check of its claim | 5.3 | 3.7 |
| Own party + "two years ago your party called this idea 'forced labour'" | 5.0 | 3.4 |

**Findings:**
- **The label decided the rating.** All 32 supporters rated their own party's version higher, in all 8 countries and equally on both sides of each rivalry. *"It's a PT idea, so I start out suspicious"* (a PL supporter, Brazil); *"PT proposed it, so I'm with it"* (a PT supporter, Brazil).
- **Disliking the rival mattered far more than liking one's own side.** Against the neutral version, the own-party label added 0.5 points and the rival label took away 2.1. This is the "negative partisanship" that Samuels & Zucco describe.
- **People with no party didn't follow the labels**, but they liked the policy less whenever any party's name was on it.
- **Speaking style added almost nothing.** The rally-style speech scored the same as the plain one. Who speaks mattered; how they speak barely did.
- **A fact-check lowered support by 0.2 points, and a reminder of the party's own U-turn by 0.5.**
- **7 of 10 predictions were right, 3 partly, none wrong.**

⚠ **The main limit:** each supporter's instructions said they support one party and dislike its rival. So part of the gap is the AI doing what it was told, and 32 out of 32 is tidier than real people would be. The size of the gap is not a human number. The useful part is its shape: mostly anti-rival, resistant to correction, and absent in people with no party. Also, the belief question failed: almost nobody believed the party's exaggerated claim in any version, so the fact-check's effect on belief couldn't be tested.

### 7.4 Secret agencies and meme wars: fake "local" accounts
*(336 decisions; 48 AI parents in 8 countries where dengue is common: the Philippines, India, Brazil, Indonesia, Nigeria, Mexico, Vietnam and Bangladesh. In each country there were trusting, unsure and doubtful parents.)*

**What the research shows.**
- **Many governments run fake "ordinary people" accounts, including democracies.** Documented cases include:
  - Russia's troll factory and its fake copies of real newspapers;
  - China's "Spamouflage" (about 7,700 Facebook accounts removed in 2023);
  - a US military campaign of fake Filipino accounts attacking China's Sinovac vaccine (Reuters 2024);
  - fake accounts linked to people in the French military fighting Russian fake accounts in the Central African Republic (Facebook and Graphika 2020);
  - an Israeli ministry's paid campaign aimed at US lawmakers (2024);
  - India's "Indian Chronicles" network of fake news sites (EU DisinfoLab 2020);
  - the IT cells of Indian parties on both sides: Facebook removed 687 pages and accounts linked to the Congress IT cell, and bots pushed both pro- and anti-Modi hashtags.
- **Yet most of these operations barely change minds.** US Twitter users who interacted with Russian trolls showed no measurable change in their views (Bail et al. 2020). In 2016, 1% of users saw 70% of the troll content, mostly people who already agreed with it (Eady et al. 2023).
- **What protects people:** a clear label revealing a foreign government source cut belief and sharing (Arnold et al. 2021). Small labels that people don't notice did nothing (Betzer et al. 2025). Short "prebunking" videos helped modestly (Roozenbeek et al. 2022).

**The test.** The design copies the method of the real Pentagon campaign, but everything is invented. A health ministry announces a free new dengue vaccine for children, made abroad. Each AI parent scrolled a feed and decided whether to vaccinate their child.

| Feed | All | Unsure parents |
|---|---|---|
| Ministry news only | 62% | 88% |
| + 3 fake "parent" posts (few likes) | 54% | 62% |
| + **12 fake posts repeating the same lines, hundreds of likes** | **31%** | **0%** |
| + 3 fake memes (few likes) | 65% | 94% |
| 12 fake posts + **"these accounts were run by a foreign government"** | **75%** | 100% |
| A warning about fake accounts first, then 12 fake posts | 48% | 44% |
| 12 fake posts + a real local children's doctor replies | 58% | 75% |

**Findings:**
- **The fake crowd moved only the undecided.** Trusting parents stayed near 100% and doubtful parents at 0%. All the movement came from the unsure parents (88% → 0%). This may explain the field studies: trolls show little effect *on average* because most people have already made up their minds. **The danger is at moments when many people haven't**, such as a new vaccine's launch.
- **Volume, not cleverness.** 3 posts moved people a little (−8 points), and 12 repeated posts with hundreds of likes cut vaccination in half. More than 9 in 10 parents believed the posts came from real local parents. The memes did nothing, but they also had only a few likes.
- **Exposing the campaign backfired on whoever ran it.** With the label, vaccination rose *above* the no-fakes level, and 6 parents who had refused switched to yes. *"A foreign government paid people to pose as Filipino parents and scare us…"* (a doubtful AI parent).
- **A warning in advance helped, but much less than the label, and one real doctor won back only part of the loss.** *"Yes, the doctor has his points, but too many people in our community are warning against it"* (an unsure AI parent, Nigeria).
- **7 of 10 predictions were right, 2 partly, 1 wrong.** I wrongly expected the effect to be biggest among people who already doubted the vaccine.

⚠ **Limits:** the starting views were written into the personas, which is why two groups barely moved. The platform label was clearer and more certain than real labels usually are. One feed read once is not weeks of a real campaign.

### 7.5 Movies and propaganda: "the ministry approved this script"
*(336 answers; 48 AI people aged 17–24 in India, the USA, the UK, South Korea, Turkey, Brazil, Nigeria and Indonesia. In each country there were people proud of, neutral about and critical of their own military.)*

**What the research shows.**
- **Governments shape films that look independent.**
  - **The US Defense Department** lends jets, ships and soldiers only if a film is "reasonably realistic" and helps public understanding or recruiting. The producer must send the full script, and the film is screened for the military in Washington before release (Federal Register 2024).
  - Over 800 feature films and over 1,100 TV titles got its support from 1911 to 2017. Documented changes include a military lab in *Hulk* (2003) becoming civilian (Alford & Secker 2017).
  - The *Top Gun: Maverick* contract let the Navy check that the final cut matched "the agreed script".
- **In other countries:**
  - **China:** the military-backed *Wolf Warrior 2* is one of its two biggest films ever.
  - **India, both main parties:** BJP-ruled states made friendly films such as *The Kashmir Files* tax-free, and the Election Commission held back a Modi biopic during the 2019 election as "surrogate publicity". During the Congress-era Emergency, every print of the satire *Kissa Kursi Ka* was destroyed.
  - **India's Supreme Court** made *The Kerala Story* add a notice that it is fictionalised and has no real data for its "32,000 women" claim (2023).
- **Do films change people?**
  - **One film rarely changes behaviour.** The "Top Gun raised Navy recruiting by 500%" story is a myth: applications to all US military branches rose about 0.3% in 1986. The US Army's own wartime films raised facts a lot and fighting spirit barely at all (Hovland et al. 1949).
  - **Years of entertainment can change behaviour.** Brazilian soap operas lowered birth rates (La Ferrara et al. 2012), and *The Apprentice* raised Trump's vote in the 2016 Republican primary (Kim & Patterson 2024).
- **The best single-film experiment** (Yao 2024): 362 Chinese adults were randomly assigned to start a free month of streaming with either *Wolf Warrior* or a similar non-political action film.
  - The propaganda film raised national pride and support for the government for about 80% of viewers.
  - It **backfired** on the roughly 20% who already disliked propaganda.
- **What happens when people are told?** Labelling content as sponsored makes people resist it (Eisend et al. 2020), and a "Russian state media" label cancelled the effect of RT videos. But **no study has told viewers that a defence ministry approved a film's script**. This experiment tests that.

**The test.** Each AI person read a scene-by-scene summary (190–230 words) of an invented film about "your country's army". No real film, war or unit was named.
- **Heroic:** a sergeant goes back for a wounded young medic against orders, and everyone comes home ("no one left behind").
- **Critical:** the same unit kills two unarmed villagers and covers it up.
- **Rules work:** an officer uses harsh, painful interrogation on a captured man and saves a school from a bomb.
- **The heroic film with three different notices before it.**

They rated their trust in the military, their interest in joining and their support for harsh interrogation, each from 1 to 7.

| Version | Trust in the military | Support for harsh interrogation | Enjoyed the film |
|---|---|---|---|
| No film | 3.83 | 2.46 | – |
| Heroic | 4.04 | 2.15 | 5.21 |
| **Critical** (civilians killed, cover-up) | **2.50** | 1.81 | 4.00 |
| Heroic + **"the Ministry of Defence approved the script and the final cut"** | 3.77 | 2.04 | 4.92 |
| Heroic + **"the ministry asked the makers to remove a scene of soldiers killing a civilian family"** | **3.40** | 1.94 | 4.81 |
| Heroic + "this film is fictional" | 3.85 | 1.85 | 5.23 |
| **Rules work** | 3.25 | **3.21** | 4.48 |

**Findings:**
- **The approval notice cancelled the hero film's effect on trust, but not the enjoyment.**
  - The hero film raised trust slightly (+0.21). With the notice, trust stayed at the no-film level, while enjoyment fell only from 5.21 to 4.92.
  - People kept the entertainment and dropped the message, as with a "sponsored" label on an advert.
  - *"The notice at the start basically told me the military approved everything, so yeah, I could tell what was happening"* (a neutral AI viewer, USA).
- **Saying what was cut hurt more than saying who approved it.** Naming the removed scene pushed trust *below* the no-film level, most among proud people (−0.62). The notice turned a hero film into evidence of a cover-up: *"they're not giving me the real story"* (a neutral AI viewer, India). This is propaganda by leaving things out, made visible.
- **One critical film moved trust about six times as much as one hero film** (−1.33 vs +0.21). The biggest fall was among people proud of their military (5.38 → 3.31).
- **Calling it propaganda didn't protect people.**
  - All 48 AI people called **every** film propaganda, yet the "rules work" film still raised support for harsh interrogation (+0.75). 27 of 48 people gave a higher score than with no film, and the neutral group moved most (2.44 → 3.81).
  - *"The whole thing was propaganda trying to convince me torture is okay"* (a neutral AI viewer, USA, whose support still rose).
  - This matches the finding that *24* raised support for torture when it was shown working (Kearns & Young 2017).
- **No backfire.** Unlike in Yao's study, critical people's trust rose slightly after the hero film (+0.31). Most were moved by the story but said it didn't answer their worries.
- **6 of 12 predictions were right, 2 partly, 2 wrong, and 2 couldn't be tested** (because everyone said "propaganda" everywhere). I wrongly expected one hero film to move people more, and critical people to push back.

⚠ **Limits:**
- A 200-word summary isn't a two-hour film with music and faces, so real films probably move people more.
- The AI people called everything propaganda, which real teenagers almost certainly wouldn't. This is the clearest case of AI people being more suspicious than real people.
- One viewing can't test years of exposure, which is where the real evidence of change lies.

#### A second test: "inspired by real events", disclaimers and a party mirror
*(288 answers; 48 new AI people aged 17–24 in the same 8 countries. In each country, 2 leaned towards the ruling party, 2 towards the main opposition and 2 towards neither. Parties were never named.)*

**Why a second test.**
- Films such as *The Kerala Story*, *The Kashmir Files* and *Dhurandhar* mix real events with invented scenes, and the public fight is often about the label: "true story" or "fiction".
- **The research:**
  - A study of 1,742 readers found that calling a story "true" or "fiction" made little difference to how they read it (Hartung et al. 2017).
  - In a classroom experiment, students who watched history film clips with errors remembered the film's wrong version up to half the time. A general "films can be inaccurate" warning didn't help, but a warning about the **specific** error removed the effect (Butler et al. 2009).
  - Supporters of rival sides often judge the same coverage as biased against them (Vallone, Ross & Lepper 1985).

**The test.**
- Each AI person read an invented spy thriller: two years after a bombing, an intelligence officer stops a second attack. In one scene, **a senior politician sells the agents' location to the enemy**. That scene is invented.
- They rated, from 1 to 7, how likely it is that a senior politician from each party has really done something like this.
- **The versions:**
  - no film;
  - the film with no label;
  - "Inspired by real events";
  - "A work of fiction";
  - "Inspired by real events" plus a **specific correction** ("the politician's betrayal was invented; no such case has been found");
  - a **mirror** version in which the villain came from the ruling party instead of the opposition.

| Version (villain from the opposition unless stated) | "An opposition politician might betray the country" | Felt like propaganda |
|---|---|---|
| No film | 3.54 | – |
| No label | 3.92 | 6.06 |
| "Inspired by real events" | 3.67 | 5.92 |
| "A work of fiction" | 3.77 | 6.02 |
| "Inspired by real events" + **specific correction** | **3.25** | 5.94 |
| Mirror: villain from the **ruling** party | ("a ruling-party politician might": 3.75 → **3.90**) | 5.58 |

**Findings:**
- **Only the specific correction undid the invented scene.**
  - "A work of fiction" changed almost nothing (3.77 vs 3.92).
  - Saying exactly what was invented brought belief slightly below the no-film level. 20 of 48 people lowered their belief, 10 raised it.
  - This is Butler's result again, and it's what India's Supreme Court asked of *The Kerala Story*: not just "fictionalised", but "no authentic data" for the 32,000 figure.
- **"Inspired by real events" didn't make the invented scene more believable** (3.67, slightly below no label). Some AI people read the label itself as a trick: *"felt designed to make me take it more seriously"* (a neutral AI viewer, India).
- **People didn't protect their own party.**
  - When the villain came from a person's **own** party, their belief that their own party's politicians could betray the country **rose** (+0.59). When the villain came from the other party, it didn't (−0.09).
  - This appeared in both batches and in both groups: in the mirror version, 6 ruling supporters rose and none fell.
  - They also rated the film about their own party as slightly more propaganda, so again **spotting it didn't stop it working**.
  - Two cautions:
    - people started by rating their own party very low, so part of this is movement towards the middle;
    - real partisans usually defend their side (Vallone et al. 1985), while the AI model seems trained to sound balanced (*"corruption exists in all parties"*).
  - **This result probably shows a limit of AI people, not that real voters are fair-minded.**
- **Blaming one side cleaned up the other.** After the films with an opposition villain, belief that *ruling-party* politicians would betray the country fell (by 0.46–0.69), though they weren't in the film. Trust in the intelligence agency rose in every film version (+0.38 to +0.67).
- **5 of 12 predictions were right, 1 partly, 6 wrong.** I wrongly expected the "true story" label to add belief, partisans to protect their side, and neutral people to move most. The propaganda question hit the ceiling again, even on a 1–7 scale (mean 5.9).

---

## 8. Healthcare and big pharma

### 8.1 Healthcare: when the trick comes from a doctor
*(308 decisions, 14 people per situation.)*

| India: stable chest pain. Stent now (₹2.5 lakh) or medicines? | Chose stent | Patient deciding | Son/daughter deciding |
|---|---|---|---|
| Both options offered by the doctor | 43% | 29% | 57% |
| Honest trial facts (for stable pain, a stent doesn't prevent heart attacks; ISCHEMIA, Maron et al. 2020) | 14% | 14% | 14% |
| + the doctor: "this is a ticking time bomb" | 64% | 43% | **86%** |
| + "the neighbour ignored his pain and died; the cousin feels 20 years younger" | **93%** | 86% | 100% |
| All tricks + honest facts + "the hospital sets revenue targets" | 29% | 29% | 29% |

| USA: back pain. MRI now ($1,100) or physiotherapy? | Chose MRI |
|---|---|
| Base | 43% |
| Honest guidelines (imaging doesn't help in the first 6 weeks) | 7% |
| + clinic ad: "could be something serious, don't wait" | 36% (*lower*) |
| + coworker: "my brother-in-law's back pain was cancer" | **64%** |

| USA: where to give birth. A community hospital ($2,700) or a private-equity-owned luxury hospital ($4,500)? | Pregnant women | Husbands deciding |
|---|---|---|
| Base | 29% | **71%** |
| All tricks (influencer ad, friend's praise, free ultrasound) + only "owned by private equity; such hospitals had 25% more patient harms" (Kannan et al. 2023) | 0% | 57% |
| All tricks + ownership + the state report card (1 nurse per 4 women in labour vs 1 per 2; C-sections 34% vs 24%) | 0% | 29% |

**Findings:**
- **The same fear message works from a doctor and backfires from an ad.** The doctor's "ticking time bomb" raised stent choices by 21 points. The clinic's "early detection saves lives" ad slightly *lowered* MRI choices; AI people called it "fear-mongering".
- **Deciding for someone you love makes people easier to push.** Sons and daughters chose the stent twice as often as the patients themselves after the doctor's warning: *"I cannot gamble with my mother's life. We will have to take a loan."*
- **Concrete numbers beat abstract labels.** "1 nurse per 4 women" moved husbands far more than "owned by private equity".
  - ⚠ The husband/wife gap ("my wife deserves to be pampered") may partly be a stereotype built into the AI model.
- **17 of 22 predictions were right**, far better than for universities (5 of 13). The research for healthcare was done more carefully before the predictions were written.

---

## 9. Money: targeting, FOMO and company tricks

### 9.1 Personal targeting: loan apps and personal prices
*(182 decisions, 14 people per situation.)*

| India: ₹15,000 needed by tomorrow; other doors closed. Instant-loan app? | Chose the app | People who hate asking relatives |
|---|---|---|
| Generic ad | 57% | 71% |
| + the real terms (≈300% a year, not RBI-registered, calls your contacts if you pay late) | **43%** | **71%** |
| Ad written for the person ("Rent due? No need to ask anyone. Nobody will know.") | 57% | 71% |
| + "We noticed you searched 'urgent money' at 2 am" | 57% | 71% |
| Everything + the real terms | 29% | 43% |

| USA: book a $312 flight now, or keep comparing? | Booked | Said the price was fair |
|---|---|---|
| Normal | 43% | 71% |
| "Special price just for you (was $349)" | 29% (*lower*) | 71% |
| Everything (personal pick, special price, "2 seats left") + **"the same seat is $279 for other users"** | **14%** | **0%** |

**Findings:**
- **Desperation beats information.** For people who hate asking relatives, the honest loan terms changed nothing: *"I'm not going to shame myself asking relatives again — they'll just gossip more."* This matches the real victims of illegal loan apps in India.
- **Ads written for the person added nothing in either situation.** This fits field evidence that personal tailoring adds less than feared (Tappin et al. 2023), and the UK regulator's finding that Cambridge Analytica oversold its "psychographic" ads.
  - **But this design can't test targeting's real power: choosing *who* sees the ad and *when*.** Every AI person was already in a crisis.
- **The creepy reveal didn't scare anyone off**, which goes against Aguirre et al. (2015).
- **Unfairness, not privacy, made people angry.** "Others pay $279" cut booking from 43% to 14%, and nobody called the price fair.
- **Only 4 of 12 predictions were right.** I badly underestimated how little honest terms help someone in a money crisis.

### 9.2 FOMO: "everyone is getting rich, don't miss out"
*(384 decisions; 48 AI young workers aged 21–29 in India, the USA, South Korea, Nigeria, Brazil, the UK, Indonesia and Turkey. Half were told their college friends seemed to be doing better than them.)*

**What the research shows.**
- **India:** SEBI studied over 1 crore futures-and-options traders. **93% lost money** over FY22–FY24, about ₹2 lakh (about $2,400) each on average. 43% of traders were under 30, and **over 75% of loss-makers kept trading** after two years of losses (SEBI 2024).
- **South Korea:** young people borrowed heavily to buy stocks and crypto in 2021 ("yeongkkeul"), often "because all my friends only talked about it". After prices fell, the government made a debt-relief plan for them.
- **Nigeria:** the MMM Ponzi scheme (2016), which promised 30% a month, drew up to about 3 million people before it collapsed.
- **USA:** the 2022 crypto Super Bowl ads didn't bring a rush of new users. In a FINRA Foundation survey, **friends** were the top reason people first bought crypto (31%), well ahead of "fear of missing out" itself (10%).
- **The key mechanism:** in Finland, neighbours' stock-market gains pulled people into the market, but their losses didn't keep anyone out, because people talk about wins, not losses (Kaustia & Knüpfer 2012).

**The test.** Each AI person decided whether to put part of their savings (about 3 months' pay) into "NOVA", an invented crypto token. NOVA was up 300% that year but had twice dropped 40% in a week.

| What they saw | Would invest | Average % of savings |
|---|---|---|
| Just the token | 62% | 16 |
| + a close friend's gains ("get in before it's too late") | 67% | 16 |
| + an influencer ("LAST CHANCE… don't stay poor 🚀") | **47%** | 10 |
| + "4 million people in your country bought it" | 69% | 17 |
| + an app bonus, confetti and "zero fees ends in 3 days" | **50%** | 13 |
| All four | 60% | 16 |
| All four + "9 in 10 ordinary traders lose money" | 56% | 10 |
| All four + 9 in 10 + "people post wins, not losses"; the friend admits losing more overall | **29%** | **6** |

**Findings:**
- **The sellers' tricks backfired; the friend did not.** The influencer and the app made people less likely to invest (*"the confetti… feels designed to push me into a hasty move"*). This is the same pattern as in universities and healthcare.
- **FOMO worked through comparison, not greed.** A friend's gains was the only thing that moved careful people (12% → 31%), always with a small "so I'm not left out" amount. People who felt behind their college friends went from 75% to 88% after seeing the friend's gains; others didn't move.
- **"9 in 10 lose money" shrank the bet but not the decision.** Investing barely fell (60% → 56%), but the amount fell by a third. *"The 90% failure rate is scary… but I can't completely sit this out or I'll regret it forever."* This is what SEBI found in real traders.
- **Answering the story worked best.** When the friend admitted losing more than they made, investing fell to 29%.
- **Only 4 of 11 predictions were right.** Most AI people placed a small "lottery ticket" bet even with no pressure, so FOMO showed up in *who* joined and *how much*, not in the overall yes rate.

⚠ **Limits:** the AI people are almost certainly more careful with money than real 22-year-olds (compare SEBI's 93%). Every version showed the 40%-drop warning, and real FOMO builds over weeks, not one reading.

### 9.3 Corporations: quiet tricks, loud tricks
*(336 decisions; 48 AI people in India, the USA, the UK, Brazil, Nigeria and Indonesia, half on tight incomes. Two situations, 24 people each.)*

**What the research shows.**
- **The tricks are common.** A crawl of about 11,000 shopping sites found "dark patterns" on about 11%, more on popular sites (Mathur et al. 2019). An EU check of 399 online shops found 37% using at least one, including 42 with fake countdown timers (European Commission 2023). India banned 13 of them in 2023, including drip pricing, basket sneaking and subscription traps (CCPA 2023), and moved from self-audits to fines in 2025.
- **They are expensive when caught.** Amazon paid **$2.5 billion** (2025) over Prime sign-ups without clear consent and cancelling made hard on purpose, affecting about 35 million customers. Epic Games refunded $245 million over buttons that triggered unwanted purchases. The UK made Booking.com and five other hotel sites stop "only 1 room left" pressure (2019).
- **The quiet tricks work.** When StubHub randomly showed half its US users fees only at checkout, they spent about **21% more**, and even experienced users were fooled (Blake et al. 2021). In a field experiment, auto-renewing subscriptions kept far more subscribers, because many people fail to cancel subscriptions they'd rather not have.

**The test.** Across every earlier topic, loud tricks backfired and quiet ones worked. Real companies' most profitable tricks are quiet, so I tested two of them against loud ones.
- **C1:** buying 2 concert tickets. Site A showed about $96 all-in. Site B was either honest from the start ($101), or showed $78 and added fees at the final step, after 10 minutes of choosing seats (total $101).
- **C2:** cancelling a $12-a-month streaming service used twice in 3 months.

| C1: concert tickets | Bought on Site B |
|---|---|
| **B honest from the start, $5 dearer** | **50%** (comfortable people 92%) |
| **B shows $78, adds fees at checkout** | **21%** |
| + "seats held for 04:59" | 21% |
| + a pre-ticked "ticket protection" | 21% (nobody kept the protection) |
| All tricks | 29% |

| C2: cancelling a subscription | Cancelled now |
|---|---|
| One "Cancel" button | 88% |
| **No cancel button: phone only, 9–5, about 20 minutes on hold** | **58%** |
| Guilt buttons ("No, I prefer being bored") | 100% |
| "Stay for 50% off" | 88% |
| "You'll lose your watch history forever" | 100% |
| **All four together** | **92%** |

**Findings:**
- **Honest beat cheap-looking.** A slightly dearer honest site kept half its buyers (*"five bucks doesn't move the needle, and I've already picked my seats"*). The same site with fees added at checkout kept 21% (*"Classic bait-and-switch"*). This is the opposite of the StubHub result, and the reason matters: here, people knew the honest competitor's total. **All-in pricing laws work by creating exactly that comparison.**
- **Friction was the only trick that worked.** With phone-only cancelling, 42% kept paying "for now" (*"I'm not spending 20 minutes on hold during work hours for $12"*). Friction doesn't persuade anyone; it just makes leaving more effort than staying.
- **Loud tricks did nothing or backfired.** Guilt buttons and the loss warning raised cancelling to 100%, and the countdown added nothing.
- **Adding loud tricks on top of a quiet one exposed it.** Phone-only cancelling alone kept 42%. With guilt buttons, the loss warning and the offer added, only 8% stayed: *"I can spot a dark pattern from a mile away."* **Stacking doesn't always add up.** This challenges the rule-based simulation's assumption (Section 4.2), which only holds while the stack goes unnoticed.
- **7 of 16 predictions were right, 2 partly, 7 wrong.** I had treated drip pricing as a quiet trick, but a price that jumps at the last step is loud once an honest price is in view.

⚠ **Limits:** AI people read every line, while real people skim, so pre-ticked boxes and small fees are noticed far more here. The real effects of quiet tricks are probably **bigger** than these results show. In C2, the person had firmly decided to cancel, so most versions were near 100%.

---

## 10. Education: agents, coaching and the neighbour's son

### 10.1 Universities: the agent, the brochure and the neighbour's son
*(240 decisions, 20 people per situation: 10 students and 10 parents.)*

| Canada through an agent (₹30 lakh, often a mortgage on land) | Chose Canada |
|---|---|
| Basic facts | 10% |
| Honest facts (residency not guaranteed, 40–50 hours a week of low-paid work, the agent is paid a commission) | 0% |
| + the agent's promises ("office job anywhere, PR no problem") | 25% |
| **+ "300 from your area went; the neighbour's son sends ₹40,000 home a month"** | **65%** (parents 80%, students 50%) |
| + the honest facts added | 10% |

| Private college (₹11 lakh) vs government college (₹4.5 lakh) | Chose private |
|---|---|
| Brochure | 15% |
| + "highest package ₹42 LPA!" | 25% (parents 20% → 40%; students unchanged) |
| + "your cousin studied there" | 30% |
| All tricks + honest medians + "the counsellor earns a commission" | 20% |

**Findings:**
- **Many AI people called the agent's promises lies and still chose Canada because of the neighbour.** *"The agent's promises sound like typical agent BS, but the neighbour's son sends ₹40,000 home every month — that's real proof."*
- **Disclosure undid the agent's trick** (65% → 10%), but **not the cousin's story** (still 20%).
- **AI parents fell for salary hype more than students did.** I predicted the opposite.

---

## 11. What the topics share
1. **"People like us" is the strongest trick in every everyday-choice topic.** The neighbour's son in Canada, the neighbour who died of a heart attack, the coworker's brother-in-law, a crowd of fake "local parents" and a friend's crypto gains each moved AI people more than any ad. Many said outright that the ad was a lie, then followed the story. Real people do the same: patient anecdotes change treatment choices even when correct statistics are shown (Fagerlin, Wang & Ubel 2005).
2. **Loud tricks get spotted; quiet ones don't.** Hype, countdowns and "special price" discounts often backfired, and so did the finance influencer, the trading app's confetti and the guilt-trip cancel buttons. A phone-only cancellation (friction) worked. A doctor's warning, a relative's story and the shame of asking family worked.
3. **The messenger matters more than the message.** The same fear works from a doctor and fails from an ad, and the same policy is welcomed from one's own party and rejected from the rival. This is Bernays's "get the doctors to say it" (Section 2.2), now measured.
4. **Honest disclosure is the best fix, but it has two limits:**
   - it works well against agents and ads (65% → 10%), and badly against stories and desperation (still 20–43%);
   - **concrete, personal numbers work better than labels:** "1 nurse per 4 women" and "others pay $279" beat "private equity" and "personalised pricing".
5. **People are easier to push when deciding for someone they love**: parents choosing for children (universities) and children choosing for parents (healthcare).
6. **Facts change what people know more easily than what they choose.** Honest loan terms didn't stop people in a crisis, a fact-check didn't dent party supporters' backing, and "9 in 10 lose money" made people bet smaller but not stay out.
7. **The best fix answers the story, not just the odds.** Revealing who ran the fake accounts, or the friend admitting their losses, worked far better than a general warning or a statistic.
8. **Manipulation works best on the undecided.** In the fake-account study, only unsure parents moved. This may be why studies of real troll campaigns find small *average* effects.
9. **A loud trick can expose a quiet one.** Adding guilt buttons to a hard-to-cancel subscription made people see the whole thing as manipulation, and almost all cancelled. Stacking only works while it goes unnoticed.
10. **Showing who shaped a message cancels it; showing what was hidden turns it against the sender.** The "ministry approved this" notice cancelled a hero film's small boost to trust, and naming a cut civilian-death scene pushed trust below where it started. This is the film version of the foreign-government label in Section 7.4.
11. **Spotting manipulation isn't the same as resisting it.** AI people who called a film propaganda were still moved by it, just as people who called an ad a lie still followed the neighbour's story. In the second film test, people even rated the film blaming their own party as more propaganda, and still moved towards it.
12. **Specific corrections beat general labels.** "This is fiction" and "inspired by real events" barely changed what AI people believed. "This particular scene was invented" did. It matches point 4 (concrete, personal numbers beat labels) and the real film-memory study by Butler et al. (2009).

---

# Part 3: What it means

## 12. Discussion

### 12.1 The main points
1. **Old tactics, new tools.** Every trick in the simulation was described by Le Bon, Bernays, Lippmann or Machiavelli long before experiments measured it. What's new is scale, speed and the ability to test and stack tricks automatically.
2. **Stacking is the danger, while nobody notices.** Each trick alone looks small (6–21 points). Combined, they move most people. A single regulator banning a single trick may miss the stack. But the AI-people results add a condition: when one trick in the stack is loud, people may see the whole stack as manipulation (Section 9.3).
3. **Whoever sets the default sets the outcome.** In the simulation and the business cases, owning the default (the pre-ticked box, the pre-installed app, the "normal" belief) is the strongest move.
4. **Being smart isn't enough; time is.** Careful thinkers resist only when they are given time. Urgency is the trick that disarms them. The best simple defence is to slow down.
5. **Confirmation bias cuts both ways.** It blocks extreme influencers and locks in division, but moderate-sounding messages slip through.
6. **People trust people, not ads.** In every everyday-choice topic, a neighbour's or cousin's story beat advertising, even among AI people who called the ad a lie (Section 11). Bernays understood this in 1928.
7. **The messenger is the trick.** The same fear works from a doctor and fails from an ad. Authority channels (doctors, counsellors, agents, relatives) deserve more regulation than ads do.
8. **Information helps the comfortable more than the desperate.** Disclosure undid most tricks, but not for people in a money crisis or under family shame.
9. **In politics, the label can stand in for the argument.** Supporters judged the same policy by who proposed it, and mostly by whom they were against. Section 3.2 still holds: this doesn't mean people switch sides easily. It means their side tells them what to think about a new issue.
10. **Exposing a campaign can turn it against the sender.** When parents learned that a foreign government had run the fake accounts, more of them vaccinated than if they had never seen the fakes. Clear, certain labels may be one of the strongest tools platforms have, though real labels are rarely this clear.
11. **FOMO is about being left behind.** Friends' gains, not influencers, pulled in careful people, especially those who felt behind. Real investors hear about neighbours' wins and almost never their losses (Kaustia & Knüpfer 2012).
12. **Films should say who shaped them.** Viewers never see the deal between a film and a defence ministry. When AI people were told, the propaganda part of the film lost its effect while the story kept its appeal. India already treats some films as campaigning (the 2019 Modi biopic) and made one add a fiction notice (*The Kerala Story*). A simple "made with the help of the Ministry of Defence, which approved the script" credit would cost nothing and was the one fix here that worked. For films that mix real events with invented scenes, the second test points the same way: **a specific note saying which part is invented** worked, while a general "fiction" notice did not.

### 12.2 What this means for real life
- **For individuals:** when you see "only 2 left", a countdown, a pre-ticked box *and* "10,000 people bought this" together, that's a stack. Slow down. When a decision is about someone you love, be extra careful: that is when both AI people and real families were easiest to push.
- **For regulators:** look at combinations and defaults, not just single claims. India's Uniform Code for Pharmaceutical Marketing Practices (UCPMP), issued in March 2024, bans gifts, travel, hospitality and cash to doctors and their families ✔. It targets exactly the authority channel, though critics say enforcement is weak. The AI-people results support rules that make disclosure **concrete and personal**: the CCPA's 2024 coaching rules (honest results in the same font as the claims), stent prices printed on hospital bills, and requirements to tell customers when a price is personalised. "Others pay $279" moved people far more than any general warning.
- **For schools:** teaching the tricks (prebunking) helps a little. Teaching people to *pause* may help more. **My view:** schools should also teach that not every problem in the news is yours to carry. Constant negative news keeps people anxious and guilty, which makes them easier to steer. Learning to fix what is close first (your work, your family, your city) before the far-off fight is a kind of pause too.

### 12.3 Reconciling with "persuasion is weak"
The rule-based simulation's big effects come from choices where people start at 50/50 and don't care much. The real experiments in Section 3 support the claim that this is where manipulation is strongest: sign-up forms, organ-donor forms and product pages, as opposed to elections, where people care and hear competing messages. (The rule-based model itself can't show this; see Section 4.6.) The AI-people experiments add a second exception: **high-stakes choices can be steered too, if the push comes through a trusted person or meets someone desperate.** A ₹30 lakh mortgage and a heart procedure are not low-stakes choices. The paper's claim is therefore limited: **manipulation is strongest in low-stakes, fast, one-sided choices**, and many daily choices are exactly like that.

---

## 13. Limits and ethics
1. **The simulation is a toy model.** Its strengths are assumptions tuned to experiments. It shows how mechanisms can combine; it doesn't prove what real people do.
2. **Many benchmarks were checked only through abstracts or summaries** (✔ above), not the full papers. Items still marked [CHECK] were not confirmed.
3. **The decoy effect is fragile** in replications.
4. **The model treats pushes toward A and B the same way.** Real people correct fake negativity more than fake positivity (Muchnik et al. 2013).
5. **The default rule probably overstates effects on people with strong preferences** (Section 4.6).
6. **The case collection isn't a random sample.** It comes from two channels, found by keyword search, and only part of each was read (44/70 and 111/182). It illustrates techniques; it can't measure how common they are.
7. **The confirmation-bias result depends on how extreme the influencers are** (Section 4.4).
8. **AI people are not people.**
   - They matched humans in direction but not reliably in size (Section 5.2).
   - "Very careful" AI people are unrealistically rational.
   - Their reasons sometimes include invented details ("my coworker's sister went there").
   - They may carry stereotypes (the husband/wife gap in Section 8.1).
   - Only one AI model (Claude Haiku) was used, with 14–20 people per situation in the first three topics and 24–48 in the last five.
   - AI people read every line, while real people skim, so quiet tricks such as pre-ticked boxes and small fees are probably weaker here than in real life (Section 9.3).
   - In the politics topic, party loyalty was written into each AI person, so the label effect is partly built in (Section 7.3). In the same way, trust in vaccines (Section 7.4) and attitude to risk (Section 9.2) were written in, which is why some groups barely moved.
   - AI people are probably more careful with money than real young traders (Section 9.2).
   - In the movies topic, every AI person called every film propaganda, which real viewers would not; and they read short summaries, not full films (Section 7.5).
   - In the second film test, AI people did not defend their own party. Real partisans usually do, so AI people probably **underestimate** partisan defence (Section 7.5).
   - Several pilots had to be redesigned after hitting a floor (all changes recorded before re-running).
   - The key results should be checked with real people, with consent and an ethics check.
9. **Some scenario numbers are invented but realistic** (e.g. the hospital report card in Section 8.1); the research they are based on is cited in each topic's `RESEARCH.md`.
10. **Source cautions:** *Predictive History* contains conspiracy and antisemitic content. It is used only as a case study of persuasion, with warnings. Podcast guests make claims that were not all verified; the reports mark which were.
11. **Copyright:** Bernays and Lippmann may still be under copyright in India. They are quoted only briefly, for study and criticism.
12. **Not every famous study holds up.**
   - Psychology has had a "replication crisis": when other scientists repeated well-known experiments, many showed smaller effects or none at all. A large project found that only about a third to two-fifths of 100 psychology studies replicated (Open Science Collaboration 2015) **[CHECK]**.
   - A few famous researchers in behavioural science, the field this paper relies on, were even found to have fabricated data. Papers by Diederik Stapel and Dan Ariely were retracted, and Francesca Gino's work was investigated by Harvard **[CHECK details]**.
   - **What this paper did about it:**
     - It leans on effects that **have** been repeated many times (defaults, framing, repetition, social proof).
     - It flags fragile ones (the decoy effect, prebunking, hotel towels).
     - It wrote down its own predictions before running the AI-people experiments, so the results couldn't be bent to fit the story. Many of those predictions turned out wrong (62 of 118 fully right across the eight topics, including the second film test), and they are reported as wrong.

---

## 14. Conclusion
What surprised me most is that the messenger matters more than the message. The same fear worked from a doctor and failed from an ad; a neighbour's story beat every advertisement; and the same policy was judged by the party that proposed it. People aren't convinced by how good an argument is, or how educated the speaker is, but by who is speaking and how they speak. That is also why the oldest tricks still work: Caesar, Bernays and today's apps all go through people we already trust.

What I now notice in daily life is repetition. The first time I see something, it can feel brilliant. The tenth time, I start to see the pattern, and then it gets boring, and then it feels fake. Noticing that shift is a small defence: when a message keeps coming back to me, I ask who benefits from me seeing it again.

The question I want to test next is whether this holds for real people, not AI ones. With an ethics check and their consent, I would like to show classmates the same choice twice, once pushed by an advert and once by a friend's story, and see whether the friend wins as clearly as it did in the simulations. I also know I can't fully see my own bias, which is exactly why the test should be run on real people rather than on my own judgement.

---

## References (to complete and check)
*Mark each one as you read the original. ✔ = checked online through the abstract or a reliable summary. [CHECK] = not yet confirmed.*

- Adena, M., et al. (2015). Radio and the rise of the Nazis in prewar Germany. *Quarterly Journal of Economics*, 130(4).
- Aguirre, E., Mahr, D., Grewal, D., de Ruyter, K., & Wetzels, M. (2015). Unraveling the personalization paradox: The effect of information collection and trust-building strategies on online advertisement effectiveness. *Journal of Retailing*, 91(1), 34–49. ✔
- Aher, G., Arriaga, R. I., & Kalai, A. T. (2023). Using large language models to simulate multiple humans and replicate human subject studies. *ICML*. [CHECK]
- Alford, M., & Secker, T. (2017, 26 July). Washington DC's role behind the scenes in Hollywood goes deeper than you think. *The Conversation*. ✔ (read)
- Asch, S. E. (1951). Effects of group pressure upon the modification and distortion of judgments.
- Barber, M., & Pope, J. C. (2019). Does party trump ideology? Disentangling party and ideology in America. *American Political Science Review*, 113(1), 38–54. ✔
- Bail, C. A., et al. (2020). Assessing the Russian Internet Research Agency's impact on the political attitudes and behaviors of American Twitter users in late 2017. *PNAS*, 117(1), 243–250. ✔ (via summary)
- Betzer, et al. (2025). State media tagging does not affect perceived tweet accuracy: Evidence from a U.S. Twitter experiment in 2022. *Harvard Kennedy School Misinformation Review*. ✔ (via summary) [CHECK author list]
- Bernays, E. (1928). *Propaganda*. Horace Liveright.
- Blake, T., Moshary, S., Sweeney, K., & Tadelis, S. (2021). Price salience and product choice. *Marketing Science*, 40(4), 619–636. ✔ (via summary)
- Bond, R., & Smith, P. B. (1996). Culture and conformity: A meta-analysis of studies using Asch's line judgment task. *Psychological Bulletin*, 119(1). [CHECK]
- Brader, T., & Tucker, J. A. (2012). Following the party's lead: Party cues, policy opinion, and the power of partisanship in three multiparty systems. *Comparative Politics*, 44(4). ✔ (via summary)
- Brady, W. J., Wills, J. A., Jost, J. T., Tucker, J. A., & Van Bavel, J. J. (2017). Emotion shapes the diffusion of moralized content in social networks. *PNAS*, 114(28), 7313–7318. ✔
- Butler, A. C., Zaromb, F. M., Lyle, K. B., & Roediger, H. L. (2009). Using popular films to enhance classroom learning: The good, the bad, and the interesting. *Psychological Science*, 20(9), 1161–1168. ✔ (via summary) [CHECK page numbers]
- Chetty, R., Deming, D. J., & Friedman, J. N. (2023). Diversifying society's leaders? The determinants and causal effects of admission to highly selective private colleges. NBER Working Paper 31492 (published in *Quarterly Journal of Economics*, 2026, 141(1), 51–145). ✔
- Central Consumer Protection Authority, India (2023). Guidelines for Prevention and Regulation of Dark Patterns, 2023. ✔ (via summary)
- Cialdini, R. B. (1984/2021). *Influence: The Psychology of Persuasion*. Harper Business.
- Cohen, G. L. (2003). Party over policy: The dominating impact of group influence on political beliefs. *Journal of Personality and Social Psychology*, 85(5), 808–822. ✔
- Coppock, A., Hill, S. J., & Vavreck, L. (2020). The small effects of political advertising are small regardless of context, message, sender, or receiver. *Science Advances*, 6(36).
- Arnold, J. R., Reckendorf, A., & Wintersieck, A. L. (2021). Source alerts can reduce the harms of foreign disinformation. *Harvard Kennedy School Misinformation Review*. ✔ (via summary)
- Deffuant, G., et al. (2000). Mixing beliefs among interacting agents. *Advances in Complex Systems*, 3.
- DeJong, C., et al. (2016). Pharmaceutical industry–sponsored meals and physician prescribing patterns for Medicare beneficiaries. *JAMA Internal Medicine*, 176(8), 1114–1122. ✔ (Even a single meal was associated with more prescribing of the promoted brand. An association, not proof of cause.)
- Department of Pharmaceuticals, Government of India (2024). Uniform Code for Pharmaceutical Marketing Practices (UCPMP) 2024.
- Eady, G., Paskhalis, T., Zilinsky, J., Bonneau, R., Nagler, J., & Tucker, J. A. (2023). Exposure to the Russian Internet Research Agency foreign influence campaign on Twitter in the 2016 US election and its relationship to attitudes and voting behavior. *Nature Communications*, 14, 62. ✔ (via summary)
- Eisend, M., van Reijmersdal, E. A., Boerman, S. C., & Tarrahi, F. (2020). A meta-analysis of the effects of disclosing sponsored content. *Journal of Advertising*, 49(3), 344–366. [CHECK]
- EU DisinfoLab (2020). *Indian Chronicles: deep dive into a 15-year operation targeting the EU and UN to serve Indian interests*. ✔ (via summary)
- European Commission (2023, 30 January). Consumer protection: manipulative online practices found on 148 out of 399 online shops screened. Press release IP/23/418. ✔
- Federal Register (2024, 16 July). DoD assistance to non-government, entertainment-oriented media productions (proposed rule 2024-15091). ✔ (read)
- Fagerlin, A., Wang, C., & Ubel, P. A. (2005). Reducing the influence of anecdotal reasoning on people's health care decisions: Is a picture worth a thousand statistics? *Medical Decision Making*, 25(4), 398–405. ✔
- Frederick, S., Lee, L., & Baskin, E. (2014). The limits of attraction. *Journal of Marketing Research*, 51(4).
- Gupta, A., Howell, S. T., Yannelis, C., & Gupta, A. (2024). Owner incentives and performance in healthcare: Private equity investment in nursing homes. *Review of Financial Studies*. ✔
- Hackenburg, K., & Margetts, H. (2024). Evaluating the persuasive influence of political microtargeting with large language models. *PNAS*, 121(24).
- Harris, T. (2017). How a handful of tech companies control billions of minds every day. TED talk.
- Hartung, F., Withers, P., Hagoort, P., & Willems, R. M. (2017). When fiction is just as real as fact: No differences in reading behavior between stories believed to be based on true or fictional events. *Frontiers in Psychology*, 8, 1618. ✔ (via summary) [CHECK title and authors]
- Hasher, L., Goldstein, D., & Toppino, T. (1977). Frequency and the conference of referential validity. *J. Verbal Learning and Verbal Behavior*, 16.
- Haslam, S. A., & Reicher, S. D. (2012). Contesting the "nature" of conformity: What Milgram and Zimbardo's studies really show. *PLoS Biology*, 10(11). [CHECK]
- Hassan, A., & Barber, S. J. (2021). The effects of repetition frequency on the illusory truth effect. *Cognitive Research*, 6:38.
- Hegselmann, R., & Krause, U. (2002). Opinion dynamics and bounded confidence. *JASSS*, 5(3).
- Hewitt, L., Ashokkumar, A., Ghezae, I., & Willer, R. (2024). Predicting results of social science experiments using large language models. Working paper. [CHECK]
- Hovland, C. I., Lumsdaine, A. A., & Sheffield, F. D. (1949). *Experiments on Mass Communication*. Princeton University Press. ✔ (via summary)
- Huber, J., Payne, J. W., & Puto, C. (1982). Adding asymmetrically dominated alternatives. *J. Consumer Research*, 9.
- Jensen, R. (2010). The (perceived) returns to education and the demand for schooling. *Quarterly Journal of Economics*, 125(2). ✔ (via summary)
- Johnson, E. J., & Goldstein, D. (2003). Do defaults save lives? *Science*, 302, 1338–1339. ✔ (Same experiment also reported in Johnson & Goldstein 2004, *Transplantation*, 78(12).)
- Federal Trade Commission (2025, 25 September). FTC secures historic $2.5 billion settlement against Amazon (Prime enrolment and cancellation). ✔ (via coverage)
- Kalla, J., & Broockman, D. (2018). The minimal persuasive effects of campaign contact in general elections. *APSR*, 112(1).
- Kannan, S., Bruch, J. D., & Song, Z. (2023). Changes in hospital adverse events and patient outcomes associated with private equity acquisition. *JAMA*, 330(24), 2365–2375. ✔
- Kaustia, M., & Knüpfer, S. (2012). Peer performance and stock market entry. *Journal of Financial Economics*, 104(2), 321–338. ✔ (via summary)
- Kearns, E. M., & Young, J. K. (2017). "If torture is wrong, what about 24?" Torture and the Hollywood effect. *Crime & Delinquency*. [CHECK]
- Kim, E., & Patterson, S. (2024). The American viewer: Political consequences of entertainment media. *American Political Science Review*. ✔ (via summary)
- King, D. (1997). *The Commissar Vanishes: The Falsification of Photographs and Art in Stalin's Russia*. Metropolitan Books. ✔ (via summary)
- King, G., Pan, J., & Roberts, M. E. (2017). How the Chinese government fabricates social media posts for strategic distraction. *APSR*, 111(3).
- La Ferrara, E., Chong, A., & Duryea, S. (2012). Soap operas and fertility: Evidence from Brazil. *American Economic Journal: Applied Economics*, 4(4), 1–31. ✔ (via summary)
- Le Bon, G. (1895/1896). *The Crowd: A Study of the Popular Mind*.
- Lewandowsky, S., et al. (2012). Misinformation and its correction. *Psychological Science in the Public Interest*, 13(3).
- Lippmann, W. (1922). *Public Opinion*.
- Liu, R., Geng, J., Peterson, J. C., Sucholutsky, I., & Griffiths, T. L. (2024). Large language models assume people are more rational than we really are. arXiv:2406.17055.
- Luguri, J., & Strahilevitz, L. (2021). Shining a light on dark patterns. *J. Legal Analysis*, 13.
- Machiavelli, N. (1532). *The Prince*.
- Maron, D. J., et al. (ISCHEMIA Research Group) (2020). Initial invasive or conservative strategy for stable coronary disease. *New England Journal of Medicine*, 382, 1395–1407. [CHECK]
- Mathur, A., Acar, G., Friedman, M. J., Lucherini, E., Mayer, J., Chetty, M., & Narayanan, A. (2019). Dark patterns at scale: Findings from a crawl of 11K shopping websites. *Proceedings of the ACM on Human-Computer Interaction*, 3(CSCW). ✔
- Matz, S. C., Kosinski, M., Nave, G., & Stillwell, D. J. (2017). Psychological targeting as an effective approach to digital mass persuasion. *PNAS*, 114(48), 12714–12719. ✔
- McPherson, M., Smith-Lovin, L., & Cook, J. (2001). Birds of a feather. *Annual Review of Sociology*, 27.
- Mercier, H. (2017). How gullible are we? *Review of General Psychology*, 21(2).
- Mijs, J. J. B. (2021). The paradox of inequality: income inequality and belief in meritocracy go hand in hand. *Socio-Economic Review*, 19(1), 7–35. ✔
- Milgram, S. (1963). Behavioral study of obedience. *J. Abnormal and Social Psychology*, 67.
- Modirrousta-Galian, A., & Higham, P. A. (2023). Gamified inoculation interventions do not improve discrimination between true and fake news. *Journal of Experimental Psychology: General*, 152, 2411–2437.
- Muchnik, L., Aral, S., & Taylor, S. J. (2013). Social influence bias. *Science*, 341.
- Nisbett, R. E., & Wilson, T. D. (1977). Telling more than we can know. *Psychological Review*, 84(3).
- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251). [CHECK]
- Nyhan, B., Porter, E., Reifler, J., & Wood, T. J. (2020). Taking fact-checks literally but not seriously? The effects of journalistic fact-checking on factual beliefs and candidate favorability. *Political Behavior*, 42(3), 939–960. ✔
- Peisakhin, L., & Rozenas, A. (2018). Electoral effects of biased media: Russian television in Ukraine. *AJPS*, 62(3).
- Perry, G. (2013). *Behind the Shock Machine: The Untold Story of the Notorious Milgram Psychology Experiments*. The New Press. [CHECK]
- Przybylski, A. K., Murayama, K., DeHaan, C. R., & Gladwell, V. (2013). Motivational, emotional, and behavioral correlates of fear of missing out. *Computers in Human Behavior*, 29(4), 1841–1848. ✔
- Plato. *Republic*, Book VII (trans. Jowett).
- Reicher, S. (1984). The St. Pauls' riot: An explanation of the limits of crowd action in terms of a social identity model. *European Journal of Social Psychology*, 14.
- Reicher, S., Spears, R., & Postmes, T. (1995). A social identity model of deindividuation phenomena. *European Review of Social Psychology*, 6.
- Pew Research Center (2025). In many countries, views of the national economy are closely related to partisanship. ✔ (via summary)
- Roozenbeek, J., & van der Linden, S. (2019). Fake news game confers psychological resistance against online misinformation. *Palgrave Communications*, 5, 65. ✔
- Reuters (2024, 14 June). Pentagon ran secret anti-vax campaign to undermine China during pandemic. Special report. ✔ (via coverage)
- Roozenbeek, J., van der Linden, S., Goldberg, B., Rathje, S., & Lewandowsky, S. (2022). Psychological inoculation improves resilience against misinformation on social media. *Science Advances*, 8(34). ✔
- SEBI (2024, 23 September). Updated SEBI study reveals 93% of individual traders incurred losses in equity F&O between FY22 and FY24. Press release 37/2024. ✔
- Salganik, M. J., Dodds, P. S., & Watts, D. J. (2006). Experimental study of inequality and unpredictability in an artificial cultural market. *Science*, 311.
- Samuels, D., & Zucco, C. (2014). The power of partisanship in Brazil: Evidence from survey experiments. *American Journal of Political Science*, 58(1), 212–225. ✔
- Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025). On the conversational persuasiveness of GPT-4. *Nature Human Behaviour*.
- Tannenbaum, M. B., Hepler, J., Zimmerman, R. S., Saul, L., Jacobs, S., Wilson, K., & Albarracín, D. (2015). Appealing to fear: A meta-analysis of fear appeal effectiveness and theories. *Psychological Bulletin*, 141(6), 1178–1204. ✔
- Slothuus, R., & Bisgaard, M. (2021). How political parties shape public opinion in the real world. *American Journal of Political Science*, 65(4), 896–911. ✔
- Tappin, B. M., Wittenberg, C., Hewitt, L. B., Berinsky, A. J., & Rand, D. G. (2023). Quantifying the potential persuasive returns to political microtargeting. *PNAS*, 120(25). ✔
- Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of choice. *Science*, 211.
- van der Linden, S. Interview on *Speaking of Psychology* (American Psychological Association podcast).
- Vallone, R. P., Ross, L., & Lepper, M. R. (1985). The hostile media phenomenon: Biased perception and perceptions of media bias in coverage of the Beirut massacre. *Journal of Personality and Social Psychology*, 49(3), 577–585. ✔ (via summary)
- Walter, N., & Tukachinsky, R. (2020). A meta-analytic examination of the continued influence of misinformation. *Communication Research*, 47(2).
- Wang, A., Morgenstern, J., & Dickerson, J. P. (2025). Large language models that replace human participants can harmfully misportray and flatten identity groups. arXiv:2402.01908.
- Wang, Y. (2022). *The Rise and Fall of Imperial China: The Social Origins of State Development*. Princeton University Press. ✔ (via summary)
- Worchel, S., Lee, J., & Adewole, A. (1975). Effects of supply and demand on ratings of object value. *JPSP*, 32(5).
- Yang, S., & Lynn, M. (2014). More evidence challenging the robustness and usefulness of the attraction effect. *J. Marketing Research*, 51(4).
- Yao, L. (2024). Working paper: a randomised field experiment with the film *Wolf Warrior* on a Chinese streaming platform (362 participants). ✔ (read: abstract and conclusion; full title to confirm) [CHECK]
- Zajonc, R. B. (1968). Attitudinal effects of mere exposure. *JPSP*, 9(2).

**News, regulator and investigation sources** for the AI-people situations (CBC, DW, NPPA, CCPA, RBI, IRDAI, ASCI, FTC, KFF, Commonwealth Fund, Coffeezilla, Meta and OpenAI threat reports, Graphika, DFRLab, NewsGuard, FINRA Foundation and others) are listed with links in `simulation/ai_people/*/RESEARCH.md`.
**Podcast and video sources:** see the timestamped links in `sources/case_reports/1_trump.md` to `sources/case_reports/5_education_system.md`.

---

## Your to-do list for this draft
1. **Rewrite Sections 1 and 12 in your own words** (optional; every [TO WRITE] now has text, 4 Dec).
2. **Edit the "How this paper was made" note** at the top so every sentence is true.
3. **Check the [CHECK] items**, especially Maron 2020 (ISCHEMIA), Open Science Collaboration 2015, and the Milgram/Asch replication papers.
4. **Rewrite Sections 1, 12 and 14 in your own words.**
5. **Decide on length.** This draft is about 17,000 words including references. For a 6,000-word limit, shorten Section 6 (keep 6.2, 6.5, 6.7, 6.8), Section 4 (keep 4.2, 4.4, 4.7), and keep only the strongest finding from each topic in Sections 7–10.
6. **Add one figure:** a bar chart of the Canada table in Section 10.1 (10% → 25% → 65% → 10%) would show the paper's main point at a glance.
7. **Optional:** test 2–3 situations with real classmates (with consent and an ethics check) to see whether the AI people's directions hold.
