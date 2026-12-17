# Judging guide

Version: 1
Date: 17 November 2026
Sources: the quality standard, and the page of Anthropic named in the text, read 17 November 2026

How the Grader reads the conditions of the quality standard, so that every run reads a case the same way. Where the standard's own words settle a case, this guide quotes them. Where they leave a choice, the guide gives the Grader's reading and marks it so. The standard always wins over this guide. A case that neither settles is judged as the next part says, and listed in the report among the judgments that could go the other way.

## Contents

- Reading any condition
- A prompt that is not yet a skill
- Point by point, 1 to 13
- The four rules
- Contradictions
- Tests
- The result
- Fixes

## Reading any condition

- Each condition under "Met when" is judged on its own. A point is met only when every one of its conditions is met.
- A condition that starts with "For each", "If" or "Where" is met when there is nothing it applies to, and the report says that there is nothing. For example, a skill with no optional inputs meets the third condition of point 3, and a skill that posts, sends, saves and changes nothing meets the third condition of point 4. The Grader's reading.
- A condition that asks for something to be listed, marked, named or stated is met only when the material says it in words, in the skill file or in a file that the skill file names. The Grader does not infer it from other text. The Grader's reading.
- Where a condition can be read two ways and this guide does not settle it, the condition is not met. The burden of proof is on the text: it must show that the condition is met. The case is listed among the judgments that could go the other way, with what would settle it. Anthropic grades the same way: a pass needs concrete evidence, without the benefit of the doubt (Evaluating skill output quality, Grading principles). The one exception is the condition on one job, read under point 1.
- The material is what the author gave. A file that the skill file names but that was not given cannot be judged, and the conditions that need it are not met.

## A prompt that is not yet a skill

A prompt has no header and no folder. Its whole text is read as the body of a skill file, and every point is judged on it. The first condition of point 1 is not met, because a prompt has no description, and point 12 is not met. The report lists one fix for both: the Builder gives the prompt the form of a skill, with a description that says [what it does and when to use it, from the author]. The check script is not run, and the report says so.

## Point by point

### Point 1: one job, and when it applies

- For the first condition, only the description at the top of the skill file counts. The standard: "the situations must be in the description, not only in the body of the skill file". The description must say both what the skill does and in which situations Claude should use it.
- For the second condition, the Grader lists every kind of result that the description, the purpose and the output definition name, and every branch of the instructions that starts from a different kind of request. It then applies the test of `splitting.md` to each pair: would a user ever ask for one without the other?
- The second condition is not met only when the Grader can write, for two of the kinds, a request that a user would make for one without the other. The report gives that request and names each job in a line of its own, in a user's words. Where the Grader cannot write such a request, the condition is met. This is the exception to the burden of proof: a split that is not needed costs the author more than a skill that is a little wide. The Grader's reading.
- A short and a long form of the same result, the same result in two languages, and the same parts written for two audiences are one kind of result. The parts of one result, such as the headings of a note, are not results of their own. The Grader's reading.
- A check or a review that the skill makes of its own draft is a step, not a job. A skill that writes a thing and, on another request, checks a thing that someone else wrote holds two jobs. The Grader's reading.

### Point 2: purpose and success

- The purpose and the success may stand anywhere in the skill file, the description included, labelled or not.
- Each must be one sentence. A purpose that is met only by putting two sentences together does not meet the first condition. The Grader's reading.
- A success sentence made only of quality words, such as "high quality" or "engaging", does not meet the second condition. The standard says so. A quality word with something more, such as the reader it is for, meets it: "clear enough for a sales rep to use in a call" says what a good result achieves. The Grader's reading.
- The success is a sentence of its own, as the point's title asks for "one sentence each". A sentence that says what the skill does, with its aim, is the purpose, and meets the second condition only when another sentence says what a good result looks like or achieves. The Grader's reading.
- "For whom" may be said by a role or a group, or by the words of the instructions to the person who uses them, such as "you", "your" or "my". The Grader's reading.

### Point 3: inputs

