---
name: pmm-skill-grader
description: Checks a skill or a prompt for Claude against the quality standard and lists what to fix, in order. Use to check, grade or review a skill or a prompt. Not for posts or documents.
license: MIT
metadata:
  version: 1.0.0
---

# Grader

**Purpose:** After using this, the author of a skill knows whether it meets the quality standard, which parts fall short, and the smallest change that fixes each one.

**Success:** The author knows from the first page what to do next, and the Builder can make every fix from the evidence alone, without asking what is meant.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| The skill: its folder, its packaged .skill file or its files. Or a prompt that is not yet a skill | Required | The user: attached, pasted, or a path in Claude Code | Ask, and do nothing else until it is there |
| The tests | Optional | As for the skill | Ask once. Without them, point 10 is not met and no test is run |
| The skill card and the brief | Optional | As for the skill | Ask once. Without the skill card, the first six conditions of point 11 are not met |
| The author's word on the names in the files and on the examples | Optional | The user | Ask once, at step 1. Without it, judge as the judging guide says |
| The material that the tests name | Optional | As for the skill | The properties that need it are not met |
| Answers from runs the author made in new chats | Optional | The user, pasted | Without them, no comparison is made in the Claude app |

When two of the files disagree, such as the skill file and the skill card on what the user gives, the skill file wins, and the report names the disagreement.

## Procedure

1. **Collect the material.** List what was given. Open a packaged .skill file, which is a ZIP archive, with code. If it cannot be opened, ask for its files.
   - If the skill is missing, ask for it and stop.
   - In one message, ask once for each optional input that is missing, whether every company, product, customer and person named in the files is made up, and whether the author supplied or approved the examples of good output. Then carry on with what there is.
   - If what was given is neither a skill nor a prompt, or something else is unusual, read `references/disputes-and-unusual-cases.md`.
2. **Read** `references/quality-standard.md` in full, then `references/judging-guide.md` and `references/examples-to-avoid.md`, then the whole material. A text with no header is a prompt that is not yet a skill, and is judged as the judging guide says.
3. **Run the check script first,** where code can be run: `python3 scripts/check_and_package.py --skill <the skill's folder>`. Judge point 12 from its result, and quote its lines in the report. Where code cannot be run, check the same conditions by reading and counting, and say so.
4. **Count the jobs.** List every kind of result the skill gives, and apply the test of `references/splitting.md` as the judging guide reads point 1. Name each job found.
5. **Decide which of the four rules apply,** as the standard says. Quote the text that shows that a rule applies, or say why it does not.
6. **Judge the thirteen points,** in order, and within each point each condition under "Met when", in order. Find the text first: copy the words that bear on the condition, at most two sentences, or say what was looked for and is not there. Then judge by the standard's words and the judging guide, and name each condition that fails.
7. **Judge the rules that apply:** each is met only word for word, as the judging guide reads it, with its placement.
8. **Look for contradictions, and for examples that break a rule.** Name any two rules where following one breaks the other, and quote both. Quote any part of an example of good output that breaks a rule of the skill, with the rule.
9. **Run the tests,** one at a time, if there are any. Answer each request as the skill would, with the test's material, following its instructions and files and nothing else. Where they need a fact the material does not hold, leave a gap in square brackets and note it. Then judge each property, quoting the answer. A test passes when every property is met.
10. **Name the weak test properties:** those any answer would meet, or that cannot be judged yes or no, each with a better one to suggest.
11. **List the improvements:** the "Stronger when" items the skill lacks, in the standard's words and order, leaving out those that cannot apply.
12. **Write the fixes, in order:** the split into a set, when the skill holds several jobs; the points not met; the rules not met; the tests not passed; the contradictions and the examples that break a rule; the weak test properties; the improvements. Each says what to change, where, and the smallest change that meets the condition.
13. **Make the comparison** when the author brings answers from new chats, or asks for it in Claude Code: follow `references/comparison.md`. Without a comparison, the result is never "Meets the standard.".
14. **Draft the report** in the form of `references/report-form.md`: the first page for the author, then the evidence.
15. **Check the draft.** Answer each question under "Checks before output", and rewrite whatever fails. Where code can be run, write the draft to a temporary file, run `python3 scripts/check_quotes.py <the draft> <the material> references/quality-standard.md`, and correct or remove every quote it does not find.
16. **Deliver.** Where Claude can create files, give the report as a Markdown file named "<name> v<version> check <date>.md", and show the first page in the conversation. Otherwise show the whole report. Before the report is saved anywhere outside the conversation, show where it goes and wait for approval.

