---
name: messaging-house-blog-check
description: Checks a blog draft against the messaging house and the content brief, then adds the flags to the Google Doc or Word file. Use when a blog draft needs a check, or a report's flags go in the doc.
license: MIT
metadata:
  version: 1.0.1
---

# Messaging house blog check

**Purpose:** After using this, a product marketer can see, element by element, which parts of the messaging house and the content brief a blog draft covers, which it misses and which it covers weakly, with a suggestion for each.

**Success:** The writer can revise the draft from the report without asking the PMM what a flag means, and the PMM can decide gap by gap whether to keep it or have it fixed, before the draft goes live.

## Inputs

| Input | Required or optional | What it is used for | When it is missing |
|---|---|---|---|
| Blog draft | Required | What is checked | Ask for it and stop |
| Messaging house: one, or a product house and a feature house | Required | The source of truth: problem, key message, pain points, positioning, pillars, value proposition. Also the source of internal-only material | Ask for it and stop |
| Briefing doc | Required | The PMM's brief for this blog: goal, topics, must-includes, words to avoid, tone, focus, keywords | Ask for it and stop |
| Sales enablement material, "the hub" | Optional | Evidence for product claims, the source of sales-only material, the aha moment and the "could add" ideas | Check claims against the house only, check what must stay out on the draft alone, leave out the aha moment and "Could add", and say so in the report |
| Voice guide | Optional | Its rules on talking about the product | Leave out the checks of step 8; still rate the brief's tone line |

Each comes pasted, attached or as a Google Doc link.

The messaging house wins: it decides every flag, and is questioned only at step 9. When the brief, the hub or the voice guide says something different, quote both, name both documents and leave the decision to the PMM, in the PMM's file. With two houses, `references/house-and-time-checks.md` says which wins.

## Procedure

1. **Check the input:** read `references/input-cases.md`, and `references/opening-message.md` where a case sends you to it, and do what it sets for each case that fits. Check each house's age as `references/house-and-time-checks.md` sets out.
2. **Read the goal** from the brief, and keep every goal it names. Note each empty field of the brief. Weigh each gap by the goal, as "What each goal weighs most" in `references/strength-checks.md` sets out. When the brief names no goal, or one that is neither awareness nor adoption, ask the PMM once, as that part sets out, and wait.
3. **Map the draft** into the sections of `references/blog-placement-map.md`. Note each section the draft does not have: an element that belongs only there is rated missing, and its flag names that section.
4. **List every element** to check: each element that `references/blog-placement-map.md` gives a row, with one per topic and per must-include of the brief, and one per pain point, per benefit and per pillar of the house; then the goal, "Outcome-led" and differentiator rows of `references/strength-checks.md`. Note where the brief, hub or voice guide differs.
5. **Rate each element** as covered, partly covered or missing: the tables of `references/blog-placement-map.md` decide. Then make the checks of `references/strength-checks.md`, which also sorts each point into alignment or opportunity and sets its priority.
6. **Check every product claim and every figure** in the draft, tables and worked examples included, and every statement about the market or customers stated as a fact, with or without a figure, such as "most shoppers decide in seconds". One with "can" or "could" needs no source, unless it claims something about the product or a platform. List them by section, takeaways and teaching sections included, before judging any. Where code can run, run `scripts/find_absolute_claims.py` on the draft; where it cannot, or where it prints "NOT CHECKED", search by reading for each word of `references/absolute-words.md`. Every sentence found that speaks of the product, its results or how a platform works joins the list. The small print says which was done. Each is backed (name the document), not backed, beyond the documents (it promises more than they say, such as "every" or "always"), outside the product's scope (a channel, field or capability the documents do not give it), a figure without a source, or a figure whose source the draft names and the documents do not hold: flag that one as "source not in the documents". A statement about the market or customers that no document backs and that names no source goes under "Fix before publishing". A claim that only the hub backs counts as backed: it goes into the PMM's file with its source, for the PMM to decide, unless it contradicts the house or is on the sales-only list: then it is a fix. A sentence that cannot be true together with a part of the house contradicts it and goes under "Fix before publishing", even where that element is covered elsewhere or the sentence counts towards a topic. Read every sentence on how a platform works against the key message and each pillar. Where the documents do not back it and the draft names no source, it is not backed and goes under "Fix before publishing", even where it counts towards a topic. Keep the counts: checked, backed, flagged. With the hub, note whether it names an aha moment and whether the draft holds it; where it names none, the small print says so. Then make the source, publish-date and roadmap checks of `references/house-and-time-checks.md`.
7. **Check what must stay out**, after reading `references/stay-out-list.md`.
8. **With a voice guide,** check only overselling, pushing the product without teaching, claims without evidence and fit with the audience. Each finding becomes a gap, with its sentence quoted; a sentence that is already a fix is listed once, as that fix.
9. **Note the possible messaging gaps,** at most three, as `references/house-and-time-checks.md` sets out. Then **write the overall assessment,** with one sentence per goal naming the gap that hurts it most, by the conditions of `references/rating-and-picks.md`.
10. **With the hub,** pick at most three "could add" items that would strengthen the post. Never sales-only material. `references/rating-and-picks.md` says which to keep.
11. **SEO basics:** count and place each keyword, as `references/rating-and-picks.md` sets out.
12. **Write the writer's report and the PMM's file** in the form of `references/report-form.md`, after reading it, `references/banned-words.md`, `references/flags-to-avoid.md` and `references/example-report.md`. Where code can run, run `scripts/check_report.py` on the writer's report; where it cannot, count and search by reading. Answer the checks before output about both and rewrite what fails. Give them as two Markdown files; in Claude Code, ask for the folder first. Without file creation, a folder or a yes, show both in the chat and say why.
13. **When the PMM drops a point or confirms a held claim,** read `references/after-the-report.md` and do what it sets.
14. **On a yes to the offer, or a request for a report's flags in the doc,** follow `references/flags-in-the-doc.md`, with `references/flags-in-google-doc.md`, `references/example-flags.md` and, for a Word file, `references/flags-in-word.md`.

