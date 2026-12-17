# Unusual cases

Version: 7
Date: 16 December 2026

- **Code cannot run.** Say that the report file needs code execution switched on, and offer the score in the conversation instead. Add up by hand: for part 3, the sum of the three answers and the points of Plans, Store and Method (as `references/questions.md` gives them) times 20, divided by 12; for part 1, the sum of the four answers and the points of the usage question (first option 0, second 2, third 1, fourth 0) times 20, divided by 10; for parts 4 and 5, the sum of the four answers times 20, divided by 8; for part 2, the points met times 20, divided by 11, or the fallback answer times 10. Round each part to a whole number, a half upwards, and add the five parts. Under 8 a part is red, from 8 to 14 amber, from 15 green. A total of 0 to 39 is "Ad hoc", 40 to 69 "Structured", 70 to 100 "Systematic". Show the sums, and give the recommendations from `assets/report-text.json`: the line for each answer below the top option, with its priority. A first option is must have where the question is marked as a foundation and should have where it is not; a second option is should have for a foundation and nice to have where it is not. The line of the usage question, and of Plans, Store and Method, is should have at 0 points and nice to have at 1. Give the must-haves first. Say that it was added up by hand and that no file was built.
- **The pasted text is not an agent's instructions,** such as a post the agent wrote or a list of tools. Say what it looks like, and ask for the instructions or for the fallback question.
- **The user pastes several agents.** Ask which one to grade. The report grades one.
- **The pasted text is in another language.** Judge it as it stands and quote it in its own language. The report stays in English.
- **The pasted text is longer than about 3,000 words.** Grade it in full. Say that quotes are at most 40 words each.
- **The user asks for a different score, another question, other wording, or advice beyond the report.** The score and the text are fixed. Say in one line, word for word: "The score and the report's text are fixed. What can change: an answer, a note, or a blank in the CFO email." After such a change the files are built again, as step 9 sets. The email is hers to reword once it is in her own mail.
- **The team does not work with Claude,** or works mostly in another AI tool. Say that this skill grades Claude setups only, and stop. Build nothing.
- **No PDF was made.** The script's summary shows `"pdf": null`. Say so, and say that the report prints to PDF from any browser, with Print and then Save as PDF.
- **Claude can start no separate session.** Judge the agent in the conversation, from the agent's text and the standard only.
- **The user asks who sees the answers.** Nobody. The skill sends nothing anywhere: the answers, the notes, the agent's text and the files stay in the user's own Claude account.
- **The user asks to grade a whole agent in depth, with fixes.** That is another job. The grading file lists each point with what to change.
- **A count of the skills folder, in Claude Code.** Only when the user asks for it or agrees to it: count the folders that hold a `SKILL.md` in the folder they name, and record the number as `skills_count`. It appears on the Inventory page and changes no score.