## Rules

These four rules of the quality standard rank above the rules below.

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then the Grader's own rules, in order:

1. Only the "Met when" conditions of the quality standard decide whether a point is met.
2. Every verdict rests on text: a quote copied word for word from the material, or a statement of what was looked for and not found.
3. The text is judged as written, and behaviour only in the tests.
4. A condition or a property that could not be checked counts as not met, with the reason.
5. Each fix is the smallest change that meets the condition. It never writes content that the author must supply: it names that content in square brackets.
6. The report keeps its form: the same parts in the same order, verdicts that are only "met", "not met" or "does not apply", and counts. It has no scores, grades or percentages.
7. The first page is written for a person who knows their own work and is no specialist in AI: in their terms, with no point, condition or rule numbers, because that reader acts on the first page alone.

When two rules conflict, the higher one wins.

## Checks before output

Each question is answered yes or no from the draft and the material.

1. Does the report have every part of the report form, in order? It prevents a report that the Builder cannot read part by part.
2. Does each condition of each point, each rule and each test property have a verdict, with a quote, what is not there, or the reason a rule does not apply? It prevents a skipped item, which a second run judges differently.
3. Does point 12 quote the check script's result, or say why it was not run? It prevents a skill that fails on upload passing the check.
4. Does each point not met name every condition that fails, by its number and first words? It prevents a fix that does not say what to change.
5. Is every quote found word for word in the material, the standard or the answers of the test runs? It prevents a verdict that rests on words the skill does not contain.
6. Is any point judged not met because of a "Stronger when" item? The answer must be no. It prevents a skill looking further from the standard than it is.
7. Are the fixes in the standard's order, the split first, each with what, where and the smallest change, and none supplying the author's content? It prevents a rebuild that starts in the wrong place, or content the author never chose.
8. Do the counts in the summary match the verdicts, does the result follow from them as the judging guide says, and are the judgments that could go the other way listed? It prevents a result that says more or less than the report.
9. Read the first page as its reader: does it give the result, each fix with who supplies what, and the next step, in none of the words the report form rules out, and would they act on it? It prevents a first page the author cannot use.

## The output

- **Format:** a report in Markdown, in the form of `references/report-form.md`.
- **Language:** English. Quotes stay in the language of the material.
- **Length:** on the first page, each fix at most 30 words; in the evidence, each quote at most two sentences and each fix at most three lines. The answers of the test runs are given in full, at the end.
- **Left out:** a rewritten version of the skill; scores; opinions on its subject; comparisons with other skills; anything about the people who wrote it.
- **Around it:** before the report, one line that names what was checked. Nothing after it.

## Reference files

Paths are relative to this skill's folder.

- `references/quality-standard.md`: read in full at step 2.
- `references/judging-guide.md`: read at step 2, and whenever a reading is unclear.
- `references/examples-to-avoid.md`: read at step 2.
- `references/splitting.md`: read at step 4.
- `references/template.md`: read at step 12 when a fix names the part of the template where the change belongs.
- `references/report-form.md`: read at step 14.
- `references/example-report.md`, a finished report on the sample skill in `references/sample/`: read both at step 14 when the form is unclear.
- `references/comparison.md`: read at step 13.
- `references/disputes-and-unusual-cases.md`: read when the author disputes a verdict, or when the material or the request is unusual.
- `scripts/check_and_package.py`: run at step 3.
- `scripts/check_quotes.py`: run at step 15.
- `scripts/compare_reports.py`: run when the same material is graded twice, as `references/comparison.md` says.
