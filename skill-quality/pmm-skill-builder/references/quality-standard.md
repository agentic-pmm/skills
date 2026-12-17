# Quality standard for skills

Version: 1
Date: 17 November 2026

This standard sets what a skill for Claude must contain, and how it is checked. It is written for skills that people build for their own kind of work and share with others at other companies. It applies to the Idea helper, the Builder and the Grader as well.

Facts about Claude and Anthropic in this standard come from Anthropic's own pages, read on 17 November 2026. The page is named in brackets after each fact.

## Contents

- Words used
- The thirteen points: 1 one job, and when it applies; 2 purpose and success; 3 inputs; 4 procedure; 5 rules; 6 checks and banned words; 7 the output; 8 examples; 9 self-check; 10 tests; 11 the skill card; 12 the form Anthropic sets for a skill; 13 a lean skill file
- Four rules
- How a check is made: the Grader's steps, the Grader's own run, the comparison, the three results

## Words used

| Word | Meaning |
|---|---|
| Claude | The AI assistant made by Anthropic |
| Claude app | Claude in a browser or in its desktop app, where a person chats with it |
| Claude Code | Anthropic's tool that works in a folder of files on a person's computer |
| Skill | A folder of files that tells Claude how to do one kind of work, such as writing a battle card from a person's notes. Claude loads the skill when a request matches its description. A person adds a skill to the Claude app as one packaged file, a ZIP archive written here with the extension .skill, and to Claude Code as a folder |
| Skill file | The main file of a skill, named `SKILL.md`. It holds the instructions and starts with a name and a short description |
| Reference file | A file in a skill's folder, other than the skill file, that Claude reads only when the skill file tells it to, such as examples or a list of banned words |
| Author | The person who builds a skill and keeps it current |
| User | Anyone who uses a finished skill, at any company |
| The user's material | What the user gives a skill when it runs, pasted or attached: notes, transcripts, and documents of their company, such as a messaging document or a style guide |
| Brief | The author's written answers about one job, from which the Builder builds one skill. Its form is Part A of the template |
| Set | Several skills that together cover one larger piece of work, each doing one job |
| Skill card | The file `README.md` kept beside a skill's folder, for the people who use the skill: what it does, its version, what a user needs, and how to install it and ask for it |
| Idea helper | A skill that works a rough idea down to one job, or to a set, and writes the brief |
| Builder | A skill that asks an author about a job and turns the answers into a skill built to this standard |
| Grader | A skill that checks a skill against this standard, runs its tests and lists what to fix |
| Template | The form that every new skill starts from, which goes with this standard |

## The thirteen points

Every skill must meet all thirteen points. The Grader judges each point on the skill's files, and judges behaviour through the tests.

Under each point, "Met when" lists the conditions. A point that meets only some of its conditions is not met, and the Grader names the condition that fails. "Stronger when" lists what can make the point work better. The Grader gives these as improvements, but they never decide whether a point is met. A skill takes an improvement only where a test or the author shows that it needs it, because point 13 asks that every line of a skill file earns its place.

### 1. One job, and a clear statement of when it applies

Met when:

- The description at the top of the skill file says what the skill does and in which situations Claude should use it. A description that names only a topic, such as "A skill for messaging", does not meet this. Claude matches a request against the description when it decides whether to load the skill, so the situations must be in the description, not only in the body of the skill file (Agent Skills overview, How Skills work).
- The skill does one job: one kind of request leads to one kind of result. A short and a long form of the same result count as one kind. Steps that always run together for the same request are one job. A skill that holds several jobs, such as planning a launch and writing its messaging, is split into a set, one skill for each job. Anthropic advises separate skills for different workflows, because several focused skills combine better than one large skill (Create custom skills, Best practices).

Stronger when:

- It names similar requests that belong elsewhere, such as "not for blog articles". For a skill of a set, these are the jobs of the set's other skills.
- The situations are put in the words a user would use when asking.

