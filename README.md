# Croma weekly sales feeds - capstone

This project cleans six weeks of web, app and marketplace sales files into one table, accounts for every row, and tests three team claims.

## How to run

1. Unzip the Croma data into a `data/` folder in the main project folder. Do not change the files.
2. Install the libraries:

```
pip install -r requirements.txt
```

3. Run everything:

```
python pipeline.py; python draft_note.py
```

Run this in PowerShell, from the main project folder.

## What you get

- `out/`: clean_sales.csv, rejection_report.csv and reconciliation.csv
- `results.json`: all figures and the three verdicts
- `ai/`: prompt.txt and note_draft.txt, made by the script, and note_audit.md, the check of the note's 8 claims

## What to read

- `MEMO.md`: the recommendation to Meera Iyer
- `DECISIONS.md`: the verdicts and the choices made
- `DASHBOARD.md`: the dashboard plan
- `FRAMING.md`: the question and what each number means
- `AI_LOG.md`: how AI tools were used