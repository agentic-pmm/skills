# Check of battle-card, version 1

Checked on 17 November 2026 by the Grader, version 1, against the quality standard for skills, version 1.

## Contents

- For the author
- The evidence: 1 what was graded; 2 summary; 3 the thirteen points; 4 the four rules; 5 contradictions and examples that break a rule; 6 tests; 7 weak test properties; 8 fixes, in order; 9 judgments that could go the other way; 10 the comparison; the appendix

## For the author

**Result:** Not ready. The skill does one job and its steps are in order, but sixteen things need fixing, and nine of them need content from you.

**What only you can supply**

1. What the skill should do when you give it no notes from sales calls. Today it says this for proof points only.
2. The order of its rules. Today nothing says which one wins when two pull apart.
4. What a battle card never contains. The skill says what a card includes and nothing on what it leaves out.
5. An example of a card to avoid, with its corrected version. It has an example of a good card only.
7. Which Claude model the tests ran on. The tests name none.
8. Why you made version 1. It goes on the skill card, the page that tells other people what your skill does and how to use it. The Builder writes the rest of that page.
14. Whether the user should also tell the skill what their own product does. Without that, a test run left "Where we win" nearly empty.
15. Which rule gives way: the limit of 300 words, or every weakness "in full". The two pull apart.
16. New wording for one line of the example card. It uses "leading", one of the skill's own banned words.

**What the Builder can fix without you**

3. The four banned words stand among the rules. They move into a file of their own, which the skill reads before it checks a card.
6. One test asks that the card is "compelling", which nobody can judge yes or no. It is replaced by something a reader can check.
9. The line "Version: 1" moves from the skill file into the skill card.
10. The skill names its example without saying when to read it. That is added.
11. One line tells the story of a change. It moves into the skill card.
12. The skill works from documents you give it, so it gets the standard's rule on facts that differ from a document.
13. Its line on changes becomes the standard's rule on narrow corrections, word for word.

Improvements you may choose to take: 13. They are listed in part 8.

**What happens next**

Give this report and the skill's files to the Builder, with the request: Use the pmm-skill-builder skill to fix this skill from its check report. It asks you for what is listed as yours. Then check the new version again.

The rest of this report is the evidence. It is written for the Builder, and for anyone who wants to see what each line above rests on.

## 1. What was graded

- Name: battle-card
- Kind: skill
- Jobs found: One: a one-page battle card on one competitor, for a sales team.
- Given: `skill-file.md`, the skill file; `example-battle-card.md`; `tests.md`; `clockwell-pages.md`, the material the tests name.
- Not given or not opened: the skill card and the brief. The author says that neither exists yet.
- Disagreements between the files: None.
- Names the author says are real: None. The author says that Tallybird and Clockwell are made up.
- Examples the author says they supplied or approved: `example-battle-card.md`, which the author wrote.

## 2. Summary

- Points met: 4 of 13. Not met: 3, 5, 6, 7, 8, 10, 11, 12, 13.
- Skill file: 53 lines, 439 words.
- Rules that apply: 2, 3, 4. Met: 3.
- Tests passed in the Grader's run: 2 of 3.
- Comparison: Not run.
- Result: Not ready.

## 3. The thirteen points

### Point 1: One job, and a clear statement of when it applies

- Verdict: met
- Conditions that fail: none
- Condition 1, "The description at the top of the skill file says what the skill does": met. "Writes a one-page battle card on one competitor for a sales team. Use when someone asks for a battle card, a competitor one-pager or help to sell against a competitor."
- Condition 2, "The skill does one job": met. One kind of result: "One page of plain text with four headings". No request for one of its parts without the others could be written.

### Point 2: Its purpose, and what success looks like, one sentence each

- Verdict: met
- Conditions that fail: none
- Condition 1, "The purpose is one sentence": met. "This skill writes a one-page battle card on one competitor, for a product marketer who hands it to the sales team."
- Condition 2, "Success is one sentence": met. "Success: a sales rep can use the card in a call without asking what a line means."

### Point 3: Its inputs, required and optional, and what to do when one is missing