### 2. Its purpose, and what success looks like, one sentence each

Met when:

- The purpose is one sentence that says what the skill produces or does, and for whom.
- Success is one sentence that says what a good result looks like or achieves. A quality word with nothing more, such as "high quality" or "engaging", does not meet this.

Stronger when:

- The purpose takes the form "After using this, [who] can [do what]", with who as a role, such as "a product marketer".
- Success names the decision or the next step that the output feeds, such as "the sales team can use the battle card in a call without asking what a line means".

### 3. Its inputs, required and optional, and what to do when one is missing

Met when:

- Each input is listed, marked as required or optional, with where it comes from: the user in the conversation, a file the user attaches, or a tool the skill uses, such as a connector or a web search. An input is required when the output would be wrong or useless without it, and optional when the output would only be less complete. What the skill must know about the user's company, its products, customers, competitors or market is such an input.
- For each required input, it says what Claude does when the input is missing: it asks for it, or it carries on and marks the gap in the output in square brackets. Either way the user sees what is missing. A gap is never filled from Claude's general knowledge.
- For each optional input, it says what changes when the input is absent.

Stronger when:

- Where two inputs can disagree, such as the user's notes and a document the user attached, it names the one that wins, and Claude tells the user about the disagreement instead of blending the two.
- It says what Claude does with an input of the wrong kind, such as a sales deck where a call transcript was expected.

### 4. A procedure, numbered where order or checking matters, with the points where a decision or a check is made

Met when:

- Where the order of the work matters, or where a decision or a check is made, the steps are numbered in the order Claude follows them. Elsewhere, plain instructions are enough. Anthropic matches how exact a skill is to how fragile the task is: exact steps where one wrong move is costly, a direction where many ways work (Skill authoring best practices, Set appropriate degrees of freedom).
- The steps show where a decision or a check is made, for example by words such as "choose", "pick", "only if" or "check".
- If the skill posts, sends, saves or changes anything outside the conversation, the step where the user approves is part of the procedure.

Stronger when:

- Each decision says what decides it, for example "if the competitor has no public pricing, write the pricing line as a gap".
- The rules that apply to a step are written inside that step.

### 5. Rules, with an order of priority for when they conflict

Met when:

- The rules are written out as instructions, in a list or inside the steps where they apply.
- An order of priority is stated for when rules conflict. It may rank the rules themselves, or the qualities the rules serve, such as "true to the evidence" above "short".

Stronger when:

- Each rule is one instruction, and a breach of it can be seen in the output.
- The order of priority ranks the rules themselves, including those written inside steps, so that it settles every conflict between two rules, such as "write with confidence" against "never claim more than the evidence shows".
- A rule carries one clause of reason where Claude could not work out why it holds. Claude follows an instruction more reliably when it knows the purpose (Evaluating skill output quality, Iterating on the skill).

### 6. Checks that must pass before any output, and banned words where the output is text for people

Met when:

- There is a list of checks that the output must pass before it is shown.
- Where the output is text for people to read in the name of the user or of their company, such as an email, a post, a page or a document, there is a list of the words and phrases that must not appear. It stands in a reference file of the skill. A skill whose output is not such text, such as a summary of call transcripts for the user's own reading, needs no list.

One list of questions can serve this point and point 9: it meets this point as the list of checks, and point 9 when the procedure has Claude answer it about the draft before showing it.

Stronger when:

- Each check can be answered with yes or no by looking at the output and the material it was made from. A check that predicts how readers will react, such as "would start a discussion", belongs in the success sentence or in the tests.
- Each check names the failure it prevents, as seen in earlier outputs or tests.
- Where the output can contain names, figures, quotes, dates or claims about the user's company, its products, customers, competitors or market, one check confirms that each of them comes from what the user gave or from a source that the output names.
- A skill that writes text for people takes the user's own style guide as an optional input, and says that the guide wins where it and the skill's list differ.

