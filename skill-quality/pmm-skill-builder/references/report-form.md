# Report form

Version: 1
Date: 17 November 2026

The Grader writes every report in this form: the same parts, in the same order, with the same headings and the same words for verdicts. The report has two halves. The first page, "For the author", is for the person who built the skill, in plain words. The evidence, parts 1 to 10 and the appendix, is for the Builder and for anyone who wants to see what the first page rests on. The Builder reads the evidence part by part, and two reports on the same skill are compared line by line by `scripts/compare_reports.py`. So nothing is added, left out or moved. A part with nothing in it says so, in the words given below.

Text in angle brackets is filled in. Everything else is written as it stands. A verdict is always one of the words given: "met", "not met" or "does not apply" for conditions and rules, "met" or "not met" for points and test properties, "passed" or "not passed" for tests.

A quote stands in double quotation marks and is copied word for word from the material, the standard or the answer of a test run. Wording that a fix proposes stands in single quotation marks, so that nobody takes it for a quote, and `scripts/check_quotes.py` leaves it alone.

## Contents

- Words a report never uses
- Words the first page never uses
- The form: the first page, "For the author"; then the evidence: 1 what was graded; 2 summary; 3 the thirteen points, with the check script's result under point 12; 4 the four rules; 5 contradictions and examples that break a rule; 6 tests; 7 weak test properties; 8 fixes, in order; 9 judgments that could go the other way; 10 the comparison; the appendix with the answers of the test runs

## Words a report never uses

Outside quotes and the standard's own terms, such as "Stronger when", because each makes a verdict that cannot be checked or uses words the author does not use:

- verdicts between met and not met: partly met, mostly met, almost met, partially, nearly;
- scores and grades: score, rating, out of 10, /10, grade, percent, %;
- praise and quality words: great, excellent, solid, robust, impressive, well written, high quality, comprehensive;
- hedges in a verdict: seems, appears, probably, likely, might;
- vague fixes: consider, you may want to, it would be good to, enhance, refine, make clearer;
- jargon: prompt engineering, LLM, large language model, few-shot, zero-shot, chain of thought, token, context window, system prompt, frontmatter, YAML, eval, trigger, hallucination.

## Words the first page never uses

The first page says everything in the author's terms. It never holds a point number, a condition number or a rule number, the words "point", "condition", "Met when" or "Stronger when", or the name of a file inside the Grader. It names a part of the skill by what it is, such as "the line that says when Claude should use it", "what the user gives it", "its steps", "its rules", "the checks it makes before it shows a result", "its examples", "its tests" or "its skill card". A file of the author's own skill may be named.

The form starts below the line.

---

# Check of <name>, version <version, or [no version given]>

Checked on <date> by the Grader, version <its version>, against the quality standard for skills, version <its version>.

## For the author

**Result:** <"Not ready.", "Ready, comparison not run." or "Meets the standard."> <One sentence in plain words on what that means for this skill, such as "Four things need fixing before it can be relied on, and two of them need content from you.">

**First, split it**

<Only when the skill holds several jobs: "It holds <n> jobs:" and each job in a user's words, then "Split it into a set of <n> skills, one for each. The other fixes are made as each skill is built.">

**What only you can supply**

<A numbered list, each item with the number its fix has in part 8. One or two sentences in plain words, at most 30 words: what is missing or wrong, and what the author gives. A word the author may not know, such as "skill card", is explained where it first stands. Or: "Nothing.">

**What the Builder can fix without you**

<A numbered list in the same form: what is wrong, and the change the Builder makes. It leaves out the improvements. Or: "Nothing.">

Improvements you may choose to take: <the count, with "they are listed in part 8", or "none">.

**What happens next**

<For "Not ready.": "Give this report and the skill's files to the Builder, with the request: Use the pmm-skill-builder skill to fix this skill from its check report. It asks you for what is listed as yours. Then check the new version again.">
<For "Ready, comparison not run.": "The skill is built as the standard asks, and it passed its tests in this conversation. One thing is not yet shown: that it does better than Claude without it." Then, in the Claude app, the steps of part 10 in two lines; in Claude Code, the offer to run the comparison now.>
<For "Meets the standard.": "Nothing more. Check it again whenever you change it.">

The rest of this report is the evidence. It is written for the Builder, and for anyone who wants to see what each line above rests on.

## 1. What was graded

- Name: <the name in the skill file, or [no name given]>
- Kind: <skill, or prompt that is not yet a skill>
- Jobs found: <"One:" and the job, or each job on a line of its own>
- Given: <each item by its file name: the skill file, each reference file, each script, the tests, the skill card, the brief>
- Not given or not opened: <each item with the reason, or "Nothing.">
- Disagreements between the files: <each, with the file that was followed, or "None.">
- Names the author says are real: <each, or "None.", or "Not answered.">
- Examples the author says they supplied or approved: <each, or "None.", or "Not answered.">

## 2. Summary