- Required or optional is marked in words, such as "required", "optional", "needed" or "if available". The Grader's reading.
- Where an input comes from is stated for each input: the user in the conversation, a file the user attaches, or a tool the skill uses.
- For a required input, the instructions say what Claude does when it is missing: it asks for it, or it carries on and marks the gap in square brackets, as the standard says. A gap marked in another way, such as "TBD" for "to be determined", does not meet the second condition. Instructions that cover only some of the required inputs do not meet it either.
- The second and third conditions cover every input that the instructions use, listed or not. An input that the instructions do not mark counts as required, because the first condition asks that each input be marked. The Grader's reading.
- What Claude does when an input is missing or absent must be said in words. An order of steps from which it could be worked out does not say it. The Grader's reading.
- A fact about a company that the instructions use and that no input supplies, such as a product's price written into a step, fails the first condition, because such knowledge is an input. The line is quoted under point 13 as well, where it also fails the condition on real companies when the company is real. The Grader's reading.

### Point 4: procedure

- The first condition is met when every decision and every check, and every instruction whose order matters, such as reading the user's material before writing, stands in a step that is numbered or listed one per line, in the order Claude follows. Instructions that can be followed in any order, such as how to write, may stand as plain text. Steps are instructions in a fixed order, including instructions that each write one part of the output. A description of the parts of the output that gives no instruction is not a step. A list of rules is not a procedure, even when it stands one per line: steps say what Claude does first, next and last. The Grader's reading.
- The second condition is met when at least one step marks a decision or a check, with words such as those the standard names: "choose", "pick", "only if" or "check". The Grader does not look for decisions that the steps do not mark. The Grader's reading.
- The third condition applies only when the skill posts, sends, saves or changes anything outside the conversation. It is met when the approval is a step of the procedure.

### Point 5: rules and their order of priority

- The rules may stand in a list or inside the steps. Any instruction on what the output must or must not contain, or how it is written, counts as a rule, including an instruction on one part of the output. The Grader's reading.
- The order of priority must be stated as an order for when rules conflict. The standard allows it to rank the rules or the qualities they serve. A list of rules that does not say it is in order of priority, or that the first wins, does not meet the second condition. The Grader's reading.

### Point 6: checks before output, and banned words

- The list of checks must be checks that the output must pass before it is shown. The standard allows one list of questions to serve this point and point 9.
- The second condition applies when the output is text for people to read in the name of the user or of their company: an email, a post, a page, a document or a message that someone sends, hands over or publishes as their own. A summary, notes or a check for the user's own reading is not such text, and the condition does not apply. The Grader's reading.
- Where it applies, the banned words are a list of words or phrases in a reference file of the skill. A list written out in the skill file does not meet the condition, because point 13 puts lists in reference files. A general instruction, such as "avoid jargon", or a rule about punctuation does not make a list of words and phrases. The Grader's reading.

### Point 7: the output

- The format, the length, and what the output includes and leaves out may be stated anywhere in the skill file, in the steps and the rules as well as in a part on the output.
- The format is the form of the whole output, as in the standard's examples: "plain text for a LinkedIn post or one page with named headings for a battle card". Naming only the kind of output, such as "an email", does not state its format. A way of marking parts inside the output does not state the form of the whole output. A template that the instructions give for some answers only, or allow to be changed freely, states the format of those answers only. The Grader's reading.
- The length is a range or a maximum, in words, characters, lines, pages or minutes. "Short" or "concise" alone does not meet the second condition. The Grader's reading.
- The third condition needs both what the output includes and what it leaves out. An instruction that keeps a kind of content out of the output, such as "never include pricing", says what it leaves out, and so do parts given only when the user asks for them. The Grader's reading.

### Point 8: examples

- The first condition needs both examples of good output and examples of output to avoid, as files in the skill's folder, named by the skill file one by one or as a named set. The standard: a short phrase inside a rule "does not count as an example of output to avoid".
- For the second condition, whether the author supplied or approved an example is taken from what the material says, such as a line in the skill card or the brief, or from the author's answer at step 1 of the Grader's procedure. Where neither says, the condition is not met, and the report says why. The Grader's reading.

### Point 9: self-check

- Met when the instructions have Claude answer a short list of questions or tick boxes about its own draft before showing it, and rewrite what fails. Both are needed. A general instruction, such as "review your work", does not meet it. The standard says so.