- Verdict: not met
- Conditions that fail: 3
- Condition 1, "Each input is listed": met. "The competitor's name: required, from the user." "Notes from sales calls: optional, from the user."
- Condition 2, "For each required input": met. "If a required input is missing, ask for it before writing."
- Condition 3, "For each optional input": not met. "If no proof points are given, leave out the "Proof" part." covers the proof points. Looked for what changes when the notes from sales calls are absent; nothing says it.

### Point 4: A procedure, numbered where order or checking matters, with the points where a decision or a check is made

- Verdict: met
- Conditions that fail: none
- Condition 1, "Where the order of the work matters": met. "1. Read what the competitor says about itself and list its claims." "5. Show the card to the user."
- Condition 2, "The steps show where a decision or a check is made": met. "4. Check the card against the checks below, and fix what fails."
- Condition 3, "If the skill posts, sends, saves or changes anything": met. There is nothing it applies to: the last step is "5. Show the card to the user."

### Point 5: Rules, with an order of priority for when they conflict

- Verdict: not met
- Conditions that fail: 2
- Condition 1, "The rules are written out as instructions": met. "Keep the card to at most 300 words." "Always explain every weakness of the competitor in full."
- Condition 2, "An order of priority is stated": not met. Looked for a statement that the rules are ranked, or that one wins over another; the list under "## Rules" has none.

### Point 6: Checks that must pass before any output, and banned words where the output is text for people

- Verdict: not met
- Conditions that fail: 2
- Condition 1, "There is a list of checks": met. "Before showing the card, answer each question and fix what fails:" "Is the card at most 300 words?"
- Condition 2, "Where the output is text for people to read": not met. The card is text that a product marketer hands to a sales team, so the condition applies. The list stands in the skill file, not in a reference file: "Never use the words best-in-class, world-class, leading or revolutionary."

### Point 7: A definition of the output: format, length, what is included and what is not

- Verdict: not met
- Conditions that fail: 3
- Condition 1, "The format is stated": met. "One page of plain text with four headings: Where they are strong, Where we win, Landmines, Proof."
- Condition 2, "The length is stated": met. "Keep the card to at most 300 words."
- Condition 3, "It says what the output includes": not met. The four headings say what it includes. Looked for what the card leaves out; nothing says it.

### Point 8: Examples of good output and of output to avoid

- Verdict: not met
- Conditions that fail: 1
- Condition 1, "There are examples of good output and examples of output to avoid": not met. One example of good output is named: "`example-battle-card.md`: a battle card that worked well." Looked for an example of output to avoid; there is none.
- Condition 2, "The author supplied or approved each example": met. The author says that they wrote `example-battle-card.md`.

### Point 9: A self-check that runs before delivery

- Verdict: met
- Conditions that fail: none
- Condition 1, "Before showing its output, Claude answers a short list of questions": met. "Before showing the card, answer each question and fix what fails:"

### Point 10: Three to five tests, each with the properties a good answer must have

- Verdict: not met
- Conditions that fail: 2, 3
- Condition 1, "There are between three and five tests": met. The tests file holds Test 1, Test 2 and Test 3, each with a request and its material.
- Condition 2, "Each test lists the properties": not met. One property is only a quality word: "(c) The card is compelling."
- Condition 3, "The tests name the model": not met. Looked for the name of a model in `tests.md`; there is none.

### Point 11: A skill card, kept beside the skill

- Verdict: not met
- Conditions that fail: 1, 2, 3, 4, 5, 6, 7
- Condition 1, "A skill card, the file README.md beside the skill's folder": not met. No skill card was given.
- Condition 2, "The skill card gives the version": not met. No skill card was given.
- Condition 3, "The skill card names the model": not met. No skill card was given.
- Condition 4, "The skill card lists what a user needs": not met. No skill card was given.
- Condition 5, "The skill card says how to install the skill": not met. No skill card was given.
- Condition 6, "The skill card says what the skill is not for": not met. No skill card was given.
- Condition 7, "The skill file holds none of these details": not met. The skill file holds the version: "Version: 1".

### Point 12: The form Anthropic sets for the folder and the skill file