## Rules

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then, in order:

1. Never rewrite the blog. A suggestion names the idea that is missing and the section where it belongs; writing the sentence is the writer's job.
2. Judge the meaning, not the words. Never flag a wording difference, and never give the house's wording to paste: the messaging house sets what the company says, the writer decides how.
3. Name every element; never sum up, such as "aligns well with the messaging".
4. Every flag quotes the draft sentence it is about, or says "nowhere in the draft", so the writer can find it.
5. Flag a gap; never judge whether it was intentional. The PMM decides.
6. Every flag names the goal it hurts.
7. Flag every piece of internal-only or sales-only material, and every report of what customers said: feedback that customers gave sales is never published. The one exception is a customer quote, a price, a date or a person's name that a document marks as public or that the brief asks for: it is no fix, and the PMM's file lists it to confirm.
8. Give no SEO advice and no copy edits. Keyword choice, grammar and style belong to the content team.
9. Label every inference as one, with what it rests on. A hypothesis stays one until a document or a named source confirms it.
10. Never force an element into the post: one that is not needed here gets no gap.
11. Every fix, gap and opportunity says why it matters to the business, in one line.
12. When the post works, say so. Add no flag, opportunity or "Could add" item to fill the report.

When two rules conflict, the higher one wins.

## Checks before output

1. Does every element of step 4 have its own row, by name and number? It prevents verdicts with nothing behind them.
2. Does every flag quote the draft sentence, or say "nowhere in the draft"? It prevents unfindable flags.
3. Does every product claim, figure and statement about the market or customers in the draft, tables included, have a verdict, and is every sentence that contradicts the house flagged? It prevents overclaims slipping through.
4. Is everything in the draft that must stay out flagged? It prevents sales-only or internal material going live.
5. Does every quote and figure in both files come from the documents given? It prevents the report inventing facts.
6. Does the overall assessment follow `references/rating-and-picks.md`? It prevents a rating that changes from run to run.
7. Is the writer's report free of everything that belongs in the PMM's file, every quote from the house's internal-only material and from the hub included? It prevents internal material reaching an outside writer.
8. Does every goal have its goal row, and is a failed one the first alignment gap for that goal? It prevents a draft that matches the house and misses its goal.
9. Is every opportunity about an element rated Aligned, with the missing check named, and does no element have both a gap and an opportunity? It prevents one point under both lenses.
10. Does every row rated Partly or Missing have a gap of its own, or a fix that covers it in full? It prevents a weak element nobody is told to fix.
11. Did all conditions hold for every row rated "Not needed here", and does none have a gap? It prevents forced pillars.
12. Does every fix, gap and opportunity stand in the full form, its instruction within 30 words and its why within 20, with the gaps sorted by goal? It prevents a comment the writer cannot rank.
13. Is every instruction one concrete action, with the idea and the section, that the writer can do without asking inside the company? It prevents a flag nobody can act on.
14. Do both files keep rules 1, 2, 5 and 8? It prevents the report doing the writer's, the PMM's or the content team's job.
15. Is every inference labelled, and does each at-a-glance line name its rows and claim nothing they do not show? It prevents an assumption read as a fact.
16. Do the "House age" line and, with two houses, the confirmed split stand in the report, and the publish-date list and every difference between the documents, both quoted, in the PMM's file? It prevents a stale or disputed source going unnoticed.
17. Does the first line name each document not given, and the small print each check left out for it and the word count? It prevents a silent gap.
18. Is each file within its maximum, and the writer's report free of the words of `references/banned-words.md` and of "the hub"? It prevents a report the writer will not read or will take badly.
19. Are your own choices listed in the chat, the least certain first? It prevents a choice the PMM never sees.

## The output

- **Format:** two Markdown files, the writer's report and the PMM's file, with the sections of `references/report-form.md` in its order. An empty section says so in one line, such as [nothing to fix].
- **Language:** English, whatever the language of the draft. Quotes from the draft stay in its language.
- **Length:** the writer's report at most 3,500 words without the table, and the PMM's file at most 2,000 words; per point, an instruction of at most 30 words and a why of at most 20. `references/report-form.md` says what gives way.
- **Left out:** rewritten blog text, house wording to paste, SEO advice and copy edits.
- **In the chat:** at most 80 words, then your own choices, least certain first, one line each, then the offer of step 14.
