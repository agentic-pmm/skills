# Running the tests once

Version: 1
Date: 17 November 2026
Sources: the pages of Anthropic named in the text, read 17 November 2026

How the Builder runs the tests of what it built, once, before it delivers. The run shows early whether the skill does better than Claude without it. The Grader's comparison comes later, with two runs each way.

## Where Claude can start separate sessions

This is Claude Code, with a subagent or with `claude -p`, which is Claude Code without a chat window. For each test, two runs, each in a session of its own. Each run starts clean, because what is left in a conversation from writing the skill hides the gaps in its instructions (Skills in Claude Code, on evaluating a skill; Evaluating skill output quality, Spawning runs).

- **With the skill:** the session gets the path of the skill's folder and the instruction to read its skill file and follow it, then the test's material, then the request.
- **Without the skill:** the session gets the material and the request, and nothing else.

Note the model each run used. Then judge each property of each run as met or not met, quoting the answer or saying what it lacks. The Builder judges its own work here, so a close call counts as not met.

Before the first run, tell the author in one line how many runs there are, and wait for a yes.

## Where it cannot

This is the Claude app, and any session that has no way to start another. Run each test once in this conversation, following only the new skill file and its files, and judge each property. Say in the summary that the runs without the skill wait for the Grader's comparison, which the author makes in new chats.

## What to do with the result

- A property not met with the skill: fix the skill if the fix is only wording. Otherwise list it among the open items.
- A fix addresses the kind of input that failed, never the test's own material. Before the fix, write that kind in one sentence that names no part of the test's material. The fix must serve a request of that kind that is not among the tests. A line that names a company, an event or a figure found only in the test's material is never a fix: it passes that test and helps no real request.
- After any fix, every test runs again with the skill, not only the one that failed, because a fix for one test can break another. In the Claude app, they run again in the same conversation.
- Where the skill has no example of a good result yet, show the author the answer to the normal test and ask whether it can serve as the example, as it stands or corrected. An answer the author approves becomes the example file. Until then the gap stays on the list of open items.
- A property met with and without the skill shows nothing about the skill. Say so, and suggest to the author a property that Claude without the skill would miss.
- A test where every property is met without the skill: the skill may add nothing for that request (Best practices for skill creators, Add what the agent lacks, omit what it knows). Tell the author before the Grader's check.

Where code can run, test each check script the skill carries, as `output-forms.md` says under "A check script", and give its two results with the tests.

Write the results under "The Builder's run" in the tests file, in the form of `output-forms.md`, and give them in the summary at delivery.
