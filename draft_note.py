# draft_note.py - builds a CRAFT prompt from results.json and gets an AI draft note.
# Run pipeline.py first. Then run:  python draft_note.py

import json
import os

API_URL = "https://api.example.com/v1/chat/completions"   # placeholder URL
MODEL = "example-model"                                    # placeholder model name

# ---------- Step 1: read our own numbers ----------
with open("results.json", encoding="utf-8") as f:
    results = json.load(f)

rows = results["rows"]
web = results["by_source"]["web"]
app = results["by_source"]["app"]
mkt = results["by_source"]["mkt"]

# ---------- Step 2: build the prompt with all five CRAFT parts ----------
context = (
    "CONTEXT: Croma sells electronics in India through web, app and marketplace (mkt). "
    "Six weeks of sales feeds were cleaned. "
    f"Rows received: {rows['received']} rows, kept: {rows['kept']} rows, rejected: {rows['rejected']} rows. "
    f"Net revenue: web INR {web['net_revenue_inr']}, app INR {app['net_revenue_inr']}, mkt INR {mkt['net_revenue_inr']}. "
    f"Net per order: web INR {web['net_per_order_inr']}, app INR {app['net_per_order_inr']}, mkt INR {mkt['net_per_order_inr']}. "
    f"Net per active week: web INR {web['net_per_active_week_inr']}, app INR {app['net_per_active_week_inr']}, mkt INR {mkt['net_per_active_week_inr']}. "
    f"Active weeks: web {web['active_weeks']} weeks, app {app['active_weeks']} weeks, mkt {mkt['active_weeks']} weeks. "
    f"Discount rate: web {web['discount_rate_pct']} percent, app {app['discount_rate_pct']} percent, mkt {mkt['discount_rate_pct']} percent. "
    "The web file for week 4 was empty. The mkt files for weeks 4 to 6 had a changed header and were rejected."
)
role = "ROLE: You are a data analyst writing for Meera Iyer, Head of Omnichannel Finance."
action = "ACTION: Write a short sales note that compares the three channels using only the numbers above."
format_part = (
    "FORMAT: Exactly 8 numbered claims, one sentence each, then one line starting 'Recommendation:'. "
    "Every number must carry its unit (INR, rows, orders, weeks or percent). Under 200 words."
)
tone = (
    "TONE: Neutral and factual. Do not use causal words such as because, drove, caused, due to, so or led to. "
    "Do not use any number that is not given above. If the numbers cannot show something, say so."
)

prompt = "\n\n".join([context, role, action, format_part, tone])

os.makedirs("ai", exist_ok=True)
with open(os.path.join("ai", "prompt.txt"), "w", encoding="utf-8") as f:
    f.write(prompt)
print("Saved ai/prompt.txt")

# ---------- Step 3: build the request (same in both modes) ----------
api_key = os.environ.get("LLM_API_KEY", "PLACEHOLDER_KEY")    # never write a real key in code
headers = {"Authorization": "Bearer " + api_key, "Content-Type": "application/json"}
body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}]}

# ---------- Step 4: send it (real) or read the saved reply (fake) ----------
mode = os.environ.get("LLM_MODE", "fake")
if mode == "real":
    import requests          # only needed in real mode
    response = requests.post(API_URL, headers=headers, json=body)
    reply = response.json()
else:
    with open(os.path.join("data", "fake_reply.json"), encoding="utf-8") as f:
        reply = json.load(f)

# Same path for both modes: choices -> item 0 -> message -> content
note = reply["choices"][0]["message"]["content"]

with open(os.path.join("ai", "note_draft.txt"), "w", encoding="utf-8") as f:
    f.write(note)
print("Saved ai/note_draft.txt (mode: " + mode + ")")
print()
print(note)