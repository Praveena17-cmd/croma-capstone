# Decisions

## Verdicts

| Team | Claim | Verdict | Deciding number |
|---|---|---|---|
| Marketing | App is the biggest channel | Rejected | Net per active week: web INR 186,827,141, app INR 161,910,829, marketplace INR 174,684,233 |
| Merchandising | App orders are worth the most | Rejected | Net per order: web INR 26,591, app INR 19,623, marketplace INR 37,156 |
| Finance | Marketplace revenue fell after week 3 | Cannot tell | Marketplace rows kept: 19,823 rows in weeks 1 to 3, and 0 rows in weeks 4 to 6, because the header changed and all 22,134 rows were rejected |

## Why the sources rank differently

- **Total net:** The app ranks first with INR 971,464,975, followed by web with INR 934,135,705. However, the app has 6 active weeks while web has only 5, because its week 4 file was empty.
- **Net per active week:** Web ranks first with INR 186,827,141, compared with INR 161,910,829 for the app. Dividing by active weeks makes the comparison fair, since the channels have different amounts of data.
- **Net per order:** Marketplace ranks first with INR 37,156, while the app ranks last with INR 19,623. The app has the most orders (49,506), but each order brings in the least net revenue on average.
- **Marketplace total:** Marketplace ranks last with INR 524,052,699. This total is incomplete, as it covers only 3 active weeks and 14,104 orders. Its week 4 to 6 files were rejected.

## Assumptions and decisions

- **Marketplace weeks 4 to 6:** I will ask the marketplace team to restore the disc_inr header and resend the 3 files. Rejected: renaming promo_inr to disc_inr ourselves, because we cannot confirm that both columns mean the same thing. Renaming would have added 21,576 rows and INR 582,894,923.
- **What if we accept the rejected marketplace files?** If the renamed column were accepted, marketplace would earn (INR 524,052,699 + INR 582,894,923) / 6 weeks = INR 184,491,270 per active week, about INR 18.45 crore. This is still below web's INR 186,827,141. So web still gets the first call on the budget. This is only a test, because the marketplace team has not confirmed that both columns mean the same thing.
- **Budget:** Web should get the first call, because it has the highest net revenue per active week (INR 186,827,141). Rejected: the app, because it earns INR 24,916,312 less than web per active week, and its higher total comes from having one more week of data. Also rejected: marketplace, because it earns INR 174,684,233 per active week, which is below web, and only 3 of its 6 weeks are usable.
- **Empty web week 4:** I will ask the web team to export this file again. Until then, it is recorded as 0 rows and is not counted as an active week. Rejected: copying the week 3 revenue (INR 193,541,088), because it would not represent actual week 4 sales.
- **Blank cities:** I labelled these as Unknown and kept the sales, because a sale is still valid when its city is missing. Rejected: deleting them, because we would lose 651 rows and INR 12,304,187 of revenue.
- **Week numbers:** I take the week number from the file name. Rejected: a fixed list of weeks 1 to 6, because the code would miss a new week 7 file.
- **Dashboard:** I will use 4 sheets: row counts, reject reasons, channels and weekly net. Rejected: a product category sheet. Laptops lead with INR 659,439,222, but Meera has to choose a channel, not a product category. For the main KPI, I chose net per active week. Rejected: total net (app INR 971,464,975), because the app has 6 active weeks and web has only 5.