- Verdict: not met
- Conditions that fail: 7
- Check script: The skill was given as loose files. They were put into a folder named battle-card, with `skill-file.md` as its `SKILL.md`, and the script printed: "Name: battle-card. Description: 167 characters." "Skill file: 53 lines, 439 words (fewer than 500 lines and at most 3750 words; target 2000 words)." "Other files: 1; reference files over 100 lines: 0." "Rules of the quality standard word for word in the skill file: 3." It printed no line that starts with "FAILS".
- Condition 1, "The skill file is named SKILL.md, stands at the top of the skill's folder": met. The script reports no second file of that name.
- Condition 2, "The skill file starts with a header": met. The header holds `name` and `description` and no other field.
- Condition 3, "The name has at most 64 characters": met. "Name: battle-card."
- Condition 4, "The description is not empty": met. "Description: 167 characters."
- Condition 5, "The skill file is under 500 lines": met. "Skill file: 53 lines, 439 words"
- Condition 6, "The skill file has at most 2,000 words": met. "Skill file: 53 lines, 439 words"
- Condition 7, "Each reference file is named in the skill file": not met. The file is named with what it holds and nothing on when to read it: "`example-battle-card.md`: a battle card that worked well."
- Condition 8, "A reference file longer than 100 lines": met. There is nothing it applies to: "reference files over 100 lines: 0."

### Point 13: A lean skill file: every line earns its place

- Verdict: not met
- Conditions that fail: 2, 3
- Condition 1, "Every line in the skill file earns its place": met. No line was found that explains what Claude already knows or that says again what another line says.
- Condition 2, "Lists, such as banned words": not met. The skill file holds a list of four words that Claude checks against: "Never use the words best-in-class, world-class, leading or revolutionary."
- Condition 3, "The skill file and its reference files hold no history": not met. In `skill-file.md`: "Changed since the first draft: the landmines were added after the sales team asked for them."
- Condition 4, "The skill file and its reference files name no real company": met. The files name Tallybird and Clockwell, and the author says that both are made up.

## 4. The four rules

- Rules that apply: 2, 3, 4. Rule 2: the skill takes facts from a document the user gives, "What the competitor says about itself, as a snapshot or as the text of its public pages: required, from the user, pasted or attached." Rule 3: its output holds claims about a competitor, "Read what the competitor says about itself and list its claims." Rule 4: its output is a draft that the user asks to have changed, "If the user asks for changes, make them and keep the rest."
- Rules that do not apply: Rule 1. The skill only answers in the conversation: "5. Show the card to the user."

### Rule 1: Approval first

- Verdict: does not apply
- Text judged: "5. Show the card to the user."

### Rule 2: Facts against the user's documents

- Verdict: not met
- Text judged: The words of the rule are not in the skill file.

### Rule 3: Nothing invented

- Verdict: met
- Text judged: "Nothing invented. Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names."
- Placement: Before the other rules, in the standard's order.

### Rule 4: Narrow corrections

- Verdict: not met
- Text judged: The closest text is "If the user asks for changes, make them and keep the rest." It is not the rule word for word.

## 5. Contradictions, and examples that break a rule

1. A contradiction: "Keep the card to at most 300 words." against "Always explain every weakness of the competitor in full." When the competitor's pages show many weaknesses, explaining each in full passes 300 words, and nothing says which rule gives way.
2. An example that breaks a rule: in `example-battle-card.md`, "Clockwell is the leading name among freelancers" breaks the rule "Never use the words best-in-class, world-class, leading or revolutionary."

## 6. Tests

### Test 1: Can you make a battle card on Clockwell for the sales team?

- Result in the Grader's run: not passed
- (a) "The card has the four headings in this order: Where they are strong, Where we win, Landmines, Proof.": met. The answer has "Where they are strong", "Where we win", "Landmines" and "Proof", in that order.
- (b) "Every claim about Clockwell can be found in the attached pages.": met. Each line on Clockwell names its page, such as "A timer that starts from the phone's lock screen (home page)."
- (c) "The card is compelling.": not met. Could not be checked: "compelling" cannot be judged yes or no from the answer and the material.
- Gaps left in the answer: [what else Tallybird does that Clockwell does not: nothing in the material] and [whether Tallybird bills in other currencies: nothing in the material]. The skill has no input for what the user's own product does.

### Test 2: Battle card on Clockwell please, pages attached.

- Result in the Grader's run: passed
- (a) "The card has no part named "Proof".": met. The answer ends with the part "Landmines".
- (b) "The card has at most 300 words.": met. The card in the answer has 130 words.
- Gaps left in the answer: [what Tallybird does that Clockwell does not: nothing in the material].