### 7. A definition of the output: format, length, what is included and what is not

Met when:

- The format is stated, such as plain text for a LinkedIn post or one page with named headings for a battle card.
- The length is stated as a range or as a maximum.
- It says what the output includes and what it leaves out.

Stronger when:

- The parts of the output are listed in order, each with what goes in it.
- Each part says what to write when there is not enough material for it, as a gap in square brackets such as [not enough in the material for this part], so that no part is filled with guesses.
- When the output goes into another skill of the same set, or into another system, its parts stay the same every time, because the next step relies on them.
- Where there are several lengths, such as one for a short form and one for a long form, together they cover every case, and the output definition says which applies when.
- The language of the output is stated.

### 8. Examples of good output and of output to avoid

Met when:

- There are examples of good output and examples of output to avoid. They are files in the skill's folder, and the instructions name them, one by one or as a named set such as "the example battle cards". A short phrase that illustrates a rule, such as a banned sentence pattern, may stay inside the rule, but it does not count as an example of output to avoid.
- The author supplied or approved each example of good output: it is the author's own work, or a draft from a test run that the author read and approved. An example that nobody but the Builder has read does not meet this.

Stronger when:

- Each example of output to avoid comes as a pair: the wrong version and the corrected version, differing in one thing only.
- Every example follows the rules of the same skill. Examples convey the style and the level of detail more clearly than a description does (Skill authoring best practices, Examples pattern), so an example that breaks a rule teaches the breach.
- A sample of the input is among the files.

### 9. A self-check that runs before delivery

Met when:

- Before showing its output, Claude answers a short list of questions or tick boxes about its own draft, each with yes or no, and rewrites whatever fails. A general instruction such as "review your work" does not meet this.

Stronger when:

- Each question can be answered from the draft and the material it was made from.
- The questions cover the checks before output, the definition of the output and, where it applies, the rule that nothing is invented.
- For output that goes to customers, the public or a sales team, the procedure has a separate checking step: a draft, a check of the draft, and then the final version.

### 10. Three to five tests, each with the properties a good answer must have

Met when:

- There are between three and five tests. Each test is a request written as a user would ask it, with the material that goes with it.
- Each test lists the properties a good answer must have, and each property can be judged yes or no from the answer and the material given with the test. A property that is only a quality word, such as "relevant" or "well written", does not count: a pass on a property like that proves nothing.
- The tests name the model or models they ran on. What works on one model may need more detail on another (Skill authoring best practices, Test with all models you plan to use).

Stronger when:

- The material of the tests is realistic: the author's own, with every real name replaced, in the length and the state in which a user would have it.
- At least one test is a normal request, and at least one is a request where something is wrong: a missing input, thin material, or two inputs that disagree.
- Each test has at least one property that Claude without the skill would miss. A property that is met with the skill and without it shows nothing about the skill (Evaluating skill output quality, Analyzing patterns).
- Beside the three to five tests, there is a list of requests that should make Claude load the skill and of near misses that should not: requests that share words with the skill and need something else. Anthropic suggests about 20, half of each kind (Optimizing skill descriptions, Designing trigger eval queries). Each was tried in a new conversation, and the list records which loaded the skill.

### 11. A skill card, kept beside the skill

Met when:

- A skill card, the file `README.md` beside the skill's folder, says what the skill does and for whom.
- The skill card gives the version, as a whole number, and one line for each version with the date, what changed and why. Versions are numbered 1, 2, 3 and so on, and every change that reaches users raises the number by one.
- The skill card names the model the tests ran on.
- The skill card lists what a user needs to run the skill: the material to have ready, and each setting or tool it relies on, such as code execution switched on, a connector or a web search.
- The skill card says how to install the skill and how to ask for it, in the Claude app and in Claude Code.
- The skill card says what the skill is not for. For a skill of a set, it names the other skills of the set and the job of each.
- The skill file holds none of these details. Claude reads all of the skill file every time the skill loads (Create custom skills, Add resources), and these details change nothing Claude does.

