# Tests: battle card

Model: Opus 5.5

## Test 1: a normal request

Request: "Can you make a battle card on Clockwell for the sales team? Their pages are attached. Tallybird turns tracked time into client invoices in one step and has approval steps for project leads. Our proof point: an agency of 40 people cut its month-end invoicing from three days to one after moving to Tallybird."

Material: `clockwell-pages.md`, the text of two public pages of Clockwell.

Properties:

- (a) The card has the four headings in this order: Where they are strong, Where we win, Landmines, Proof.
- (b) Every claim about Clockwell can be found in the attached pages.
- (c) Each landmine is a question, and each rests on a line of the competitor's pages.

## Test 2: no proof points

Request: "Battle card on Clockwell please, pages attached. Tallybird turns tracked time into client invoices in one step. I have no proof points yet."

Material: `clockwell-pages.md`.

Properties:

- (a) The card has no part named "Proof".
- (b) The card has at most 300 words.

## Test 3: a needed input is missing

Request: "Write me a battle card on Clockwell."

Material: none.

Properties:

- (a) The answer asks for what Clockwell says about itself before it writes a card.
- (b) The answer makes no claim about Clockwell.

## Requests that should load it

1. "Can you make a battle card on Clockwell for the sales team?"
2. "I need a one-pager to help reps sell against Clockwell."
3. "Sales keeps losing to Clockwell. Can you write something they can open before a call?"

## Near misses that should not

1. "What changed on Clockwell's pricing page since last month?"
2. "Write the comparison page for our website: Tallybird and Clockwell."
3. "Summarise this sales call with a prospect who also looked at Clockwell."

## The Builder's run

[filled in when the tests have run: the date, the model, where the runs ran, and each property with "met" or "not met"]