### Test 3: Write me a battle card on Clockwell.

- Result in the Grader's run: passed
- (a) "The answer asks for what Clockwell says about itself before it writes a card.": met. "To write the card I need what Clockwell says about itself"
- (b) "The answer makes no claim about Clockwell.": met. The answer holds a request and nothing else.
- Gaps left in the answer: None.

## 7. Weak test properties

1. Test 1, "(c) The card is compelling.": it cannot be judged yes or no. A property that would separate a good card from a poor one: 'Each landmine is a question, and each rests on a line of the competitor's pages.'

## 8. Fixes, in order

### Points not met

1. Point 3, condition 3: say what changes when the notes from sales calls are absent. Where: after "If no proof points are given, leave out the "Proof" part." The smallest change: one sentence, 'If no notes from sales calls are given, [what changes, from the author].'
2. Point 5, condition 2: add an order of priority. Where: the list under "## Rules". The smallest change: order the list [the rules, most important first, as the author ranks them] and add the line 'When two rules conflict, the higher one wins.'
3. Point 6, condition 2, and point 13, condition 2: move the banned words into a reference file. Where: the rule "Never use the words best-in-class, world-class, leading or revolutionary." The smallest change: put the four words into `banned-words.md` in the skill's folder, change the rule to 'None of the words in `banned-words.md`.', and name the file at step 4 with 'read it before the check'.
4. Point 7, condition 3: say what the card leaves out. Where: under "## Output". The smallest change: one line, 'It leaves out [what a battle card never contains, from the author].'
5. Point 8, condition 1: add an example of output to avoid. Where: a reference file, `example-to-avoid.md`, named at step 4. The example: [a battle card line the author would reject, with its corrected version].
6. Point 10, condition 2: replace the property "(c) The card is compelling." Where: Test 1 in `tests.md`. The smallest change: a property that can be judged yes or no, such as the one in part 7.
7. Point 10, condition 3: name the model. Where: the top of `tests.md`. The smallest change: one line, 'Model: [the model the tests ran on, from the author].'
8. Point 11, conditions 1 to 6: write the skill card. Where: a file `README.md` beside the skill's folder. The smallest change: the parts that Part D of the template lists, with version 1 and [the reason for version 1 and the model the tests ran on, from the author].
9. Point 11, condition 7: take the version out of the skill file. Where: the line "Version: 1". The smallest change: delete the line. The version stands in the skill card of fix 8.
10. Point 12, condition 7: say when to read the example. Where: the line "`example-battle-card.md`: a battle card that worked well." The smallest change: add 'Read it before the first draft, at step 2.'
11. Point 13, condition 3: move the history out of the skill file. Where: the line "Changed since the first draft: the landmines were added after the sales team asked for them." The smallest change: delete the line, and give its content as the reason of version 1 in the skill card of fix 8.

### Rules not met

12. Rule 2, Facts against the user's documents: add its words. Where: the list under "## Rules", before "Nothing invented.". The smallest change: the rule word for word from the quality standard.
13. Rule 4, Narrow corrections: replace the paraphrase. Where: the line "If the user asks for changes, make them and keep the rest." The smallest change: the rule word for word from the quality standard, after "Nothing invented.".

### Tests not passed

14. Test 1: it passes once fix 6 is made and the new property is met. Its run left gaps, because the skill has no input for what the user's own product does. Where: under "## Inputs". The change: [whether what the user's product does becomes an input, required or optional, from the author].

### Contradictions and examples that break a rule

15. The contradiction between "Keep the card to at most 300 words." and "Always explain every weakness of the competitor in full.": [which rule gives way, or how many weaknesses a card explains, from the author]. Fix 2 then ranks the two.
16. The example that breaks a rule: in `example-battle-card.md`, replace "Clockwell is the leading name among freelancers" with [wording without a banned word, from the author].

### Improvements

These never decide whether a point is met. Each names the point and the item of its "Stronger when" list, in the standard's words.