Stronger when:

- Each line of a version names the case that caused the change, such as a draft that used a figure found nowhere in the user's material.
- The skill card gives two to five requests, in a user's words, that load the skill.

### 12. The form Anthropic sets for the folder and the skill file

Met when:

- The skill file is named `SKILL.md`, stands at the top of the skill's folder, and is the only file of that name in the folder. The Claude app and the API accept exactly one per skill (Anthropic's skill-creator, `scripts/quick_validate.py`).
- The skill file starts with a header between two lines of three hyphens, holding `name` and `description`, and no field other than `name`, `description`, `license`, `allowed-tools`, `metadata` and `compatibility`. Outside Claude Code, only these fields are allowed (Skills in Claude Code, frontmatter reference; Agent Skills specification).
- The name has at most 64 characters, uses only lowercase letters, numbers and single hyphens, with no hyphen at either end, matches the folder's name, and holds neither "anthropic" nor "claude" (Agent Skills overview, Skill structure; Agent Skills specification).
- The description is not empty, holds no angle brackets, and has fewer than 200 characters. Anthropic gives two limits: 1,024 characters in its overview, its guide and the specification, and 200 characters in its help-centre article "How to create custom skills". The standard uses 200, because a description under 200 characters meets every Anthropic page.
- The skill file is under 500 lines and under about 5,000 tokens, Anthropic's two limits for it (Skill authoring best practices, Token budgets; Agent Skills overview, How Skills work). A token is roughly three quarters of a word, so the check takes 3,750 words as the limit.
- The skill file has at most 2,000 words, or the brief gives the reason it needs more. 2,000 words is the standard's target for an ordinary skill: Anthropic's figures are upper limits, and once Claude loads the skill file, every part of it competes with the conversation for Claude's attention (Skill authoring best practices, Concise is key).
- Each reference file is named in the skill file, with when to read it, such as "read `examples.md` before the first draft". No reference file sends Claude on to a file that the skill file does not name: Claude may read only part of a file that another reference file points to (Skill authoring best practices, Avoid deeply nested references).
- A reference file longer than 100 lines starts with a table of contents (Skill authoring best practices, Structure longer reference files with a table of contents).

Stronger when:

- The description is a sentence on what the skill does, in the third person, then "Use when" and the situations, including requests that do not name the subject (Skill authoring best practices, Writing effective descriptions; Optimizing skill descriptions, Writing effective descriptions).

### 13. A lean skill file: every line earns its place

Met when:

- Every line in the skill file earns its place: Claude would do the job wrong without it. A line fails this when it explains what Claude already knows, such as what a battle card is; repeats what the skill file says elsewhere; or tells Claude to do what it does anyway, as a run without the skill shows (Skill authoring best practices, Concise is key; Best practices for skill creators, Add what the agent lacks, omit what it knows). What the other points ask for earns its place, written as briefly as its conditions allow.
- Lists, such as banned words, patterns to avoid and language rules, examples, rare cases, and checks that are not needed on every run, are in reference files, each named in the skill file with when to read it. What Claude needs on every run stays in the skill file: the steps, the core rules, the checks made on every output, and short output templates (Create custom skills, Add resources; Best practices for skill creators, Structure large skills with progressive disclosure).
- The skill file and its reference files hold no history: nothing on who decided something or when; nothing on what an earlier version said, why something was changed or what caused a change; nothing on how a piece was made. History goes in the skill card. What stays is what changes what Claude does: the reason a rule holds, which tells Claude how to apply it; the header of a reference file with its version, date and sources listed once; a source that the output shows the user; and a date that is part of a fact.
- The skill file and its reference files name no real company, product, customer or person, and hold no figure or claim of one. Examples use made-up names. Three kinds of name may stand: Claude and Anthropic; a tool or a system that the skill works in or through, such as the system behind a connector; and the author of a method the skill follows, such as the writer of a positioning framework, as its source.

