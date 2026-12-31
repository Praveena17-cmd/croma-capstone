Tool: Claude Code (desktop app), model Claude Opus 5.6

Stage: All three stages (Clean and reconcile, Find the answer, Make the call)

Used for: Step-by-step guidance on the capstone. Claude provided much of the code. I added it step by step, ran it, checked the results, and asked questions until I understood it. Claude also checked my files and helped with wording.

My key prompts:
1. "i dont know the answer please explain in detail and check it"
2. "Sheet 1 didn't answer the question that which channel give the budget to first and why."
3. "Is everything correct until now? That is A to F. Is any changes needed? And check all my code and answers on every folders and also on the file."

What you gave:
1. Claude explained why web, app and marketplace each need their own date format, and checked pipeline.py.
2. Claude explained that Sheet 1 shows whether the data can be trusted, and that the budget answer belongs in Sheet 3.
3. Claude reran the project from a fresh copy, compared the results, and listed what was left to fix.

Corrections:
- Claude built the whole project at first instead of guiding me. I asked Claude to undo it, and then I did the work myself, step by step.
- Claude wrote "step 37", meaning the guide, and I read it as line 37 of DASHBOARD.md, so a table line was replaced. Claude first said the edit was correct, then found it was wrong. I put the line back and told Claude its instruction had caused it.
- Claude left out one of my dashboard sentences without telling me. I asked if my answers had been changed, and Claude then listed every change.