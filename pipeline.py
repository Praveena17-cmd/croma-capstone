# pipeline.py - turns 18 weekly sales files into one clean table.
# Run it with:  python pipeline.py

# ---------- Part 1: settings ----------
import datetime
import json
import os
import sqlite3
import pandas as pd

DATA_FOLDER = "data"
OUT_FOLDER = "out"
SOURCES = ["web", "app", "mkt"]          # order inside each week
WEEKS = [1, 2, 3, 4, 5, 6]

# The exact header each source must send
EXPECTED_HEADERS = {
    "web": "order_id,order_date,sku,qty,unit_price_inr,discount_inr,city,pay_mode",
    "app": "OrderID,OrderDate,SKU,Qty,UnitPrice,Discount,City,PayMode",
    "mkt": "order_ref,order_dt,sku,units,price_inr,disc_inr,city,payment",
}

# The date format each source uses
DATE_FORMATS = {
    "web": "%Y-%m-%d",    # 2026-10-05
    "app": "%d/%m/%Y",    # 05/10/2026
    "mkt": "%d-%b-%Y",    # 05-Oct-2026
}

# One common set of column names, used after the header check passes
COMMON_COLUMNS = ["order_id", "order_date", "sku", "qty",
                  "unit_price", "discount", "city", "pay_mode"]
# for week in WEEKS:
#     for source in SOURCES:
#         file_name = source + "_w" + str(week).zfill(2) + ".csv"   # e.g. web_w01.csv
#         df = pd.read_csv(os.path.join(DATA_FOLDER, file_name), dtype=str, keep_default_na=False)
#         print(file_name, len(df))
# ---------- Part 2: small helper functions ----------

