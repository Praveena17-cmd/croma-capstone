# AI note audit

Result: 8 claims checked, 6 FAIL and 2 PASS.

| # | Claim | PASS or FAIL | Value used | Problem |
|---|---|---|---|---|
| 1 | Of 175,400 rows received, 141,200 were kept and 33,300 were rejected. | FAIL | 174,175 rows received, 138,066 rows kept, 36,109 rows rejected | All three numbers are wrong. The note's kept and rejected rows also add up to 174,500, not 175,400. |
| 2 | The app earned INR 9.7 crore in net revenue over the six weeks. | FAIL | App net INR 971,464,975, about INR 97.15 crore | The note is about 10 times too small. |
| 3 | The app's 20 percent discounts drove its higher revenue. | FAIL | App discount rate 11.9 percent | The rate is not 20 percent. The data also cannot prove that discounts caused the higher revenue. Per active week, the app earns less than web (INR 161,910,829 against INR 186,827,141). |
| 4 | Per active week, the website earned more net revenue than the app. | PASS | Web INR 186,827,141 per active week, app INR 161,910,829 per active week | None. |
| 5 | The app is our biggest channel, so its orders are the most valuable. | FAIL | App total net INR 971,464,975, app net per active week INR 161,910,829, app net per order INR 19,623 | The app has the highest total net revenue, but it is the lowest in net per active week and in net per order. So its orders are not the most valuable. |
| 6 | Marketplace net revenue fell by half from week 4. | FAIL | Marketplace weeks 4 to 6: 0 rows kept (out/reconciliation.csv) | All rows in these weeks were rejected for HEADER_MISMATCH, so the data cannot show that revenue fell by half. |
| 7 | The app's discount rate is 7 percent higher than the website's. | FAIL | App 11.9 percent, web 4.9 percent | The gap is 7 percentage points. In percent terms, the app's rate is about 143 percent higher. |
| 8 | Every row received is accounted for: for each source, kept plus rejected equals received. | PASS | Web 48,982 + 1,544 = 50,526 rows; app 69,261 + 11,929 = 81,190 rows; marketplace 19,823 + 22,636 = 42,459 rows | None. |
