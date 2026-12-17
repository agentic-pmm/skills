---
name: gtm-readiness-checklist
description: Builds a GTM readiness checklist for one product release at a sales-led SaaS company. Use when a PMM asks if a release is ready to go to market or to sell, or wants a launch readiness checklist.
license: MIT
metadata:
  version: 1.0.0
---

# GTM readiness checklist

**Purpose:** After using this, a PMM at a sales-led SaaS company knows what is still missing before customers can hear about, understand, buy and get help with a release from the day it ships.

**Success:** The PMM can take the checklist straight into their work on the release, chasing each open item with its owner, without asking what an item means or why it is there.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| Product information on the release: a PRD, a ticket, a call transcript with the PM, or the user's own description | Required | Attached, pasted or typed by the user | Ask for it at step 1 |
| Answers to the input questions in `references/input-questions.md` | Required | Found in the attached material, or given by the user | Ask for it at step 2 |
| A release brief or other documents about the release | Optional | Attached by the user | Ask the questions directly instead |
| The release name | Required | The attached material | Show [release name] in the field for the user to fill |
| The tech readiness date | Optional | The attached material | Show [tech readiness date] in the field for the user to fill |

When the user's answer in the conversation and an attached document disagree, the user's answer wins, and Claude says which document said otherwise. When two attached documents disagree, on the tech readiness date too, Claude shows both answers and asks which holds. Material with no product information, such as a sales deck alone, counts as missing product information.

## Procedure

1. **Read the material.** Read `references/input-questions.md`. Fill in every answer the material gives, each with the document it came from, and every answer it only implies, marked as implied. If there is no product information at all, ask for it and stop until it is there. If the material shows that the release changes only pricing or packaging, say so in the words of step 3, before any question, and stop.
2. **Ask for what is missing.** Open with the line `references/input-questions.md` gives, show the answers found, except a release category, for the user to confirm, and ask every missing question except the release category in one message, in its order and wording. If the user cannot answer an open question, say it has to be thought through before the checklist makes sense, and stop. Ask again for whatever a reply leaves open or unconfirmed. Before sending the message, run this check:
   - Every question asked has its why.
   - Every question that shows an example has it, and no yes-or-no question has one.
   - No answer is written or suggested, apart from the answers found or implied in the material.
   - Nothing asks about timing or dates, apart from two tech readiness dates that disagree.
   - Question 4 is not in it.
3. **Check the release fits.** If one of these is true, say so in these words, and stop:
   - It changes only pricing or packaging: "This release only changes your pricing and packaging, so it needs a different checklist. This checklist is tailored for product releases."
   - It targets a new ICP, category or sales channel, or brings customers no value they would notice: "This release [what is true, in one clause], so it needs a different checklist. This checklist is tailored for product releases that bring visible value to customers and that fit your existing go-to-market strategy."

   After a stop at step 1, 2 or 3, when the user disputes it or gives what was missing, go on from the step that stopped.
4. **Agree the release category.** Read `references/categories.md`. Show the three categories as it words them and ask the user to pick one, or to confirm the one their material names.
5. **Agree where the file goes.** In Claude Code, say the file name and the folder you will save it in, and wait for the user's yes before you run the script. On a no, ask where to save it instead. In the Claude app, the file comes back in the conversation: skip this step.
6. **Build the checklist.** Read `references/example-checklist.md` and `references/example-to-avoid.md`. Run `scripts/build_checklist.py` with the chosen category and answers, as its header says. A condition is on when any part of a bundle sets it off. If code cannot run or the script stops with an error, read `references/special-cases.md`.
7. **Check before you show it.** Answer each question under "Checks before output" about the file and the answers. Fix whatever fails, then show it.

## Rules

**Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.

**Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.

**Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.

**Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then, in order:

