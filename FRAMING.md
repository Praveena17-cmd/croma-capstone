# Framing

**Question:** Should this pipeline replace the manual merge, and which channel gets the first call on next month's budget?

## Definitions
- **Received (rows):** every data row in a weekly file, header not counted.
- **Kept (rows):** a row that passes all 7 rules.
- **Rejected (rows):** a row that fails a rule. It gets the first reason that applies.
- **Gross (INR):** quantity x unit price.
- **Net (INR):** gross minus discount. A blank discount is 0.
- **Order:** a distinct order id inside one source.
- **Active week:** a week where the source has at least one kept row.
- **Discount rate (%):** 100 x total discount / total gross, to one decimal.
- **Net per order (INR):** net / orders.
- **Net per active week (INR):** net / active weeks.
- **App resend:** app week 3 rows rejected as DUPLICATE because the same order and product were already kept in week 2.
- **Alias what-if:** the extra marketplace rows and net we would get if promo_inr meant disc_inr. This is only a test and is not in any total.
- **Join check:** the number of kept rows before and after joining to products. Equal numbers mean no sale was lost or counted twice.

All revenue figures and rates use kept rows only. Money is rounded to whole INR. 1 crore = 10,000,000 INR.