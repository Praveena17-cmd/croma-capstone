# Decisions

## Verdicts

| Team | Claim | Verdict | Deciding number |
|---|---|---|---|
| Marketing | App is the biggest channel | Rejected | Net per active week: web INR 186,827,141, app INR 161,910,829, marketplace INR 174,684,233 |
| Merchandising | App orders are worth the most | Rejected | Net per order: web INR 26,591, app INR 19,623, marketplace INR 37,156 |
| Finance | Marketplace revenue fell after week 3 | Cannot tell | Marketplace rows kept: 19,823 rows in weeks 1 to 3, and 0 rows in weeks 4 to 6 |

## Why the sources rank differently

- **Total net:** the app is first with INR 971,464,975, and web is second with INR 934,135,705. The app has 6 active weeks, but web has only 5 because its week 4 file was empty.
- **Net per active week:** web is first with INR 186,827,141. When we divide by active weeks, web earns more in each week than the app (INR 161,910,829).
- **Net per order:** marketplace is first with INR 37,156. The app is last with INR 19,623. It has the most orders (49,506 orders), but each order brings in less money on average.
- **Marketplace total:** marketplace is last with INR 524,052,699. It has only 3 active weeks and 14,104 orders, because its week 4 to 6 files were rejected.

## Assumptions and decisions

- **Marketplace weeks 4 to 6:** I will ask the marketplace team to put back the disc_inr header and send the 3 files again. Rejected: changing promo_inr to disc_inr ourselves, because we are not sure that both mean the same thing. It would add 21,576 rows and INR 582,894,923.
- **Budget:** Web should get the first call, because it earns the most in each active week (INR 186,827,141). Rejected: app, because it earns INR 24,916,312 less than web per active week. The app has a bigger total only because it has 6 weeks of data and web has 5. Also rejected: marketplace, because it earns INR 174,684,233 per active week, which is less than web, and we can see only 3 of its 6 weeks.
- **Empty web week 4:** I will ask the web team to export this file again. Until then, I will count it as 0 rows. Rejected: copying the week 3 revenue (INR 193,541,088), because that money would not be real week 4 sales.
- **Blank cities:** I named them Unknown and kept the sales, because the sale is real even if the city is missing. Rejected: deleting them, because we would lose 651 rows and INR 12,304,187.
- **Week numbers:** I take the week number from the file name. Rejected: a fixed list of weeks 1 to 6, because the code would miss a new week 7 file.
- **Dashboard:** I will use 4 sheets: row counts, reject reasons, channels and weekly net. Rejected: a product category sheet, even though Laptops are the highest with INR 659,439,222, because Meera has to choose a channel, not a product category.