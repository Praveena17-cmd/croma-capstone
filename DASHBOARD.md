# Dashboard spec for Meera Iyer

All figures cover weeks 1 to 6. 1 crore = 10,000,000 INR.


## Sheet 1: Is every row accounted for?
- **Chart type:** stacked bar chart, one small chart per source (web, app, mkt)
- **X axis:** Week (week number, 1 to 6)
- **Y axis:** Rows (count), split into kept and rejected
- **KPIs:**
  - Received = all data rows in the files (rows)
  - Kept = rows that pass all 7 rules (rows)
  - Rejected = rows that fail a rule (rows)
- **Values shown:** received 174,175 rows, kept 138,066 rows, rejected 36,109 rows. Web week 4 has 0 rows. Marketplace weeks 4, 5 and 6 have 0 kept rows.

| Source | Week 1 kept / rejected (rows) | Week 2 (rows) | Week 3 (rows) | Week 4 (rows) | Week 5 (rows) | Week 6 (rows) |
| --- | --- | --- | --- | --- | --- | --- |
| web | 9,345 / 298 | 9,114 / 300 | 10,118 / 290 | 0 / 0 | 11,520 / 345 | 8,885 / 311 |
| app | 10,862 / 311 | 10,693 / 301 | 11,706 / 10,241 | 12,408 / 360 | 13,375 / 414 | 10,217 / 302 |
| mkt | 6,353 / 145 | 6,616 / 159 | 6,854 / 198 | 0 / 7,501 | 0 / 8,326 | 0 / 6,307 |

- **Why Meera needs it:** Meera needs this sheet to decide if she can trust the pipeline. It shows how many rows came in, how many were kept and how many were rejected. If kept + rejected is equal to the rows received, no data is lost, so she can stop doing this work by hand.

## Sheet 2: Why were rows rejected?
- **Chart type:** horizontal bar chart, longest bar first
- **X axis:** Rejected rows (count)
- **Y axis:** Reject reason (name, no unit)
- **KPIs:**
  - Rejected rows by reason = rows given that reason (rows)
  - Share of rejected = 100 x rows with the reason / all rejected rows (%)
- **Values shown:** HEADER_MISMATCH 22,134 rows (61.3%), DUPLICATE 12,264 rows (34.0%), BAD_DATE 707 rows (2.0%), TEST_ORDER 320 rows (0.9%), MISSING_KEY 311 rows (0.9%), BAD_MONEY 223 rows (0.6%), BAD_QTY 150 rows (0.4%).
- **Why Meera needs it:** Meera should ask the marketplace team to use the same column names every week. In weeks 4, 5 and 6, they changed disc_inr to promo_inr. Because of this, all three files were rejected and we could not use 22,134 rows. They should send these files again with the correct name, and tell finance before changing any column. Meera should also ask the app team not to send old orders again. They should send only the new orders each week. In week 3, they sent most of the week 2 orders again along with the new ones. If we count them twice, app revenue will look INR 13.61 crore higher than it really is.

## Sheet 3: Which channel leads?
- **Chart type:** three bar charts side by side, one per measure, each with its own scale
- **X axis:** Source (web, app, mkt; no unit)
- **Y axis:** chart 1 net revenue (INR crore), chart 2 net per active week (INR crore per week), chart 3 net per order (INR per order)
- **KPIs:**
  - Net revenue = gross minus discount (INR)
  - Net per active week = net / weeks with a kept row (INR per week)
  - Net per order = net / distinct orders (INR per order)
  - Discount rate = 100 x discount / gross (%)
- **Values shown:**

| Source | Net revenue (INR crore) | Active weeks (weeks) | Net per active week (INR crore) | Orders (count) | Net per order (INR) | Discount rate (%) |
| --- | --- | --- | --- | --- | --- | --- |
| web | 93.41 | 5 | 18.68 | 35,130 | 26,591 | 4.9 |
| app | 97.15 | 6 | 16.19 | 49,506 | 19,623 | 11.9 |
| mkt | 52.41 | 3 | 17.47 | 14,104 | 37,156 | 7.9 |

- **Why Meera needs it:** I would give the budget to web first. Web earns INR 18.68 crore per active week, but app earns INR 16.19 crore. So web earns about INR 2.49 crore more in each active week. Marketplace earns INR 17.47 crore, but it has only 3 weeks of good data. App's total is INR 97.15 crore, but it had 6 active weeks and web had only 5, because web's week 4 file was empty. So comparing per active week is fair. This data does not show how much money was spent on each channel, so Meera should start with a small budget and check the result.

## Sheet 4: How did net revenue move each week?
- **Chart type:** line chart, one line per source, with a gap (not zero) where a week has no kept rows
- **X axis:** Week (week number, 1 to 6)
- **Y axis:** Net revenue (INR crore)
- **KPIs:**
  - Weekly net = sum of net for the source and week (INR)
  - Active weeks = weeks with at least one kept row (weeks)
- **Values shown:**

| Source | Week 1 (INR crore) | Week 2 (INR crore) | Week 3 (INR crore) | Week 4 (INR crore) | Week 5 (INR crore) | Week 6 (INR crore) |
| --- | --- | --- | --- | --- | --- | --- |
| web | 17.96 | 17.41 | 19.35 | no data (empty file) | 21.70 | 16.99 |
| app | 14.89 | 14.72 | 16.64 | 17.12 | 19.05 | 14.72 |
| mkt | 16.76 | 17.46 | 18.18 | no data (rejected) | no data (rejected) | no data (rejected) |

- **Why Meera needs it:** Web and app revenue went up and down over the six weeks, and both were highest in week 5. Web earned INR 21.70 crore and app earned INR 19.05 crore in that week. In week 6, both went down. Marketplace went up every week, from INR 16.76 crore in week 1 to INR 18.18 crore in week 3. After week 3, the marketplace row stops. This does not mean that its revenue fell. The marketplace team changed a column name from disc_inr to promo_inr, so the files for weeks 4, 5 and 6 were rejected. We have no usable data for these weeks, so we cannot tell if the revenue went up or down. We leave a gap because zero means "we sold nothing", but a gap means "we do not know". If we draw a zero, Meera will think that marketplace sales stopped, and she may take a wrong decision. Web also has a gap in week 4, because its file was empty.