# Read the first line of a file exactly as written
def read_header(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.readline().rstrip("\r\n")

# Trim spaces and make upper case, e.g. " a0001 " -> "A0001"
def clean_key(text):
    return text.strip().upper()

# Clean a SKU and pad short ones, e.g. "s42" -> "S0042"
def clean_sku(text):
    sku = clean_key(text)
    if sku.startswith("S") and sku[1:].isdigit():
        sku = "S" + sku[1:].zfill(4)
    return sku

# TEST - delete these two lines later
# print(clean_sku(" s42 "))
# print(read_header("data/mkt_w04.csv"))
# True if the date fits the source's own format (and is a real date)
def is_good_date(text, source):
    try:
        datetime.datetime.strptime(text.strip(), DATE_FORMATS[source])
        return True
    except ValueError:
        return False

# TEST - delete these lines later
# print(is_good_date("05/10/2026", "app"))
# print(is_good_date("31/02/2026", "app"))
# print(is_good_date("2026-10-05", "app"))
# Remove INR, the rupee sign, commas and spaces from a money text
def clean_money(text):
    return text.replace("INR", "").replace("₹", "").replace(",", "").strip()

# True if the text is a plain number such as 1299 or 1299.50
def is_plain_number(text):
    return text.replace(".", "", 1).isdigit()

# True if price and discount are plain numbers and the price is in range
def is_good_money(price_text, discount_text):
    if not is_plain_number(price_text):
        return False
    if not is_plain_number(discount_text):
        return False
    price = float(price_text)
    return price > 0 and price < 500000

# TEST - delete these lines later
# print(clean_money("₹28,630"))
# print(is_good_money("28630", "0"))
# print(is_good_money("free", "0"))
# print(is_good_money("0", "0"))
# True if the quantity is a whole number of 1 or more
def is_good_qty(text):
    text = text.strip()
    return text.isdigit() and int(text) >= 1

# TEST - delete these lines later
# print(is_good_qty("2"))
# print(is_good_qty("two"))
# print(is_good_qty("-1"))
# print(is_good_qty("0"))
# print(is_good_qty(""))
# Read city_map.csv into a dictionary: written_as -> city
city_df = pd.read_csv(os.path.join(DATA_FOLDER, "city_map.csv"), dtype=str, keep_default_na=False)
CITY_MAP = {}
for row in city_df.to_dict("records"):
    CITY_MAP[row["written_as"]] = row["city"]

# Turn any city spelling into its standard name
def clean_city(text):
    text = text.strip().lower()
    if text == "":
        return "Unknown"
    if text in CITY_MAP:
        return CITY_MAP[text]
    return text.title()     # not in the map: keep it, tidied

# TEST - delete these lines later
# print(clean_city(" Bombay "))
# print(clean_city(""))
# print(clean_city("NCR Delhi"))
# ---------- Part 3: the main cleaning loop ----------
# accept_promo = True is only for a what-if test later
def run_pipeline(accept_promo):
    kept_rows = []        # every kept row
    rejected_rows = []    # every rejected row with its reason
    recon_rows = []       # one line per file: received, kept, rejected
    kept_keys = {}        # remembers rows we already kept

    for week in WEEKS:
        for source in SOURCES:
            file_name = source + "_w" + str(week).zfill(2) + ".csv"
            path = os.path.join(DATA_FOLDER, file_name)
            if not os.path.exists(path):
                print("WARNING: file missing:", file_name)
                continue

            df = pd.read_csv(path, dtype=str, keep_default_na=False)
            received = len(df)
            kept_here = 0
            rejected_here = 0
            if received == 0:
                print("WARNING: file has no rows:", file_name)

            # Rule 1: the header must match exactly
            header = read_header(path)
            if accept_promo and source == "mkt":
                header = header.replace("promo_inr", "disc_inr")
            if header != EXPECTED_HEADERS[source]:
                print("WARNING: header changed, file rejected:", file_name)
                for i in range(received):
                    rejected_rows.append({"source": source, "week": week, "reason": "HEADER_MISMATCH"})
                rejected_here = received
                recon_rows.append({"source": source, "week": week, "received": received,
                                   "kept": kept_here, "rejected": rejected_here})
                continue

            df.columns = COMMON_COLUMNS

            for row in df.to_dict("records"):
                # clean the values the rules need
                order_id = clean_key(row["order_id"])
                sku = clean_sku(row["sku"])
                price_text = clean_money(row["unit_price"])
                discount_text = clean_money(row["discount"])
                if discount_text == "":
                    discount_text = "0"       # blank discount means 0
                key = (source, order_id, sku)

                # Rules 2 to 7: the first one that applies wins
                if order_id == "" or sku == "":
                    reason = "MISSING_KEY"
                elif "TEST" in order_id:
                    reason = "TEST_ORDER"
                elif not is_good_date(row["order_date"], source):
                    reason = "BAD_DATE"
                elif not is_good_money(price_text, discount_text):
                    reason = "BAD_MONEY"
                elif not is_good_qty(row["qty"]):
                    reason = "BAD_QTY"
                elif key in kept_keys:
                    reason = "DUPLICATE"
                else:
                    reason = "KEPT"

                if reason == "KEPT":
                    qty = int(row["qty"].strip())
                    price = float(price_text)
                    discount = float(discount_text)
                    gross = qty * price
                    kept_rows.append({
                        "source": source, "week": week,
                        "order_id": order_id, "order_date": row["order_date"].strip(),
                        "sku": sku, "qty": qty,
                        "unit_price_inr": price, "discount_inr": discount,
                        "gross_inr": gross, "net_inr": gross - discount,
                        "city": clean_city(row["city"]), "pay_mode": row["pay_mode"].strip(),
                    })
                    kept_keys[key] = week
                    kept_here = kept_here + 1
                else:
                    rejected = {"source": source, "week": week, "reason": reason}
                    if reason == "DUPLICATE":
                        # remember its net and the week it was first kept
                        qty = int(row["qty"].strip())
                        rejected["net_inr"] = qty * float(price_text) - float(discount_text)
                        rejected["first_kept_week"] = kept_keys[key]
                    rejected_rows.append(rejected)
                    rejected_here = rejected_here + 1

            recon_rows.append({"source": source, "week": week, "received": received,
                               "kept": kept_here, "rejected": rejected_here})

    return kept_rows, rejected_rows, recon_rows
kept_rows, rejected_rows, recon_rows = run_pipeline(accept_promo=False)
clean = pd.DataFrame(kept_rows)
rejected = pd.DataFrame(rejected_rows)
recon = pd.DataFrame(recon_rows)
print("kept:", len(clean), " rejected:", len(rejected))
# ---------- Part 4: check the counts and write the out/ files ----------
for r in recon_rows:
    if r["received"] != r["kept"] + r["rejected"]:
        raise Exception("Counts do not balance for " + r["source"] + " week " + str(r["week"]))
print("Reconciliation OK: received = kept + rejected for every file")
os.makedirs(OUT_FOLDER, exist_ok=True)
clean.to_csv(os.path.join(OUT_FOLDER, "clean_sales.csv"), index=False)
report = rejected.groupby(["source", "week", "reason"]).size().reset_index(name="rows")
report.to_csv(os.path.join(OUT_FOLDER, "rejection_report.csv"), index=False)
recon.to_csv(os.path.join(OUT_FOLDER, "reconciliation.csv"), index=False)
print("Wrote out/clean_sales.csv, out/rejection_report.csv, out/reconciliation.csv")

# ---------- Part 5: run queries.sql in sqlite3 ----------
products = pd.read_csv(os.path.join(DATA_FOLDER, "products.csv"), dtype=str, keep_default_na=False)
conn = sqlite3.connect(":memory:")
clean.to_sql("sales", conn, index=False)
products.to_sql("products", conn, index=False)

with open("queries.sql", encoding="utf-8") as f:
    sql_text = f.read()
for query in sql_text.split(";"):
    if query.strip() != "":
        print()
        print(query.strip().splitlines()[0])      # the query's title
        for result in conn.execute(query).fetchall():
            print(result)