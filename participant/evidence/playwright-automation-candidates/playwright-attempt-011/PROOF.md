# Proof · playwright-automation-candidates

Attempt: `playwright-attempt-011`

## How this was made

The participant made four decisions: that the ideas are for the made-up shop's checkout; that the criteria are five
named criteria with fixed levels and a written rule; that the "second person" is fresh AI sessions deciding blind,
said plainly to be AI and not people; and that a round of second decisions is kept as it fell, with new readers
after any change.

An AI assistant (Claude) suggested those options, and wrote the criteria, the eighteen ideas and their facts, the
decisions, the check and this file. Eight further AI sessions read the work: six decided the ideas blind, two tried
to break it. No person other than the participant has read any of it, and no person has decided the ideas a
second time.

## The short version

- **Eighteen test ideas** for the made-up checkout: 7 automated, 5 kept manual, 6 dropped.
- **Five criteria** (how often the fault could come back, how settled what the test touches is, what a miss costs,
  what kind of question it is, what the test needs) and **a rule of six steps** that turns levels into a decision.
- **The rule was wrong twice, and was changed twice.** Adversarial readers showed that the first version automated
  one idea because it was cheap, and that the second called one idea covered when it was not.
- **Six blind AI readers, in three rounds, each reached the same decision as the file on 18 of 18 ideas.** That
  includes the first round, whose rule was wrong. So the match shows the rule can be followed. It does not show the
  rule is right.
- **No second person did this.** The quest asks for one.
- **The shop and every fact about it are invented,** by the same assistant that made the decisions.

## The acceptance criteria

| # | Criterion | Where it is shown |
|---|---|---|
| 1 | The criteria are written and used consistently | `participant/context/playwright/automation-criteria.md`. `logs/decision-check.txt` part 2: each idea's step, decision and named criteria are what the check's own copy of the rule gives for the idea's levels |
| 2 | Every idea has a decision of automate, manual or drop | `participant/context/playwright/candidate-decisions.md`, section 3. Part 2 of the log: 18 ideas, 7, 5 and 6 |
| 3 | Every decision names at least one criterion | The `Criteria` line of each idea. Part 2 of the log |
| 4 | At least three ideas are not automated | Eleven are not: part 2 of the log lists them |
| 5 | A manual decision says how it will be checked instead | The `Instead` line of C-05, C-07, C-09, C-14 and C-15: who, when, how, and what happens if it fails. The check tests the form, not that it could be done |
| 6 | A reviewer reapplying the criteria reaches the same decision for at least three of every four ideas | Part 4 of the log: in round 3, two readers, 18 of 18 each. **They are AI sessions, not a reviewer and not people** |
| 7 | No decision relies only on how easy it is to automate | Part 3 of the log. No idea names C alone, and the rule never automates on cost. **Two steps keep tests manual partly for ease of upkeep or of access, and say so**: see below |

## The decision I was least sure of

The quest asks for this. It is **C-18, the form of the order reference**, and it is about criteria 1 and 7.

In the first version it was **automated**. Its value was low, but the rule then had a step that automated a low-value
check when it ran on every change and needed no browser. The first adversarial reader pointed out that "runs on
every change" followed from "needs no browser" in this shop, so the step came down to "it is cheap". That is a
decision made on ease alone, which criterion 7 forbids. The rule was changed: every annoyance is now dropped, and
C-18 is **dropped**.

I am still not sure. When it was automated, both round-1 readers said, unasked, that they would drop it. Once it
was dropped, four later readers said they would keep it: a one-line test is nearly free, and a malformed reference
might break a support lookup. If that were a fact of this shop, the miss would not
be an annoyance, its value would rise, and the same rule would automate it. So the decision rests on one judgment,
that a badly formed reference harms nobody, and one reader called it the least robust of the eighteen.

## Where ease still decides, and why I left it

Criterion 7 says no decision may rely only on ease. Three decisions come close, and none is an automation:

- **C-05 and C-09** are kept manual by step 4 because the checkout page is being rebuilt, and a test of it would be
  rewritten every sprint. That is ease of upkeep. They name V and S: the value is why they are still checked by
  hand.
- **C-14** is kept manual by step 5 because the answer is on another company's dashboard. It names V, F and C.

In each, what is given up is the automation, not the check.

## Where the important artifacts are

