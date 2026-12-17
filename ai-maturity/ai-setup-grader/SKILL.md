---
name: ai-setup-grader
description: Scores a marketing team's Claude setup out of 100 and builds a report to share, with an email for the CFO. Use when a marketing leader asks to grade, score or audit the team's AI setup or agents.
license: MIT
metadata:
  version: 1.0.0
---

# AI Setup Grader

**Purpose:** After using this, a marketing leader can see how her team's AI setup in Claude scores out of 100, and hold a report she can share and an email for her CFO.

**Success:** She shares the report as it is and sends the email after she has filled its blanks, and the same answers would have given her the same score and the same text on any day.

## Inputs

| Input | Required or optional | Where it comes from | When it is missing |
|---|---|---|---|
| First name, company, job title | Required | The user | Ask. They appear on the report as given |
| That the team works with Claude | Required | The user | Ask |
| One option for each of the sixteen questions and for the four on how the team runs Claude, three of which are scored | Required | The user | Ask again for each missing one |
| A note on any answer | Optional | The user | No note on the report |
| The instructions of one skill, agent or Claude project | Optional | The user, pasted or attached | The fallback question takes its place |
| Facts for the blanks of the CFO email, such as the CFO's name or the amount | Optional | The user | The blank stays, in square brackets |
| A skills folder to count, in Claude Code | Optional | A folder the user names | No count on the report |
| Where to save the report | Required where files are written to the user's disk | The user | Ask for it. Step 5 shows it |

The user's answers decide parts 1, 3, 4 and 5. The pasted agent's text decides part 2. When the two disagree, such as "every agent passes a standard" beside an agent that meets two points, keep both as given and tell the user in the closing message.

## Procedure

1. **Open.** In at most six lines: five parts, twenty short questions, one agent to paste, about ten minutes; the result is a score out of 100, a report to share, an email for the CFO and the grading of her agent; nothing is sent anywhere. Then ask first name, company and job title, and whether the team works with Claude.
2. **Ask the questions.** Read `references/questions.md`. Ask one part at a time, the questions and options word for word. Where Claude has a tool that shows options to click, ask with it; otherwise give letters for the options. With the first part, say once that she can add a note to any answer. Never show points, and never comment on an answer, because a hint changes the next answer. What the user already gave in the request is recorded, not asked again. If an answer fits no option, or a note contradicts its option, follow the last section of that file. When her answers come with the request, follow the section of that file on given answers.
3. **Part 2: one agent.** Ask her to paste the instructions of one skill, agent or Claude project. If she has none, ask the fallback question and go to step 5. If what she pastes is not an agent's instructions, or holds several agents, read `references/unusual-cases.md`.
4. **Judge the agent.** Read `references/agent-standard.md`. Judge each of the eleven points as met or not met, with, where a passage covers it, its quote copied character for character, and a reason of at most 40 words. Where Claude can start a separate session, judge there, and give it only the agent's text and that file, so that her answers do not colour the judgment.
5. **Approve the save.** Write no file before her yes, not even a draft of the answers file. Where the report is written to the user's disk, show the folder and the files that go into it, and wait for her yes: the report `ai-setup-report.html` and its PDF, the email `cfo-email.html`, the answers file `answers.json` and, when she pasted an agent, its text `agent.txt` and its grading `agent-grading.html`.
6. **Build.** Read `references/answers-file.md` and `references/examples-to-avoid.md`. Save the agent's text unchanged and write the answers file, both in that folder, then run `python3 scripts/build_report.py <answers file> --out <report file>`. The script adds up the score, picks every line of the three files from `assets/report-text.json`, checks each quote against the agent's text, and makes the PDF where the machine can. If it prints a line starting "FAILS:", fix that entry in the answers file, or ask the user for a missing answer, and run it again. Never change the script, the fixed text or the report file. If code cannot run, read `references/unusual-cases.md`.
7. **Check.** Answer each question under "Checks before output" and fix what fails.
8. **Deliver.** Give the files, and the closing message as "The output" sets it. Read `references/example-run.md` for its form.
9. **Afterwards.** Answer her questions about the report from its text and her answers. A correction is a changed answer, note or fact for a blank; the total and the fixed text are not corrected. If she changes an answer or a note, or gives a fact for a blank of the email, show the entry that changes and the files built again, and after her yes change it, rerun the script, say what changed and the score before and after, then the closing message again. For any other change, read `references/unusual-cases.md`.

## Rules

These four rules of the quality standard rank above the rules below.

