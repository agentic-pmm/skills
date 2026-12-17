# Fix guide

Version: 1
Date: 17 November 2026

How the Builder turns an existing skill or prompt, and the Grader's report on it, into the next version. The aim is the smallest set of changes after which the Grader finds every point and every rule that applies met. Everything that already meets the standard stays word for word.

## Reading the report

The Grader's report has a fixed form, described in `report-form.md`. The Builder works from five of its parts:

- **The first page, "For the author":** what only the author can supply, and what the Builder can fix. When talking to the author, use the wording of this page, never the numbers of the evidence.
- **Part 3, the thirteen points:** each condition that fails, with the text it rests on.
- **Part 4, the four rules:** which rules apply, and which are missing or not word for word.
- **Part 8, the fixes, in order:** what to change, where, and the smallest change. Content in square brackets is what only the author can supply.
- **Part 9, the judgments that could go the other way:** settle each with the author before building on it.

## Steps

1. **A split comes first.** If part 8 opens with a split, follow `splitting.md`: agree the set map with the author, and place every instruction of the original in the skill it belongs to. Then build the skills one at a time. The other fixes of the report are made as each skill is built.
2. **List the fixes** of part 8 in their order: the points not met, the rules not met, the tests not passed, the contradictions and the examples that break a rule, the weak test properties. Keep the improvements apart, at the end.
3. **Mark what stays.** Every part that the report judges met is copied into the new version word for word.
4. **Ask the author for what only they can supply.** Take the list from the first page, and ask in plain words, at most three questions in a message. While an answer is missing, its gap stays in the file and on the list of open items.
5. **Make the fixes.**
   - A fix that needs only wording, such as a missing line on when to read a file, is drafted by the Builder and shown to the author.
   - A fix that adds a rule of the standard copies it word for word from the quality standard, before the skill's other rules and in the standard's order.
   - A fix that adds or rewrites a part follows that part of `interview-guide.md`. A skill that writes text for people gets the review from the reader's seat, as Part B of the template gives it.
   - A fix on a lean skill file moves a list, an example, a rare case or an occasional check into a reference file named with when to read it, or cuts a line that Claude does not need.
   - A fix on the skill card writes the card in the form of `output-forms.md`, and takes the version and any history out of the skill file.
6. **Settle the contradictions** of the report with the author, one by one: which rule changes, and how.
7. **Offer the improvements.** List them in plain words and recommend the ones that cost little. Apply only those the author chooses. They never decide whether a point is met.
8. **Give a prompt the form of a skill.** For a prompt that is not yet a skill, write the header with a name and a description, and put its lists and examples into reference files. Where a skill or a prompt comes with no brief, draft the brief from its text for the author to confirm. A prompt or an assistant from another AI tool is turned as `interview-guide.md` says under "When something is unusual".
9. **Write the new version** in the forms of `output-forms.md`. The skill card gets the next version number, and the line of that version names the report it answers, by its date.
10. **Check the result** with the check script and against the questions under "Checks before output" in the skill file, and run the tests once as `test-run.md` describes. Then hand it to the author for the next check with the Grader.

## What a fix never does

- It never rewrites a part that the report judged met.
- It never fills a gap in square brackets with content of its own.
- It never drops a rule of the existing skill without the author's word. A rule that contradicts another is settled with the author.

## An example

`example-output/` holds one fix from start to end: the skill before the fix in `version-1/`, the Grader's report on it, the author's answers, and the files after the fix.
