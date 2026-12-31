# Memo

To: Meera Iyer, Head of Omnichannel Finance

## Decision

Yes, use this pipeline instead of the manual merge, and give the first call on next month's budget to the website, because it earns the highest net revenue per active week (INR 186,827,141).

## Evidence

1. **174,175 rows received = 138,066 rows kept + 36,109 rows rejected.** This means that you can trust the row counts, because every row is either kept or rejected with a reason. The marketplace total is still incomplete, because 22,134 of its rows from weeks 4 to 6 were rejected.
2. **Web earned INR 186,827,141 per active week, and the app earned INR 161,910,829.** This means that web should get the first call on the budget.
3. **The app sent 9,809 old rows again, worth INR 136,102,723.** This means that if these rows were counted twice, the app's revenue would look too high by INR 13.61 crore, and that extra money is not real.

## What I rejected

I rejected Marketing's claim that the app is the biggest channel. The app earns INR 16.19 crore per active week, but web earns INR 18.68 crore. Marketing may have believed it because the app has the highest total, INR 97.15 crore against web's INR 93.41 crore. That comparison is not fair, because the app had 6 active weeks and web had only 5.

## Next Monday

1. **Empty file:** the pipeline counts 0 rows, shows a warning with the file name, and continues. That week is left as a gap, not as zero revenue.
2. **Changed header:** the pipeline rejects the whole file as HEADER_MISMATCH, lists it in rejection_report.csv, and does not guess the new column name.
3. **After a warning:** the team should ask the channel to correct the file and send it again, then run the pipeline again. Please do not use that channel's numbers for that week until the file is fixed.

## Biggest risk

Marketplace could be the biggest channel, not web, because we used only 3 of its 6 weeks. If we accept the renamed column, marketplace earns about INR 18.45 crore per active week, only INR 0.23 crore behind web. In the first week, I would check this number with the corrected files. If it beats web's INR 18.68 crore, change the decision. If no files come, keep web first but do not call it final.

## Answers

**1. Which number would you not trust, and what would you check?**

I would not fully trust marketplace's INR 17.47 crore per active week, because it uses only 3 of its 6 weeks. The files for weeks 4, 5 and 6 were rejected because the column disc_inr was changed to promo_inr. I would ask the marketplace team if both names mean the same thing. After they send the corrected files, I would run the pipeline again and compare the new number with web's INR 18.68 crore.

**2. If the app's repeated rows had been kept, by how much would its net be too high?**

The app's net would be too high by INR 13.61 crore (INR 136,102,723 ÷ 10,000,000). This is because 9,809 app rows from week 2 were sent again in week 3. The pipeline removed them as duplicates.

**3. What can this data not tell you?**

This data shows only sales. It does not show how much money was spent on marketing for each channel, so we cannot say which channel gives the best return. It also does not show profit, because product cost is not in the files. It cannot tell us why customers bought more in some weeks. Also, we cannot say if marketplace revenue fell after week 3, because those files were rejected.