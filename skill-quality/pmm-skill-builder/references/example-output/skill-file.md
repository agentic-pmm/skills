---
name: battle-card
description: Writes a one-page battle card on one competitor for a sales team. Use when someone asks for a battle card, a competitor one-pager or help to sell against a competitor.
---

# Battle card

This skill writes a one-page battle card on one competitor, for a product marketer who hands it to the sales team.

Success: a sales rep can use the card in a call without asking what a line means.

## Inputs

- The competitor's name: required, from the user.
- What the competitor says about itself, as a snapshot or as the text of its public pages: required, from the user, pasted or attached.
- What the user's product does that the competitor's does not: required, from the user.
- Proof points, such as customer results and quotes: optional, from the user.
- Notes from sales calls: optional, from the user.

If a required input is missing, ask for it before writing. If no proof points are given, leave out the "Proof" part. If no notes from sales calls are given, write the landmines from the competitor's pages alone, and say so in one line under the card.

## Steps

1. Read what the competitor says about itself and list its claims.
2. Write "Where they are strong" and "Where we win".
3. Write the "Landmines": questions a rep can ask that show a weakness of the competitor.
4. Read `banned-words.md` and `example-to-avoid.md`. Check the card against the checks below, and fix what fails.
5. Show the card to the user.

## Rules

The first three rules are rules of the quality standard, and they rank above the others.

1. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
2. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
3. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.
4. Keep the card to at most 300 words.
5. Explain at most three weaknesses of the competitor, each in one line.
6. None of the words in `banned-words.md`.

When two rules conflict, the higher one wins.

## Checks

Before showing the card, answer each question and fix what fails:

- Does every claim about the competitor come from what the user gave?
- Is the card at most 300 words?

## Output

One page of plain text with four headings: Where they are strong, Where we win, Landmines, Proof. It leaves out the price of the user's own product, anything on its roadmap, and anything about the competitor's people.

## Files

- `example-battle-card.md`: a battle card that worked well. Read it before the first draft, at step 2.
- `example-to-avoid.md`: a line to avoid, with its corrected version. Read it at step 4.
- `banned-words.md`: the banned words. Read it at step 4.
