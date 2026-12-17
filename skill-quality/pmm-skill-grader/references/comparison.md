# The comparison

Version: 1
Date: 17 November 2026

The quality standard asks that a skill does better than Claude without it. The comparison shows whether it does: each test runs with the skill and without it, and each run starts in a conversation of its own, so that no run sees another and nothing is left over from reading the skill.

A comparison is worth making once every point and every rule that applies is met and every test passed in the Grader's own run. Before that, the fixes come first. Make it earlier only when the author asks for it.

## In Claude Code

1. **Say how many runs there are, then run each test four times, each run in a session of its own,** such as a subagent, or `claude -p`, which is Claude Code without a chat window:
   - twice with the skill: the session gets the path of the skill's folder and the instruction to read its skill file and follow it, then the test's material, then the request;
   - twice without it: the session gets the material and the request, and nothing else.

   Each session gets only what a user would give. Run every session on the model that the tests name, record the model with each run, and keep each answer in a file of its own.
2. **Judge each run in a session of its own.** The judging session gets the material, the request, the properties and the answer, and is not told which run it reads. It judges each property as met or not met, with a quote from the answer.
3. **Put the verdicts side by side.** A property met in every run, with the skill and without it, shows nothing about the skill: list it among the weak test properties, with a property that Claude without the skill would miss as a suggestion.
4. **Decide.** The skill beats the runs without it when every property is met in both runs with it, and at least one property is not met in a run without it.
5. **Write the report's parts 6, 7 and 10, and the result.** In part 6, each property has a verdict for each run. Before the answers and the report are saved anywhere, show the list of files and where they go, and wait for approval.

## In the Claude app

The app cannot open separate sessions, so the author makes the runs. A session in Claude Code that has no way to start another is treated the same way.

1. **Give the steps** of part 10 of the report form, with the request of each test word for word and the material to attach. Say what the author brings back: for each test, one answer with the skill and one without.
2. **When the author pastes the answers,** judge each property of each answer as met or not met, with a quote. The report says: "one run with the skill and one without, made by the author in new chats".
3. **Decide** as in Claude Code, with one run each way in place of two.
4. **If the author brings only the answers with the skill,** judge them, and keep the result "Ready, comparison not run.".
5. **If an answer said to be with the skill does not follow the skill's output,** say so, and ask the author to check that the skill was switched on and to begin the request with "Use the <name> skill to". Do not judge that answer.

## Grading twice

When a report will guide the rebuild of a long skill, or when the Grader itself is checked, the same material is graded twice in Claude Code, in sessions that do not see each other. `scripts/compare_reports.py` lists every point, condition and rule on which the two reports differ. A difference is settled by reading the standard and the judging guide again, and the report keeps the reading they support.