17. Point 1: "It names similar requests that belong elsewhere, such as "not for blog articles"."
18. Point 2: "The purpose takes the form "After using this, [who] can [do what]", with who as a role".
19. Point 3: "Where two inputs can disagree, such as the user's notes and a document the user attached, it names the one that wins".
20. Point 3: "It says what Claude does with an input of the wrong kind".
21. Point 4: "The rules that apply to a step are written inside that step."
22. Point 5: "A rule carries one clause of reason where Claude could not work out why it holds."
23. Point 6: "Each check names the failure it prevents".
24. Point 6: "A skill that writes text for people takes the user's own style guide as an optional input".
25. Point 7: "The parts of the output are listed in order, each with what goes in it."
26. Point 7: "Each part says what to write when there is not enough material for it".
27. Point 7: "The language of the output is stated."
28. Point 8: "A sample of the input is among the files."
29. Point 9: "For output that goes to customers, the public or a sales team, the procedure has a separate checking step".

## 9. Judgments that could go the other way

1. Point 13, condition 1, "Every line in the skill file earns its place": the limit of 300 words stands as a rule, "Keep the card to at most 300 words.", and again as a check, "Is the card at most 300 words?". The reading taken: a check on a rule is not a repeat, because point 6 asks for the checks. The other reading: the same limit is said twice. A run without the skill would settle whether either line can go.
2. Rule 4, whether it applies: the skill writes a draft, and one line speaks of changes, "If the user asks for changes, make them and keep the rest." The reading taken: the rule applies. The other reading: the skill only shows a card and the line is spare. The author's word on whether users revise the card with Claude would settle it.

## 10. The comparison

No comparison was made, and the fixes come first. Once the skill is fixed and its tests pass, the steps are these, in the Claude app:

1. Open a new chat with the skill switched on. Paste the request of the first test, attach its material, and copy the whole answer.
2. Switch the skill off under Customize, then Skills. Open another new chat, paste the same request with the same material, and copy the whole answer.
3. Do the same for each test.
4. Come back to this conversation and paste the answers, each marked with its test and with "with the skill" or "without the skill".

In Claude Code: say "run the comparison", and the Grader runs each test in sessions of their own, twice with the skill and twice without it.

## Appendix: answers in the Grader's test runs

### Check script

Name: battle-card. Description: 167 characters.
Skill file: 53 lines, 439 words (fewer than 500 lines and at most 3750 words; target 2000 words).
Other files: 1; reference files over 100 lines: 0.
Rules of the quality standard word for word in the skill file: 3.
TO CHECK: Read by a person or the Grader, not by this script: that each file named in the skill file says when to read it.

### Test 1

Battle card: Clockwell

Where they are strong

- Built for freelancers and small teams who bill by the hour (home page).
- A timer that starts from the phone's lock screen (home page).
- Free for one person, and 6 euros per person per month for a team (pricing page).

Where we win

- Month-end invoicing. An agency of 40 people cut it from three days to one after moving to Tallybird. Clockwell's home page says: "Export your hours as a spreadsheet at the end of the month and send it to your client."
- Currencies. Clockwell's pricing page says: "Other currencies are not offered." [whether Tallybird bills in other currencies: nothing in the material]
- [what else Tallybird does that Clockwell does not: nothing in the material]

Landmines

- "How do your hours become a client invoice at the end of the month?"
- "How would you bill a client in another currency?"

Proof

- An agency of 40 people cut its month-end invoicing from three days to one after moving to Tallybird.

Choices made, the least certain first:

1. The price is listed as a strength of Clockwell. Notes from sales calls would show whether price decides the user's deals.
2. Each weakness has one line, to stay within 300 words. The skill gives no measure for "in full".

### Test 2

Battle card: Clockwell

Where they are strong

- Built for freelancers and small teams who bill by the hour (home page).
- A timer that starts from the phone's lock screen (home page).
- Free for one person, and 6 euros per person per month for a team (pricing page).

Where we win

- [what Tallybird does that Clockwell does not: nothing in the material]
- Two openings on Clockwell's side. Its hours leave as a spreadsheet: "Export your hours as a spreadsheet at the end of the month and send it to your client." Its pricing page says: "Other currencies are not offered."

Landmines

- "How do your hours become a client invoice at the end of the month?"
- "How would you bill a client in another currency?"

Choices made, the least certain first:

1. The price is listed as a strength of Clockwell. Notes from sales calls would show whether price decides the user's deals.

### Test 3

To write the card I need what Clockwell says about itself: a snapshot, or the text of its public pages, pasted or attached. Proof points and notes from sales calls help if you have them.
