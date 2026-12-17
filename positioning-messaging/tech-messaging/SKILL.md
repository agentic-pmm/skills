---
name: "tech-messaging"
description: Builds a messaging house for a technical product, with proof an engineer can check. Use when someone asks for product messaging, a messaging house, value pillars or key messages.
license: MIT
metadata:
  version: 1.0.0
---

# Tech messaging

**Purpose:** After using this, a product marketer can hand writers and sales a messaging house for a technical product in which every claim rests on a fact an engineer can check.

**Success:** Marketing lifts its lines into a page or a deck without re-checking them, and nobody technical contradicts them in a sales call.

Technical buyers read messaging the way they review a pull request: they look for the line that is wrong, and one overclaim makes them discount everything around it. So every line says exactly as much as its proof supports.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| **Product facts:** docs, spec sheet, feature list, pricing, limits, launch phase | Required | Files the user attaches, or the user in the conversation | Ask for them |
| **The audience:** who buys and who uses the product, and which of them comes first | Required | As above | Ask for it |
| **The alternative:** what customers use or do today, such as a category of product, building it themselves, or nothing | Required | As above | Ask for it |
| **The problem:** what the alternative costs customers, from interviews, call notes, reviews or tickets | Required | As above | Ask for customers' words. If the user has none, ask them to describe the problem, and mark the Problem line [not yet in customers' words] |
| **A roadmap** | Optional | A file the user attaches, or the user in the conversation | Admit names what is missing in this launch phase, never that it is coming |
| **A positioning document** | Optional | A file the user attaches | For and Instead of rest on the user's answers alone |
| **Existing messaging** | Optional | A file the user attaches, or pasted text | The document has no part "What changed" |
| **A style guide** | Optional | A file the user attaches | The voice of `references/technical-voice.md` applies. A guide wins where it differs from the skill's files |

Write no part of the canvas until all four required inputs are there, even when the user wants speed: a canvas built on guesses is the one an engineer takes apart. When an input is there but thin, such as a feature list without numbers, ask once for more detail before writing. What the user still cannot give becomes a gap in square brackets.

Where two inputs disagree on a product fact, product documents (docs, spec sheet, pricing) win over marketing copy and over the request. Where they disagree on the audience or the alternative, ask the user which holds.

A roadmap says what is planned, not what is true: it can tell an Admit that a limit is "not yet", and it never feeds Say or Prove.

## The canvas

Four lines on top:

| Line | What goes in |
|---|---|
| **Promise** | One sentence a customer could repeat to a colleague |
| **For** | The one audience written for first |
| **Instead of** | The main alternative |
| **Problem** | What the alternative costs them, in their words |

Then three to five pillars of five rows each:

| Row | What goes in |
|---|---|
| **Answers** | The alternative this pillar answers |
| **Say** | The claim, in at most eight words |
| **Mean** | What changes for the customer, in one sentence |
| **Prove** | Three facts an engineer can check |
| **Admit** | One thing the product does not do, or not yet |

## Steps

1. **Read** everything the user gave before asking anything.
2. **Check the inputs.** Show one line per input: found, thin or missing, and where. Read `references/intake.md`, ask in one message for what "Inputs" says to ask for, and ask the user to answer in as much detail as they can. If the user gave existing messaging, read `references/existing-messaging.md`.
3. **Fill For, Instead of and Problem.** For is one audience: a promise written for four reads as written for none. If the material names several and no first one, ask.
4. **Collect the facts.** Read `references/claim-rules.md`. List each fact with its number, unit and condition, its source, and when it is true, such as "as of Beta". Marketing copy is not a source: "easy-to-use console" in a brochure is a claim waiting for proof.
5. **Group the facts into pillars** by the alternative they answer: against which alternative does this fact matter? Two pillars may answer the same alternative if their facts differ. Facts that every alternative also has go to the Foundation line. Pick the three most specific facts per pillar for Prove.
6. **Write each pillar from the middle out.** Read `references/example-canvas.md` first.
   - Mean first: what changes compared with the alternative in Answers, with the customer as subject. Stop at the first consequence they would act on: technical readers discount end-states such as "more time for what matters".
   - Then Say: a compression of the Mean, not a new idea, and a plain statement, never an abstract noun such as "Openness".
   - Then Admit: what the customer still does themselves, a trade-off, or what is missing in this launch phase.
   - Last the Promise: what the Means add up to, as a customer would say it out loud.
