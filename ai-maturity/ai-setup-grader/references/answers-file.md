# The answers file

Version: 6
Date: 7 December 2026

The form of `answers.json`, which `scripts/build_report.py` reads. Scored answers are 0, 1 or 2: the first, second or third option.

```json
{
  "first_name": "<as the user gave it>",
  "company": "<as the user gave it>",
  "job_title": "<as the user gave it>",
  "date": "<today, YYYY-MM-DD>",
  "answers": {"1a": 0, "1b": 0, "1c": 0, "1d": 0, "3a": 0, "3b": 0, "3c": 0,
              "4a": 0, "4b": 0, "4c": 0, "4d": 0, "5a": 0, "5b": 0, "5c": 0, "5d": 0},
  "usage_fit": 0,
  "claude_setup": {"plans": ["pro", "team"], "where": 0, "store": 0, "method": 2, "method_name": "<as she named it>"},
  "notes": {"1c": "<her note, word for word>"},
  "quality": {
    "mode": "agent",
    "agent_name": "<what the user calls the agent, or left out>",
    "agent_text_file": "agent.txt",
    "points": [
      {"point": 1, "met": true, "quote": "<copied from the agent's text>", "reason": "<at most 40 words>"},
      {"point": 2, "met": false, "quote": "", "reason": "<at most 40 words>"}
    ]
  },
  "email_fills": {"cfo": "<as she gave it>"},
  "skills_count": 12
}
```

- `usage_fit` is 0 to 3, the first to the fourth option. The script gives it its points.
- `claude_setup.plans` holds one or more of `free`, `pro`, `max`, `team`, `enterprise`, `unknown`. `where`, `store` and `method` are 0, 1 or 2. `method_name` is left out unless she named a method.
- `notes` is left out when she gave none. Its keys are a question's number, or `usage_fit`, `plans`, `where`, `store`, `method`, `fallback`, or `quality` for a note on her agent.
- `quality.points` holds all eleven points, 1 to 11.
- `agent_text_file` is the pasted text saved unchanged, next to the answers file.
- Without an agent, `quality` is `{"mode": "fallback", "answer": 0}`.
- `email_fills` is left out unless she gave a fact for a blank of the CFO email. Its keys are `cfo`, `amount`, `meeting_date`, `spend`, `business_goal`, `pipeline_goal`, each written as it should read in the sentence.
- `skills_count` is left out unless the user asked for a count of a skills folder.

The script writes the report where `--out` says, and next to it `cfo-email.html`, `agent-grading.html` when an agent was pasted, and the report's PDF. Its summary lists each file it wrote. `"pdf": null` means the machine could make no PDF.
