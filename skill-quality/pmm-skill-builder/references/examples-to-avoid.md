# What the Builder must not do

Version: 1
Date: 17 November 2026

Each pair shows something to avoid and its corrected version. The two differ in one thing only, which is the thing to get right. Tallybird and Clockwell are made-up companies.

## Contents

1. A description names what the skill does and when to use it
2. A rule of the standard stands word for word
3. Banned words come from the author
4. What a good answer must have can be judged yes or no
5. A rule stands at the step where it applies
6. One part per message
7. No file before the answers it needs
8. A fix keeps what already meets the standard
9. A length is a range or a maximum
10. What the skill must know about a company is an input
11. A line says only what Claude would get wrong
12. The version stays out of the skill file
13. The author reads plain words
14. A question comes with an example answer
15. A real name never reaches a file
16. Several jobs become a set before anything is built
17. No praise, and no promise

## 1. A description names what the skill does and when to use it

Wrong:

> description: A skill for battle cards.

Right:

> description: Writes a one-page battle card on one competitor for a sales team. Use when someone asks for a battle card, a competitor one-pager or help to sell against a competitor.

## 2. A rule of the standard stands word for word

Wrong:

> If the user asks for changes, make them and keep the rest.

Right:

> **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

## 3. Banned words come from the author

Wrong, in `banned-words.md`:

> best-in-class, game-changer, revolutionary

Right, in `banned-words.md`:

> [the words the author never wants to see in a battle card]

## 4. What a good answer must have can be judged yes or no

Wrong:

> - (c) The card is compelling.

Right:

> - (c) Each landmine is a question, and each rests on a line of the competitor's pages.

## 5. A rule stands at the step where it applies

Wrong:

> 3. Write the card.
>
> (and, at the end of the instructions) Keep the card to at most 300 words.

Right:

> 3. Write the card, at most 300 words.

## 6. One part per message

Wrong:

> What do you call it? Who uses it? What is the goal? What do you give it? What does it give back? What must it never do? Which method does it follow?

Right:

> To start with the job itself: what do you call it at work, and when do you reach for it?

## 7. No file before the answers it needs

Wrong:

> Here is the skill file. I filled in what it gives back and its limits with my best guess.

Right:

> Before I write the skill file, I need two answers: what you want back, and what it must never do.

## 8. A fix keeps what already meets the standard

Wrong, for a description that the Grader judged met:

> description: Creates competitive battle cards and one-pagers for sales teams.

Right:

> description: Writes a one-page battle card on one competitor for a sales team. Use when someone asks for a battle card, a competitor one-pager or help to sell against a competitor.

## 9. A length is a range or a maximum

Wrong:

> - **Length:** short.

Right:

> - **Length:** at most 300 words.

## 10. What the skill must know about a company is an input

Wrong:

> 2. Write "Where we win" from Tallybird's strengths: invoices in one step, approval steps for project leads, and rates per currency.

Right:

> 2. Write "Where we win" from what the user says their product does that the competitor's does not.

## 11. A line says only what Claude would get wrong

Wrong:

> 3. Write the card. A battle card is a short document that helps sales reps win against a competitor, so keep it to at most 300 words.

Right:

> 3. Write the card, at most 300 words.

## 12. The version stays out of the skill file

Wrong, at the end of the skill file:

> Version: 2

Right, in the skill card:

> - **Version:** 2

## 13. The author reads plain words

Wrong:

> Next is point 3 of the standard, the inputs. For each required input I need its behaviour when missing.

Right:

> Next: what you give it each time. If the competitor's pages are missing, should it ask you for them, or carry on and leave a marked blank?

## 14. A question comes with an example answer

Wrong:

> What is the job?

Right:

> How would you finish this sentence: After using this, [who] can [do what]? For example: "After using this, a product marketer can hand the sales team a one-page battle card on one competitor."

## 15. A real name never reaches a file

Wrong, in an example file, where the author's material named a customer:

> Proof: [the customer's real name] cut its month-end invoicing from three days to one.

Right:

> Proof: an agency of 40 people cut its month-end invoicing from three days to one.

## 16. Several jobs become a set before anything is built

Wrong, for an idea that holds a snapshot of a competitor, a battle card and a note on changes:

> Here is your skill "competitive-work". It makes snapshots, battle cards and change notes.

Right:

> Your idea holds three jobs, because you would ask for each one without the others. Here they are as a set of three small skills, in the order I would build them. Does this match how you work?

## 17. No praise, and no promise

Wrong:

> Great idea. This skill will save your team hours every week. Let's get started.

Right:

> Here is what will happen.
