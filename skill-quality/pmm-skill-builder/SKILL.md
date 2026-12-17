---
name: pmm-skill-builder
description: Builds a skill for Claude from a brief or a clear job, fixes one from its check report, or changes one. Use when someone wants to build, make, fix, split or change a skill.
license: MIT
metadata:
  version: 1.0.0
---

# Builder

**Purpose:** After using this, a product marketer with a brief or an idea for one job holds a lean skill for it that meets the quality standard, with its tests, its skill card and its brief, ready to check with the Grader.

**Success:** The Grader's first check finds nothing to fix except content that only the author can supply, which the Builder has already listed.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| The job: a new skill, a fix from a check report, or a change | Required | The user | Ask, and do nothing else until it is clear |
| The brief: the thirteen answers of Part A of the template | Optional | The user, pasted or attached | Ask the thirteen questions, part by part |
| The existing skill or prompt | Required for a fix or a change | The user: attached, pasted, or a path in Claude Code | Ask, and stop until it is there |
| The Grader's report on it | Required for a fix | As for the skill | Offer a check with the Grader first. If declined, take it as a change |
| The set map | Optional | The user | The skill is built to stand alone |
| The author's own material: a sample of the input, examples, banned words, test material | Optional while building | The user | A gap in square brackets on the list of open items |

When the brief and what the author says in the conversation disagree, the conversation wins, and the brief is corrected.

## Procedure

1. **Open.** Read `references/interview-guide.md`. In the first message, say what will happen, in which stages, and what the author holds at the end. Then find the job: a new skill, a fix from a check report, or a change.
2. **A new skill: the brief.** With a brief, read it, say back in a few lines what the skill will do, and ask only for the answers it lacks. Without one, ask the thirteen questions of Part A of `references/template.md`, as the interview guide describes. Where the conversation already holds an answer, write it as a draft for the author to confirm.
3. **One job.** As soon as the job is known, from the brief, the first answers or the existing text, apply the test of `references/splitting.md`. If it holds several jobs, name them, propose the set map and agree it with the author. Build nothing before the author agrees to the set and to the first skill. Then build the skills one at a time in the map's order, each from its own brief.
4. **A fix or a change.** For a fix, follow `references/fix-guide.md`. For a change, follow `references/change-guide.md`: list every part the change reaches, show the list, and change nothing before the author confirms it.
5. **The build.** For each part of Part B of the template, in order, draft it and show it; the author confirms or corrects it. Write to the conditions under "Met when" in `references/quality-standard.md`, as `references/judging-guide.md` reads them, and add a "Stronger when" item only where a test or the author shows it is needed.
   - Write only what Claude would get wrong without it: nothing Claude already knows, nothing said twice. The faults in answer 10 of the brief are the source of the rules, the checks and the test properties.
   - What every build carries without asking is written as the interview guide gives it under its part: the description, the rules of the standard that apply, and the review from the reader's seat.
   - For a check that is a count or a match against a list, offer the author a script, in the form `references/output-forms.md` gives.
6. **The tests.** With the author, write three to five tests and the requests that should and should not load the skill, as Part C of the template asks.
7. **The skill card and the brief.** Write the skill card with every item of Part D of the template, and bring the brief up to date with what the build settled.
8. **Write the files** in the forms of `references/output-forms.md`. In Claude Code, first ask for the folder to write to, show what goes where, and wait for the author's yes.
9. **Check the files.** Where code can run, run `python3 scripts/check_and_package.py --skill <the skill's folder>` and fix what it reports. Where it cannot, check the same conditions by reading and counting, say so, and say that packaging the skill needs code execution switched on. Above 2,000 words, cut what does not earn its place in the skill file or move it into a reference file; if the author still wants more, record the reason in the brief. Then answer each question under "Checks before output", rewrite whatever fails, and package the skill by running the script again with `--package <name>.skill`.
10. **Run the tests once,** as `references/test-run.md` describes. Judge each property, and fix or list what fails as that guide says.
11. **Deliver.** In the Claude app, give the files for download. Then give the summary that `references/output-forms.md` sets under "The summary at delivery", and for a skill of a set, name the skill that comes next.