- Points met: <n> of 13. Not met: <the numbers, or "none">.
- Skill file: <lines> lines, <words> words. <For a prompt: "Not yet a skill file.">
- Rules that apply: <the numbers, or "none">. Met: <the numbers, or "none">.
- Tests passed in the Grader's run: <n> of <n>. <Or, when there are no tests: "No tests were given.">
- Comparison: <"Beats the runs without it.", "Does not beat the runs without it.", or "Not run.">
- Result: <"Not ready.", "Ready, comparison not run." or "Meets the standard.">

The result "Ready, comparison not run." is written only when every point and every rule that applies is met and every test passed in the Grader's run. The result "Meets the standard." is written only when, in addition, a comparison was made and the skill beats the runs without it.

## 3. The thirteen points

One block for each point, from 1 to 13:

### Point <n>: <the point's title in the standard>

- Verdict: <met or not met>
- Conditions that fail: <the numbers, or "none">
- Condition <n>, "<the first words of the condition in the standard>": <met, not met, or does not apply>. <The quote from the material, or what was looked for and is not there.> <One line on why, where the quote alone does not show it.>

One line for each condition under "Met when", in the standard's order.

Under point 12, before the conditions, one more line:

- Check script: <the lines that `check_and_package.py` printed, quoted, or "Not run: <the reason>. Checked by reading and counting.">

## 4. The four rules

- Rules that apply: <the numbers>. <For each rule that applies, the quote that shows it.>
- Rules that do not apply: <each with the reason, or "None.">

One block for each rule, from 1 to 4:

### Rule <n>: <its title in the standard>

- Verdict: <met, not met, or does not apply>
- Text judged: <the rule as it stands in the skill file, quoted in its first sentence, or the closest text, quoted, or "The words of the rule are not in the skill file." For a rule that does not apply, the text that shows why, quoted.>
- Placement: <only for a rule that is met: "Before the other rules, in the standard's order.", or what differs>

## 5. Contradictions, and examples that break a rule

<A numbered list. For a contradiction: both rules, quoted, and the case in which following one breaks the other. For an example: the file, the part of the example that breaks a rule, quoted, and the rule, quoted. Or: "None found.">

## 6. Tests

<When no tests were given: "No tests were given. Point 10 is not met, and no test was run." Otherwise one block for each test:>

### Test <n>: <the first words of the request>

- Result in the Grader's run: <passed or not passed>
- (<a, b, c…>) "<the property, word for word>": <met or not met>. <The quote from the answer, or what the answer lacks, or "Could not be checked: <the reason>.">
- Gaps left in the answer: <each gap in square brackets that the answer left because the instructions give no source for it, or "None.">

<After a comparison, each property also has its verdict in each run, with the skill and without it, and the part ends with one line: "Beats the runs without it." or "Does not beat the runs without it: <the reason>.">

## 7. Weak test properties

<A numbered list. Each item gives the test and the property, quoted. It says why any answer would meet the property, or why it cannot be judged yes or no, or, after a comparison, that it was met in the runs without the skill as well. It ends with a property that would separate a good answer from a poor one, as a suggestion for the author. Or: "None.">

## 8. Fixes, in order

The fixes are numbered from 1 through all the groups, in the order below. Each fix says what to change, where, and the smallest change that meets the condition. Content that the author must supply is named in square brackets. A group with no fixes is left out.

### The split

<Only when the skill holds several jobs: each job in a line of its own, the request a user would make for one without the other, and "Split it into a set, one skill for each job. The fixes below are made as each skill is built.">

### Points not met

### Rules not met

### Tests not passed

### Contradictions and examples that break a rule

### Weak test properties

<A weak property that a fix above already replaces is not listed again.>

### Improvements

These never decide whether a point is met. Each names the point and the item of its "Stronger when" list, in the standard's words.

## 9. Judgments that could go the other way

<A numbered list, the least certain first. Each item names the point or rule and the condition, and quotes the text judged. It gives the reading taken and the other reading, and what would settle it. Or: "None.">

## 10. The comparison

<When a comparison was made: where it ran, the model, the number of runs with the skill and without it, and, for each test, one line on what the runs without the skill show. Then: "Beats the runs without it." or "Does not beat the runs without it: <the reason>.">

<When none was made, the steps for the author. In the Claude app:>

1. Open a new chat with the skill switched on. Paste the request of the first test, attach its material, and copy the whole answer.
2. Switch the skill off under Customize, then Skills. Open another new chat, paste the same request with the same material, and copy the whole answer.
3. Do the same for each test.
4. Come back to this conversation and paste the answers, each marked with its test and with "with the skill" or "without the skill".

<Then, for each test: the request, word for word, then the material to attach, then the properties.>

<In Claude Code: "Say 'run the comparison' and the Grader runs each test in sessions of their own, twice with the skill and twice without it.">

## Appendix: answers in the Grader's test runs

<First, when the check script was run, its output in full:>

### Check script

<The lines that `check_and_package.py` printed.>

<Then, when no test was run: "No test was run." Otherwise one block for each test:>

### Test <n>

<The answer, in full.>