7. **Read every pillar both ways.** Top down: does the Say lead to the Mean without stretching? Bottom up: would an engineer, given only the Prove facts, write the same Mean? If not, cut the Say back or list the missing proof under open items. Never inflate the Mean.
8. **Run the skeptic pass.** Read `references/technical-voice.md`. For the Promise and each Say and Mean, pick the two or three questions the sharpest reader would ask. Answer each from the material or list it as a gap. If an honest answer weakens a claim, rewrite the claim to what survives. Then apply the voice, and read `references/language-reference.md`: a word or phrase on that list never stands on its own. Keep it only where the same line gives the fact that the list's right-hand column asks for, and replace it everywhere else.
9. **Write the descriptions.** 25 words: the Promise plus what the product is. 50: adds For and the main mechanism. 100: adds one line per pillar. Nothing new appears at a longer length.
10. **Check the draft.** Read `references/examples-to-avoid.md`. Answer each question under "Checks before output" with yes or no, and rewrite whatever fails.
11. **Deliver.** Read `references/canvas-template.md` and write the document in its form.

Only when the user asks for audience angles, a map from the canvas to deliverables, or versions for several brands, markets or languages: read `references/extras.md`.

## Rules

These three rules rank above the rules below.

1. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
2. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
3. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then, in order:

4. **No proof, no claim.** A Say stands only on Prove facts from the material. A Say with no fact is left out and listed under open items; a Prove row short of three facts shows each missing one as a gap.
5. **Never more than the source.** Tighten the words, never the claim upward: a line that says more than its fact, or a Promise or description that says more than the Mean rows, is cut back.
6. **Flag, never clear.** Comparisons, superlatives such as "fastest" or "only", and claims on security, privacy, compliance, uptime or pricing go under open items with the role that checks them, such as engineering or legal: these are the lines a technical or legal reader tests first.
7. **The swap test.** If the alternative in Answers could print a Say unchanged, rewrite it. "Reliable and secure" fails; "Restores tested every night" might not.
8. **One fact, one pillar.** A fact that fits two pillars shows that they overlap: merge them, or place the fact where it is strongest.
9. **Categories, not names.** Answers and Instead of name alternatives as categories. A named competitor belongs in a battlecard, which needs a dated baseline and legal review.
10. **Three to five pillars.** Three by default. A fourth or fifth only if it answers another alternative or rests on other facts, and passes rules 4, 7 and 8. Fewer where the facts support fewer, with what is missing under open items.
11. **Smaller, not longer.** When a line cannot hold its claim within its length, the claim gets smaller.

When two rules conflict, the higher one wins.

## Checks before output

Each is answered yes or no from the draft and the user's material.

1. Is every name, figure, quote, date and claim in the user's material, and everything else a gap in square brackets?
2. Does every Say rest on three Prove facts, or on fewer with the rest shown as gaps?
3. Does every pillar pass the two-way read of step 7?
4. Would each Say be untrue if the alternative in Answers printed it?
5. Does each fact stand in one pillar only?
6. Does every pillar admit one real limit?
7. Is every claim that rule 6 names under open items, with who checks it?
8. Does every word or phrase from `references/language-reference.md` that stands in the document, outside quoted lines, have its fact in the same line?
9. Do the Promise and the descriptions say no more than the Mean rows?
10. Is every Say at most eight words, is each description within its length, and are the three parts together within theirs?

## The output

- **Format:** one Markdown document in the conversation, with three parts: the canvas, the descriptions, then open items.
- **Language:** the language of the request.
- **Length:** at most 800 words for the three parts with three pillars. Each further pillar adds at most 120 words, and any further part at most 200.
- **Left out:** landing pages, decks, emails and battlecards: when the user asks for one, deliver the document and say that the asset is written from it.
- **Around it:** before the document, the input check of step 2; after it, the choices made.