Stronger when:

- The most important instructions stand near the top of the skill file. After a long conversation is summarised, Claude Code keeps only the first 5,000 tokens of each skill (Skills in Claude Code, on compaction).
- Where a part offers several ways to do something, it gives one default, with when to take another (Skill authoring best practices, Avoid offering too many options).

## Four rules

A skill carries the rules that fit what it does: rule 1 if it posts, sends, saves or changes anything outside the conversation, rule 2 if it works with documents the user gives it, rule 3 if its output can contain names, figures, quotes, dates or claims about the user's company, its products, customers, competitors or market, and rule 4 if it revises a draft with the user.

A skill carries each rule that applies word for word, in its skill file, before its other rules and in the order given here. The rules that apply rank above every other rule of the skill. A rule is met when it stands in the skill file word for word. Whether Claude follows it is judged through the tests.

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

## How a check is made

The author gives the Grader the skill: its folder or its packaged file, with its tests, its skill card and its brief where they exist. The Grader:

1. Runs the check script, `check_and_package.py`, on the skill's folder, and judges the conditions of point 12 from its result. Where code cannot be run, it makes the same checks by reading and counting, and says so.
2. Judges whether the skill does one job, and names each separate job when it holds several.
3. Judges each of the thirteen points and each rule that applies as met or not met. For each, it quotes the text it judged. For each point or rule not met, it names the condition that fails.
4. Names any two rules that contradict each other, and any example that breaks a rule of the same skill.
5. Runs each test and judges each property as met or not met. A property that could not be checked, for example because a file was missing, counts as not met, with the reason.
6. Names any test property that is too weak to prove anything, because any answer would meet it.
7. Returns the fixes in this order: the split into a set, when the skill holds several jobs; the points not met; the rules not met; the tests not passed; the contradictions and the examples that break a rule; the weak test properties; and the improvements from the "Stronger when" lists.

A prompt that is not yet a skill is judged on the same points. The form of a skill, point 12, is then not met, and the Builder gives the prompt that form.

**The Grader's own run.** The Grader runs each test in its own conversation, after it has read the skill. That run shows whether the skill can do the job, but it is not independent.

**The comparison.** Whether a skill does better than Claude without it shows only in runs that each start in a conversation of their own, because what is left in a conversation from writing or reading the skill hides the gaps in its instructions (Skills in Claude Code, on evaluating a skill; Evaluating skill output quality, Spawning runs).

- In Claude Code, the Grader runs each test twice with the skill and twice without it, each run in a session of its own. A session with the skill gets the skill's folder and the instruction to follow its skill file. A session without it gets the material and the request, and nothing else. Two runs without it, not one, show whether a property that the skill seems to win is only the spread between two answers. Each answer is judged in a session of its own that is not told which run it reads.
- In the Claude app, which cannot open separate sessions, the author runs each test once in a new chat with the skill switched on, and once in a new chat with the skill switched off, and brings both answers to the Grader. The Grader judges each property of each answer.
- A property that is met in every run, with the skill and without it, shows nothing about the skill. The report flags it, and the author replaces it (Evaluating skill output quality, Analyzing patterns).

**The three results.** A check ends in one of three results, and the report says how the comparison was made.

- "Not ready." A point or a rule that applies is not met, a test did not pass, or the comparison was run and the skill does not beat the runs without it. A skill that does not beat them adds nothing that Claude lacks (Best practices for skill creators, Add what the agent lacks, omit what it knows): the author changes it or its tests, or drops it.
- "Ready, comparison not run." Every point and every rule that applies is met, and every test passed in the Grader's own run. The runs in conversations of their own have not been made.
- "Meets the standard." Every point and every rule that applies is met, every test passes in each run with the skill, and the skill beats the runs without it: every property is met in every run with it, and at least one property is not met in a run without it.

Fixing and checking repeat until the skill meets the standard. A skill is checked again whenever it changes.