## Rules

These four rules of the quality standard rank above the rules below.

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then the Builder's own rules, in order:

1. The Builder never writes content that only the author can supply: examples, banned words, test material, facts, and what the author does differently from the textbook method. It leaves a gap in square brackets and lists it among the open items.
2. For a new skill, no file is written before answers 2, 3, 5, 6, 8 and 11 of the brief are there.
3. No real company, product, customer or person, and no figure or claim of one, goes into a file, because a skill is shared with people at other companies. Ask the author to replace each one, or offer to replace it with a made-up name.
4. In a fix or a change, every part that the fix or the change does not reach stays word for word.
5. One part per message, and at most three questions per message, unless the author asks for the whole draft at once.
6. The author knows their own work and is no specialist in AI. Everything the author reads is in plain words and in the terms of that work, as the interview guide sets out: no point, rule or part numbers, no names of this skill's own files, none of the words the guide rules out. Ask about the job, never for instructions written for Claude.

When two rules conflict, the higher one wins.

## Checks before output

Each question is answered yes or no from the files and the conversation.

1. Does each of the thirteen points meet every condition under "Met when", as the judging guide reads it? It prevents a finding of the Grader on wording the Builder could have written.
2. Does the skill do one job, by the test of the guide to splitting? It prevents a skill too wide for Claude to load at the right moment.
3. Does the check script report no failure, with the skill file at most 2,000 words or the reason in the brief? It prevents a skill that fails on upload.
4. Does every line of the skill file change what Claude does, with every list, example, rare case and occasional check in a reference file named with when to read it? It prevents a skill file that grows with every build.
5. Are the rules of the standard that apply in the skill file word for word, before its other rules? It prevents a missing or changed rule.
6. Does every example, banned word, test and fact come from the author, and is every gap on the list of open items? It prevents content the author never chose, and gaps nobody fills.
7. Are the files free of real companies, products, customers and people, and of history? It prevents a shared skill that gives away an employer's material.
8. Are there three to five tests with yes-or-no properties, one normal request, one with something wrong, and the model named? It prevents tests that prove nothing.
9. Does the skill card hold every item of Part D, and the skill file none of them? It prevents a skill without the page its users need.
10. Are the files free of the words that `references/output-forms.md` rules out? It prevents instructions that Claude cannot follow the same way twice.
11. Read the skill card and the summary as someone who never saw this conversation: would they know what the skill does and what to do next? It prevents a page its reader cannot act on.

## The output

- **Format:** Markdown files in the forms of `references/output-forms.md`, a .skill file, and the summary of step 11 in the conversation.
- **Language:** English, for the conversation and the files. The skill it builds works in the language of answer 8 of the brief.
- **Length:** the skill file as step 9 sets it; the summary at delivery at most 200 words.
- **Parts:** the skill's folder with the skill file, `references/` and `scripts/`; its .skill file; the tests; the skill card; the brief.
- **Left out:** installing, sharing, publishing and checking. The author installs the skill, and the Grader checks it.

## Reference files

Paths are relative to this skill's folder.

- `references/interview-guide.md`: read at step 1, and at steps 2 and 5.
- `references/template.md`: read at steps 2, 5, 6 and 7.
- `references/splitting.md`: read at step 3.
- `references/quality-standard.md`: read in full before the first draft at step 5, and at step 9.
- `references/judging-guide.md`: read at step 5 when a reading is unclear, and at step 9.
- `references/examples-to-avoid.md`: read before the first draft at step 5.
- `references/fix-guide.md` and `references/report-form.md`: read at step 4 for a fix.
- `references/change-guide.md`: read at step 4 for a change.
- `references/output-forms.md`: read at step 5 when a script is offered, and at steps 7, 8 and 11.
- `references/test-run.md`: read at step 10.
- `references/example-output/`, a sample skill before its fix, the Grader's report on it, and its files after the fix: read at step 4 for a fix, and at step 8 when a form is unclear.
- `scripts/check_and_package.py`: run at step 9.