### Point 10: tests

- Between three and five tests. Two or six do not meet the first condition. With no tests, the second and third conditions are not met either, because no test lists properties or names a model. The Grader's reading.
- Each test has a request written as a user would write it, and the material that goes with it, or the words "no material" when the request needs none.
- The second condition fails when any property of any test is only a quality word, such as "relevant", "well written" or "engaging", because the condition asks that each property can be judged yes or no. The property is also listed among the weak test properties. The Grader's reading.
- The third condition is met when the tests file names at least one model by its name. "The default model" or no model does not meet it. The Grader's reading.
- The list of requests that should and should not load the skill is a "Stronger when" item and never decides the point.

### Point 11: the skill card

- The first six conditions are judged on the skill card, and the seventh on the skill file. Without the skill card, the six are not met, and the report says that no skill card was given.
- A version is a whole number. "v3" and "Version 3" are the number 3. A version such as "1.0" or "2.1" does not follow the standard's numbering, so the second condition is not met. The second condition also needs one line for each version, with a date, what changed and why. The Grader's reading.
- The third condition needs the model by its name. The Grader's reading.
- The fourth condition is met by a list that names the material a user has ready and every setting or tool that the instructions use: code execution where the skill has a script, each connector, and a web search where a step makes one. A statement that the skill needs nothing but the user's material meets it when the instructions use no setting or tool. The Grader's reading.
- The fifth condition needs both how the skill is installed and how a user asks for it, each for the Claude app and for Claude Code. The Grader's reading.
- The sixth condition is met when the skill card names at least one kind of request that the skill is not for, with what to do instead. A skill whose brief or skill card says it belongs to a set must name the other skills of the set. The Grader's reading.
- The seventh condition fails when the skill file holds the version, the lines of earlier versions, the model, the steps to install it or the author's details. A version number in the name of a file is not a detail held in the skill file. What the skill file says about what Claude does when an input is missing serves point 3 and does not fail it. The Grader's reading.

### Point 12: the form Anthropic sets for a skill

- The Grader runs `scripts/check_and_package.py` on the skill's folder and judges each condition from its result: a line that starts with "FAILS" fails the condition it names. The report quotes the lines the script printed.
- When the skill is given as loose files instead of its folder, the Grader judges the files as given: the skill file counts as the folder's `SKILL.md`, the folder takes the skill's name, and the report says so. Where code can be run, the Grader puts the files into such a folder and runs the script on it.
- Where code cannot be run, the Grader checks the conditions by reading and counting, and the report says so. The words are counted as the script counts them: every group of characters between spaces or line breaks, the header included.
- The script cannot judge whether the skill file says when to read each reference file. The Grader reads it: each reference file must be named with the step or the case in which Claude reads it, such as "read at step 4" or "when the request is in another language". A list of file names with what each holds, and nothing on when, does not meet the condition. The Grader's reading.
- The sixth condition: above 2,000 words, it is met only when the brief gives a reason for the length. Without the brief, it is not met.

### Point 13: a lean skill file