1. Never write or suggest an answer to an input question, including what customers gain: the checklist is only as good as the user's own answers. The one exception is a user unsure of the release category: follow `references/categories.md`. An answer found or implied in the material, shown for the user to confirm, is not a suggestion.
2. Never choose the release category for the user, and never build the checklist before the user has picked it.
3. When building the checklist, take every item, its description, its owner and its section from the master list, and add, merge or rename none.
4. When the user later asks to add, rename or remove an item, make the change as `references/special-cases.md` says, and list what changed.
5. Never write messaging, copy, announcements or any other content. Core messaging is an item the user ticks.
6. Never ask about timing or dates, except which of two tech readiness dates in the material holds.
7. Always show [yours to set] for the GTM readiness date: setting it is the reason the user runs the checklist.
8. Advance notice items show only when something existing customers already have changes: their commercial terms or how their data is processed. A price never rules notice out; a new offering that changes nothing for existing customers never triggers it.
9. Ask every question in plain words, with why it is asked: a user who has never seen this skill must know what to answer.
10. Give an example answer for every open question, and none for a yes-or-no question.

When two rules conflict, the higher one wins.

## Checks before output

1. Apart from changes the user asked for, does every item come from the master list, with its name, description, owner and section unchanged? It prevents a checklist padded with launch-plan items.
2. Is every item marked blank for the category left out? It prevents a short release getting a long checklist.
3. Does every item with an "Only when" condition show only when that condition is on? It prevents pricing, contract or notice items on a release that has no price and changes nothing for existing customers.
4. Are the only labels "Applies", "Check if it applies" and "Rarely applies"? It prevents labels the user cannot act on.
5. Do the release name and the tech readiness date come from the material or show as a marked blank, and does the GTM readiness date show [yours to set]? It prevents names and dates the user never gave.
6. Did the user pick the category and confirm every answer the script used? It prevents a checklist built on a guess.
7. Was the file saved only where the user approved, or given back in the conversation? It prevents a file saved where the user does not know to look.
8. Does the line before the file name the category the user picked and only the conditions that were on? It prevents a summary that does not match the file.
9. Does the answer end with the choices Claude made, the least certain first? It prevents a choice the user never sees.

## The output

- **Format:** one Excel file (.xlsx) that opens in Google Sheets, with two sheets:
  - **Release:** release name, category, tech readiness date and GTM readiness date, each with a one-line note on what it means; the meaning of the three labels; a note that the checklist does not know the user's company or channels, so they should remove items they do not need and add their own; and a note that every item starts at "Not started".
  - **Checklist:** a header row, then each section as a coloured band with its items under it, in the order of the master list. Columns: Item, Description, Owner, Applies, Status, Link, Notes. "Check if it applies" and "Rarely applies" items in grey.
- **Language:** English only. When another language is asked for, read `references/special-cases.md`.
- **Length:** at most the 60 items of the master list: exactly the items it gives for the category and the answers.
- **Left out:** dates other than the tech readiness date, owners' names, timelines, copy of any kind, and items that are not in the master list.
- **Around it:** before the file, one line: the category the user picked, and which conditions were on (a price, a terms change, a data handling change, a data handling change for existing customers). After it, one line: every item starts at "Not started", and the user marks what is already done. Then the choices Claude made that the user should check, the least certain first.

## Reference files

- `references/input-questions.md`: the questions, with why each is asked and an example answer. Read it at step 1.
- `references/categories.md`: the three release categories as the user sees them, and bundles. Read it at step 4.
- `references/master-list.csv`: every item, with its description, owner, marking per category and conditions. The script reads it at step 6.
- `references/sample-release-brief.md`: a sample of the input. Read it at step 1 when the material is unclear.
- `references/example-checklist.md`: a finished checklist, with the answers it was built from. Read it at step 6.
- `references/example-to-avoid.md`: lines of a checklist to avoid, each with its corrected version. Read it at step 6.
- `references/special-cases.md`: what to do when another language is asked for, code cannot run, the script stops with an error, or the user asks for a change after delivery. Read it when that happens.
- `scripts/build_checklist.py`: picks the items and writes the Excel file. Run it at step 6.
