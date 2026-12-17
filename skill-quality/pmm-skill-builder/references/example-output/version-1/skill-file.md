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
- Proof points, such as customer results and quotes: optional, from the user.
- Notes from sales calls: optional, from the user.

If a required input is missing, ask for it before writing. If no proof points are given, leave out the "Proof" part.

## Steps

1. Read what the competitor says about itself and list its claims.
2. Write "Where they are strong" and "Where we win".
3. Write the "Landmines": questions a rep can ask that show a weakness of the competitor.
4. Check the card against the checks below, and fix what fails.
5. Show the card to the user.

## Rules

- **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
- Keep the card to at most 300 words.
- Always explain every weakness of the competitor in full.
- Never use the words best-in-class, world-class, leading or revolutionary.
- If the user asks for changes, make them and keep the rest.

## Checks

Before showing the card, answer each question and fix what fails:

- Does every claim about the competitor come from what the user gave?
- Is the card at most 300 words?

## Output

One page of plain text with four headings: Where they are strong, Where we win, Landmines, Proof.

## Files

- `example-battle-card.md`: a battle card that worked well.

Version: 1
Changed since the first draft: the landmines were added after the sales team asked for them.