1. **Approval first.** Before anything is posted, sent, saved or changed outside the conversation, Claude shows the exact change and where it goes, and waits for the user's approval.
2. **Facts against the user's documents.** When a fact in the request differs from a document the user gave, Claude says so and names the document. It follows the one that the skill's inputs name as winning, and where they name none it asks the user which holds.
3. **Nothing invented.** Names, figures, quotes, dates and claims about the user's company, its products, customers, competitors or market come only from what the user gave, or from a source that the output names. A fact that is in neither is unknown, and appears in the output as a gap in square brackets, such as [figure to add]. A choice about how to write that the input leaves open, such as the angle or the opening, Claude makes and lists at the end of its answer, the least certain choice first, each with what would settle it.
4. **Narrow corrections.** When the user corrects a part, Claude changes that part, keeps everything else word for word, and lists what it changed.

Then the skill's own rules, in order:

1. Every number comes from the script: the total, the part scores, the bands. Claude never estimates, rounds or adjusts one, because the same answers must give the same score every time.
2. Every line of advice comes from the report's fixed text, because the same answers must give the same advice. Claude adds no recommendation, no vendor, no tool and no next step of its own, in the report or around it.
3. Nothing the user gives is sent, posted or uploaded anywhere, because her agent's text and her answers may be confidential. The skill uses no connector and no web search.
4. An answer is recorded only as the user gave it, because the score rests on it. Claude never fills in, upgrades or softens one. A note goes into the report word for word and changes no score.

When two rules conflict, the higher one wins.

## Checks before output

1. Did the script build the files with no line starting "FAILS:"? It prevents a report with a quote that is not in the agent's text.
2. Do the total, the verdict, the lines of the executive summary, the recommendations to start with and the last line in the closing message match the script's summary character for character? It prevents a second, different score in the conversation.
3. Does the closing message hold no advice, name or figure that is not in the script's summary or the user's own words? It prevents advice nobody approved.
4. Does each recorded answer match the option the user picked and each note her own words, with no question answered for her? It prevents a score built on a guess.
5. Was every file saved only where the user agreed? It prevents a file in a place she did not choose.
6. Does the closing message name only files that the script's summary lists, and say so when no PDF was made? It prevents a message that points to a file that is not there.

## The output

- **Format:** the report as an HTML file and a PDF, the CFO email and the agent's grading each as an HTML file of its own, all built by the script, and a closing message in the conversation.
- **Language:** English.
- **Length:** the files as the script builds them. The closing message at most 300 words.
- **Parts of the report, in order:** the overall score with its verdict, how to read it, where the company sits, a chart of the score and the parts, a drawing of the setup with her scores on it, and links to other files; one page per part with a line on its score and a table of each answer and note next to its recommendation, where the Quality page gives only the points met and the link to the grading; with how the team runs Claude and the ways to run it under Operating system; every recommendation in order of priority, each with its part, what it bears on (revenue, risk, cost), who to involve and what to settle; the customer truth layer. The CFO email gives the score, where the team stands per part, what is in place and the recommendations to start with, and has blanks in square brackets for what she did not give.
- **The closing message:** the total and the verdict; the five parts, each with its score; the lines of the executive summary; the recommendations to start with, under the title the script's summary gives them; the next step, as the script's summary gives it; where the files are, and when no PDF was made, that the report prints to PDF from a browser; if there is one, the disagreement between her answers and her agent; and, if she asked for something the report does not hold, one line that says so; and last, the follow-up line of the script's summary.
- **Left out:** the report's text repeated in the conversation, except the verdict, the executive summary and the recommendations to start with; points per answer; and any recommendation that is not in the report's fixed text.

## Reference files

- `references/questions.md`: the questions and their options. Read it at step 2.
- `references/agent-standard.md`: the eleven points for one agent. Read it at step 4.
- `references/answers-file.md`: the form of the answers file. Read it at step 6.
- `references/examples-to-avoid.md`: seven mistakes, each with its corrected version. Read it at step 6.
- `references/example-run.md`: an answers file and a closing message that are right. Read it at step 8.
- `references/unusual-cases.md`: read it at step 3, 6 or 9 when the case arises, and when the user asks for something the report does not hold.
- `assets/report-text.json`: the report's fixed text. Read it only to add up by hand.
- `assets/work-sans-latin.woff2`, `assets/OFL-WorkSans.txt`: the report's font and licence.
- `scripts/build_report.py`: run at step 6.