- The criteria: `participant/context/playwright/automation-criteria.md`
- The decisions: `participant/context/playwright/candidate-decisions.md`
- The check: `participant/tests/playwright/tools/automation-candidates-check.ts`
- The check's output: `participant/evidence/playwright-automation-candidates/attempt-001/logs/decision-check.txt`
- In `participant/evidence/playwright-automation-candidates/playwright-attempt-011/logs/`:
  - `second-decisions/`: for each of three rounds, the packet the readers were given, the criteria at the time, the
    file's decisions at the time, and each reader's answers
  - `round-1-result.txt`, `round-2-result.txt`: what the check said of the earlier rounds when they were made
  - `independent-read.txt`: what all eight readers found, what was changed, and what was not

## Stretch goals

- **Score each idea and compare with the gut.** Done: each idea has a score, F + S + V + J + C, and a gut decision.
  Section 4 of the decisions file and part 5 of the log list where they differ. The score disagrees with the rule
  on 7 of 18 ideas and the gut on 2. The score is a poor guide: it is highest where a test is cheap, exact and run
  often, which is the mistake the quest warns about.
- **Revisit after a month.** Not done: a month has not passed. The date is 2027-02-01, in section 5 of the
  decisions file, with what would change.

## How to reproduce the behavior

From `participant/tests/playwright`, with Node 22.18 or later. It starts nothing and contacts nothing.

```
node tools/automation-candidates-check.ts
node tools/automation-candidates-check.ts --packet SOME-EMPTY-FOLDER
```

The first rewrites `logs/decision-check.txt` in the attempt folder. The second writes the file a second decider is
given. To decide the ideas again, give that file alone to someone who has not seen the decisions.

## What was tested or validated

- **The check passes: 72 checks.** 58 of them are trials in which the check spoils a copy of a document and must
  report it. They show the check can fail. They are not checks of the decisions.
- **It was attacked twice.** The first adversarial reader made 69 spoiled copies and the second 75, of which 23
  got through. The check was changed after each. Nobody independent has read it as it is now.
- **Round 3 is tied to the documents as they are:** its packet is, byte for byte, what the check makes from them now.
- **The secret scanner** found nothing in the files handed in.

## Remaining limitations

- **No person decided the ideas a second time.** Criterion 6 is shown with AI sessions of the same make.
- **The facts carry the judgment.** Whether a page is settled, or a miss is an annoyance, is decided when the fact
  is written. The readers were given the facts.
- **A 100% match is weak evidence here.** It was 100% when the rule was wrong. Seven ideas share the same levels.
- **Whoever holds the files can rewrite any of them,** the readers' answers included. The check cannot tell.
- **The rule is blunt.** Every annoyance is dropped. A manual check can stand as cover for a dropped idea.
- **The check is written for these documents.** An honest change to a decision fails some of its trials until the
  check is edited, and the decisions due on 2027-02-01 will do that.
- **That a level is right, a reason good, or a manual check doable,** is not tested.
- **The list is not the shop's test plan.** REQ-02, a valid code taking its percentage off, has no idea.
- **Steps of the rule that few ideas use:** step 2 decides one idea and step 5 one.
- **No test was written.** These are decisions about tests.

## Reflection

*Which test did you keep manual that a colleague would want automated, and what would change your mind?*

The keyboard one, C-09: placing an order with Tab and Enter and no mouse.

I know a colleague would want it automated because three of the readers said so without being asked. Their case is
good. A program can press Tab. If the test finds controls by their names and not by where they sit, it would
survive most of a redesign. And a redesign is exactly when the order of the controls gets broken.

I kept it manual because the rule says a test of a page that is being rebuilt every sprint is kept manual, and I
did not want to make an exception for the one I happen to like. The scenario in the quest is a suite full of tests
for a screen that changes every sprint. That is this screen.

What would change my mind: the page going quiet, which is what the date in February is for. Or a keyboard fault
reaching a customer while I was checking by hand, which would show the hand check is not being done well enough.
Or someone showing me the test written by names, run through two sprints of the redesign, and still passing for
the right reasons. That last one I could ask for now, and I have not.

What I learned doing it is less about that test. The first set of criteria looked fine and every blind reader
agreed with it, and it was automating something because it was cheap. Agreement told me the rule was clear. It took
someone trying to break it to tell me the rule was wrong.

## Sensitive values

No secret, token or password is in any file handed in, and none was used: the quest touches no application. The
shop, its requirements and every fact about it are invented. No real feature, customer, colleague or company is
described. The files hold no name, email address or home-folder path.
