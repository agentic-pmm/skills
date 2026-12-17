---
name: positioning-canvas
description: Fills a one-page positioning canvas for one product from the user's own research. Use when someone has done customer calls and a competitor scan and asks for a positioning canvas.
license: MIT
metadata:
  version: 1.0.0
---

# Positioning canvas

**Purpose:** After using this, a product marketer can show their team a one-page positioning canvas for one product, where every field rests on their own research.

**Success:** The CEO, product and sales can agree or disagree with each field in one working session, because each field shows the evidence it stands on and the weak spot of the positioning is named.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| Customer evidence: call notes, transcripts or interview notes, ideally answering how they found the product, what they were looking for, what else they evaluated and why they chose it | Required | The user, pasted or attached | Ask for it and wait. Without it the alternatives, value and best-fit fields would be guesses. Suggest calls with people in a stated target segment, rather than test users, plus two questions: what would they do without it, and who pays |
| Competitor scan or list of alternatives | Required | The user | Carry on, build the alternatives only from what customers named, and mark [no competitor scan given] under the table |
| Product notes: what the product does today | Required | The user: notes, a deck, a walkthrough, a spec | Ask for it and wait. Unique attributes need it |
| Internal views: what the CEO, product, sales and marketing want to say | Optional | The user | Leave the market category without the "words to avoid" line unless the material gives them, and say internal views were not given |
| Earlier positioning or website copy | Optional | The user | Nothing changes. With it, say in the notes where the canvas departs from it |
| Style guide | Optional | The user | Use `references/banned-words.md` alone |

When the request, the user's notes or a sales deck disagree with the product notes on what the product does, the product notes win, and Claude names the disagreement in the notes. When what customers say and what the company says about itself disagree, the customer evidence wins for alternatives, value and best fit, and Claude names the disagreement.

## Procedure

1. **Read everything first.** Read `references/example-canvas.md` with `references/sample-input.md`, and `references/unusual-cases.md`. Say back in 3 to 5 lines what the product does and what the customer evidence says, each figure with who said it, then list every required input that is missing, including the competitor scan, and every optional one. If the material does not say whether the launch is to a new buyer, ask once and carry on.
2. **Competitive alternatives** (rule 5). Read `references/examples-to-avoid.md` pair 1 first. Include doing it by hand or doing nothing when customers named it. Mark any scan group in the table "from the scan, no customer named it", and say under the table which stay out. Write how many calls named each alternative as its evidence.
3. **Unique attributes** (rule 6). Check each against the product notes and the competitor scan, one alternative at a time. A scan line that says what an alternative does says nothing about what it lacks, so name every alternative in the table that the material does not compare on that attribute, each tool by its own name ("Excel and WhatsApp", never "doing it by hand"). Put the hardest to copy first. Say under the list which capabilities from the product notes stay out, and why.
4. **Value** (rules 7 and 8). In the customer's words where a quote exists, with the speaker. Each line, its intended value included, serves one attribute. Where no cost is given, write the gap in brackets.
5. **Trends that help,** as part 9 of the output sets them.
6. **Best-fit customers.** Write who gets the most value: company type and size, the team, the buyer and the moment they feel the pain. Mark any figure that comes from one source only (rule 2). If the material does not say who signs or pays, write [who pays: <who to ask> would fill it].
7. **Market category.** Choose a category buyers already search and budget for, and say which corner of it the product wins. Weigh a specialist category against a corner of the product's current one, and say in the notes why. Mark it [not shown in the material: <what shows it>] where nothing shows buyers search or budget for it. Name the words to avoid if the material shows a reason.
8. **The positioning in one sentence, what makes it different, and the risk** (rules 9 and 10). Write these last.
9. **Draft check.** Read `references/examples-to-avoid.md` and `references/banned-words.md`. Answer each question under "Checks before output" about the draft. Where code can run, run `scripts/check_canvas.py` on a temporary copy outside the user's folders, deleted after the last run. Where it cannot, check by reading. Rewrite what fails, then check again.
10. **Review from the reader's seat.** Read the draft as the CEO who has not seen the research, then as an experienced positioning writer. Fix what they would stumble on, then repeat step 9.
11. **Show the final canvas,** then the notes as "The output" sets them.

## Rules

1. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
2. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
3. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then this skill's own rules, in order:

4. Every field carries its evidence: a quote with who said it, by role and company type and never by name, a count of calls, or the document it comes from. A field without evidence cannot be challenged in the working session.
5. List the alternatives customers named, plus only those scan groups the internal views name as what buyers compare against, never every tool in the category: the canvas is about what buyers compare, not about the market map.
6. At most 3 unique attributes, the hardest to copy by the material's own word. Leave out any the material shows an alternative has. Within that limit, keep each one the material is silent on, marked [not checked against <alternative>].
7. Value says what the customer can do and the cost of the problem it removes, never a feature restated.
8. An outcome nobody proved is marked as intended value: the team will repeat the canvas to buyers. Proved means the material gives a figure for it.
9. The one-sentence positioning has at most 35 words and uses no word the material's buyers did not use or would not know.
10. Always name the risk in the positioning: the one claim everything depends on, and what happens if the buyer does not see it. Give its source, or mark it [our view].
11. Plain words a non-native English reader gets at once: no jargon, no idioms, no in-house words.
12. None of the words in `references/banned-words.md`. If the user gives a style guide, it wins over that list.

When two rules conflict, the higher one wins.

## Checks before output

1. Does every field, the market category included, show its evidence, or a gap in square brackets that says what would fill it? It prevents a canvas the team cannot challenge.
2. Did a customer name every alternative in the table, or is it marked "from the scan, no customer named it" with the internal view that names it? It prevents a market map passed off as alternatives.
3. Are there at most 3 unique attributes, does each name every alternative in the table by its own name, either as shown to lack it or in a [not checked against <alternative>] mark, and is what stays out named under the list? It prevents attributes that every competitor also has.
4. Does each attribute have its own value line, saying what the customer can do and what the problem costs, not what the feature is? It prevents value that repeats the features.
5. Is every outcome without a figure in the material marked as intended value? It prevents claims the team cannot back up in a sales call.
6. Is each figure, headings included, written exactly as the material gives it ("8 weeks" stays "8 weeks", never "two months" or "weeks")? It prevents rounded figures.
7. Does every name, figure, quote and trend come from the material, each figure marked when only one source gives it? Does every claim about what an alternative lacks come from the material's own words, never from a hint? It prevents invented numbers and unbacked claims.
8. Is the one-sentence positioning at most 35 words, in words the material's buyers used, naming who it is for, what they can do and what only this product gives? It prevents a sentence that sounds right and means nothing.
9. Is the risk named, as one claim, with its source or [our view]? It prevents a canvas that hides its weak spot.
10. Does it sound like a person wrote it, and does every term make sense to a CEO who has not seen the research? It prevents text that reads like AI.
11. Is it free of the banned words, and free of long dashes and semicolons? It prevents the patterns readers spot as AI.

## The output

- **Format:** one page in Markdown under the heading "# Positioning canvas: <product>", with these parts in this order.
- **Language:** the language of the user's material. English when the material is mixed.
- **Length:** 300 to 900 words for the canvas, fewer only when the material is thin, plus at most 200 words of notes.
- **Parts:**
  1. The positioning in one sentence.
  2. What makes it different: 2 to 4 sentences, with evidence.
  3. The risk in this positioning: 2 to 3 sentences.
  4. Competitive alternatives: a table with what each is good at, why it falls short, and the evidence.
  5. Unique attributes: numbered (rule 6), then what stays out.
  6. Value: one per attribute, numbered to match, with a quote or marked as intended.
  7. Best-fit customers: one paragraph with the buying triggers, with figures marked by source.
  8. Market category: the category, the corner it wins, and words to avoid.
  9. Trends that help: at most 3, only those in the material, each tied to a value line.
  Where a part, a line or cell has too little material, write the gap with what would fill it inside the brackets, such as [trends: customer notes on what is changing in their market would fill it].
- **Before the canvas:** the readback and the missing list from step 1.
- **Notes after the canvas,** under "## Notes": gaps, each disagreement labelled "Disagreement:" with what would settle it, what the review from the reader's seat changed, and the choices made with the least certain first.
- **Left out:** messaging, taglines, website copy, pricing, roadmap, a competitor's private information, and any judgment of whether the strategy will work.
