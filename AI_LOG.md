# AI log

## Tools
- Claude Code: I used it as a tutor throughout the project. It planned the steps with me, provided much of the Python and SQL code, and explained the logic behind each part. I ran the code and checked the results. It also helped me cross-check my figures and draft the wording of my notes and memo.

## Chat logs

I used a coding agent. The full session is in ai_logs/logs.md, and the summary is in ai_logs/prompts.md.

## One catch

- What the AI got wrong: The AI note said the app earned INR 9.7 crore, but the real figure was INR 97.15 crore, about 10 times more.
- How I found it: I compared the note with results.json.
- What I changed: I marked claim 2 as FAIL in ai/note_audit.md, and my memo uses the verified figure, INR 97.15 crore.