- The first condition is judged on the text. It fails when the Grader can quote a line that explains what Claude already knows, such as what a battle card is or how a webinar works, or that says again what the skill file says elsewhere. After a comparison, it also fails on an instruction whose property is met in every run without the skill, when the instruction is there only for that property. The report quotes each such line. The Grader's reading.
- What another point's "Met when" asks for, written once and briefly, earns its place. A purpose sentence earns its place, and a second paragraph that says the purpose again does not. The Grader's reading.
- The second condition fails when the skill file itself holds a list of three or more words, phrases, patterns or language rules that Claude checks against; more than one example of output; an instruction for a case that a normal request does not meet, such as input in another language; or a check made only in some cases. A list of steps, a ranked list of rules and the checks made on every output belong in the skill file. The Grader's reading.
- The second condition also fails the other way: when the checks made on every output, or questions Claude answers on every run, such as a review of every draft, stand in a reference file and not in the skill file. Moving material that every run needs out of the skill file to get under the size limit does not make the file lean. The report quotes the reference file and names the material. The Grader's reading.
- The third condition is judged on every line of the skill file and of each reference file. History is a line that says who decided something or when; what an earlier version said, why something was changed or what caused it; or how a piece was made. Examples: "Changes in version 3: the checks moved to step 5."; "Rule 4 was added after the sales team asked for it."; "These examples are made up from the first reports."
- None of these is history: the reason a rule holds, such as "readers take an exclamation mark as a sales pitch"; the header of a reference file with its version, date and its sources listed once; a source that the output shows the user; a date that is part of a fact. The version and the date of the skill itself are judged under point 11 only. The Grader's reading.
- One line of history fails the third condition. The report quotes each such line with its file. The fix moves it to the skill card, and keeps any rule that stands in the same line.
- For the fourth condition, a name is real when the author says so, or when the Grader knows it as the name of a real company, product or public person. A name that the author says is made up counts as made up. Where the author gives no answer, a name the Grader does not know as real counts as made up, and the report lists it among the judgments that could go the other way. A figure or a claim tied to a real name fails the condition as well. Three kinds of name do not fail it, as the standard says: Claude and Anthropic; a tool or a system that the skill works in or through; and the author of a method, given as the method's source. The report quotes each line that fails, with its file. The Grader's reading.

## The four rules

- Rule 1 applies to a skill whose instructions have Claude post, send, save or change anything outside the conversation, or allow it when the user asks, such as writing a file into the user's folder. A skill that only answers in the conversation does not carry it. The Grader's reading.
- Rule 2 applies to a skill that takes facts from a document the user gives it, whatever the document holds. The Grader's reading.
- Rule 3 applies to a skill whose output can contain names, figures, quotes, dates or claims about the user's company, its products, customers, competitors or market, as the standard says.
- Rule 4 applies to a skill whose instructions have Claude revise a draft with the user, or whose output is a draft that a user would ask to have changed. The Grader's reading.
- A rule that applies is met only when all its words are in the skill file, in the same order, its title included. Formatting, numbering and line breaks do not count. A rule written with different words, even with the same meaning, is not met, and the Grader quotes the closest text. The check script reports which rules it finds word for word.
- For a rule that is met, the report says under "Placement" whether the rules stand before all other rules, in the standard's order. A rule in the wrong place is still met, and the change is a fix in the group of rules.
- A rule that the skill carries though it does not apply is judged under point 13, like any other line.

## Contradictions

Two rules contradict when there is a case, likely in normal use, in which following one breaks the other. The report names that case. Two rules that only overlap, or that say the same thing twice, do not contradict. The four rules count only when they are in the skill file. The Grader's reading.

## Tests

- The Grader runs each test as the skill would, with its instructions and files only. Where the instructions say nothing, the answer does nothing extra.
- The Grader's own rule on invention still holds in a run. Where the instructions would need a fact that the material does not hold, the answer leaves a gap in square brackets, and the report lists the gap under the test. This shows where the skill gives Claude no source.
- A property that cannot be judged yes or no from the answer and the material counts as not met, with the reason "Could not be checked".
- A test passes in the Grader's run only when every one of its properties is met.
- In a comparison, a property met in every run, with the skill and without it, is listed among the weak test properties, with the verdicts of the runs as the reason. Whether the skill beats the runs without it is decided as the standard says under "The three results".

## The result

- "Not ready." is the result when any condition is not met, any rule that applies is not met, any test did not pass, or a comparison was run and the skill does not beat the runs without it.
- "Ready, comparison not run." is the result when every point and every rule that applies is met and every test passed in the Grader's own run, and no comparison was made.
- "Meets the standard." is the result when every point and every rule that applies is met, every test passes in each run with the skill, and the skill beats the runs without it.
- When the only conditions not met wait for content that only the author can supply, the result is still "Not ready.", and the first page says that the open items are all the author's to supply.

## Fixes

- When the skill holds several jobs, the split into a set is the first fix. It names each job, and says that the other fixes are made when each skill of the set is built.
- The smallest change is the change after which the condition is met and nothing else is different.
- A fix names where the change goes: the heading, the step or the line, quoted.
- A fix that needs content from the author names it in square brackets, such as [the examples of good output: two battle cards that the author chooses].
