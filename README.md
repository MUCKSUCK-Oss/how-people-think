# How People Think

**How are people's choices steered by companies, media, institutions and the people they trust, and what protects them?**

An independent research project by **Maulik** (Class 11, India), started October 2026. It combines old writing on persuasion, published psychology experiments, real cases from India and abroad, and two kinds of simulation: a rule-based agent model, and experiments with AI "people" whose predictions were written down and dated before each run (not in an official registry).

📄 **Current paper:** [`paper/journal/paper.md`](paper/journal/paper.md) (corrected 28 December 2026 after a full check of its claims, numbers and references). [`paper/draft_v3.md`](paper/draft_v3.md) is an old version with known mistakes.

---

## Main findings so far

**AI-people experiments** (2,926 decisions, 8 topics). AI people are not real people: these are ideas to test, and most groups are small (14 to 48).

| Finding | Example |
|---|---|
| In some decisions, a personal story moved choices more than anything else | Study in Canada through an agent (about ₹30 lakh): 10% with basic facts, 25% with the agent's promises, **65%** when a neighbour's story and "300 people from here have gone" were added. A stent: 43%, and **93%** after a neighbour's and a cousin's stories |
| In other decisions, a story did little or nothing | Birth hospital: 50% to 43% after a close friend's story. Crypto token: 62% to 67% after a friend's gains |
| Honest disclosure worked in some cases and not in others | Canada: 65% to 10%. Stent: 100% to 29%. Private college: no change (20% before and after). Instant loan: 57% to 43%, two of 14 people |
| Party supporters judged a policy by who proposed it | The same policy scored 5.5 of 7 from their own party and 2.9 from the rival. Party loyalty was written into these AI people, so the size means little |
| Fake "local" accounts moved the undecided, and exposing them backfired on the sender | 12 fake parent posts cut vaccination from 62% to 31% (undecided parents 88% to 0%). A label saying a foreign government ran them brought it to 75% |
| Loud selling could backfire | Crypto token: 62% to 47% after an influencer's "LAST CHANCE" message |
| Hidden fees lost buyers when an honest price was in view | A dearer but honest ticket site kept 50% of buyers; the same site with fees added at checkout kept 21% |
| Obvious tricks could undo a quiet one | Phone-only cancelling kept 42% paying (8% with an easy button). With guilt buttons and other loud tricks added: 4%, plus 4% who took a discount |
| An unfair price put people off more than lost privacy | "The same seat is $279 for other users" cut flight booking from 43% to 14% |

**Rule-based simulation** (1,000 simulated people, tricks tuned to published experiments):
- Single tricks move a 50/50 choice by 6–21 points.
- Five tricks together move it from 50% to about 87%, a shift of 37 points. Part of this size is built into the model.
- The default is the strongest single trick, largely because it was set to match a human study.
- Slowing down protects more than learning the tricks in advance.
- Across 1,408 combinations of assumptions (SALib), the five tricks together always beat every single one.

⚠ **AI people matched humans in direction on 3 of 3 classic experiments, but came close in size on only 1.** All AI-people results are read as directions, not exact human percentages. Details and limits: [`paper/journal/paper.md`](paper/journal/paper.md), "Study 2" and "Limitations".

---

## Repository layout

```
paper/                     The paper
  journal/                 current paper (paper.md, paper.html)
  draft_v3.md              old draft with known mistakes, kept as a record
  archive/                 earlier drafts and the strict review of draft 1

simulation/
  requirements.txt         Python packages (for the SALib / NDlib checks only)
  rule_based/              agent-based model of stacked tricks (standard library only)
  ai_people/               experiments with AI "people", predictions written first
    ai_person.py           shared helper: one fresh AI-person call
    classics/              method check: framing, default, sunk cost vs human results
    universities/          coaching ads, private colleges, study-abroad agents
    healthcare/            stents, MRIs, private-equity hospitals
    targeting/             instant-loan apps, personalised prices
    politics/              the same policy under different party labels, 8 countries
    state_ops/             fake-account campaigns (secret agencies, meme wars), 8 countries
    fomo/                  FOMO and risky investing, 8 countries
    movies/                invented army and spy films, 8 countries
    corporations/          drip pricing and subscription traps, 6 countries
    earbuds_pilot/         the first test of the method (superseded)
    RELATED_WORK.md        papers on using AI models to simulate people

sources/                   Evidence collected before writing
  books/                   reading notes: Le Bon, Bernays, Lippmann, Machiavelli, Plato
  case_reports/            five case reports from podcast and lecture transcripts
  topic_notes/             passages and notes by topic
  wtf_podcast/             WTF podcast episode index and notes
  transcripts/             lists of videos and fetch logs (transcript text is not uploaded)

docs/
  PROJECT_PLAN.md          topics, status and order
  progress_log/            dated progress summaries
  planning/                early literature review, bibliography, research gaps
```

Every AI-people study folder follows the same pattern:

| File | What it is |
|---|---|
| `RESEARCH.md` | the evidence the situations were built from (news, regulators, papers) |
| `PREDICTIONS.md` | predictions and design, **committed before any data** |
| `RESULTS.md` | results, the honest check of each prediction, and limits |
| `*.py` | the experiment and its analysis script |
| `data/` | every raw AI-person answer (JSON) |
| `output/` | run logs and analysis printouts |

---

## How to reproduce

**Rule-based simulation** (Python 3, no extra packages):
```bash
cd simulation/rule_based && python3 sim.py
```

**Robustness checks** (SALib and NDlib):
```bash
python3 -m venv simulation/.venv && simulation/.venv/bin/pip install -r simulation/requirements.txt
```
```bash
cd simulation/rule_based && ../.venv/bin/python salib_test.py && ../.venv/bin/python ndlib_check.py
```

**Re-analyse the AI-people data** (no AI calls needed, standard library only):
```bash
cd simulation/ai_people/healthcare && python3 analyse_health.py combined
```

**Run new AI-people decisions** (needs the `claude` command-line tool, logged in to a Claude plan):
```bash
cd simulation/ai_people/targeting && python3 targeting.py pilot
```

Each AI person is a separate, fresh call to Claude Haiku. The person has no tools and no memory, and it is not told it is part of an experiment.

---

## Research rules followed
1. **Research each topic before simulating it.**
2. **Write predictions and commit them before running.** Wrong predictions are reported as wrong (62 of 118 fully right).
3. **Small pilot first.** If a design change is needed, record it before re-running.
4. **Label what was actually read.** Most papers were checked through abstracts or reliable summaries; anything unconfirmed is marked **[CHECK]**.
5. **Balance:** cases from India and abroad, and from both left and right.

## Status
- **Done (researched, simulated and in the paper):** universities, healthcare, personal targeting, world politics (party labels in 8 countries), secret agencies and meme wars (fake-account campaigns, 8 countries), FOMO (risky investing, 8 countries), corporations (drip pricing and subscription traps, 6 countries), movies and propaganda (8 countries).
- **Still to fix in the paper:** sources for the podcast episodes and most of the historical cases, and one reference (Roozenbeek & van der Linden, 2019) whose 2026 correction I have not been able to read.
- **Not yet done:** testing the key results with real people (with consent and an ethics check).

## Copyright and privacy
- Book texts and full podcast or video transcripts are **not** included; only short quotes and my own notes are.
- Contact details are kept out of this repository.

---
*Maulik, 2026. Feedback is welcome.*
