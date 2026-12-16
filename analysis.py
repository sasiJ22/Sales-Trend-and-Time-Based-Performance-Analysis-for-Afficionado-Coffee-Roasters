"""Afficionado Coffee Roasters - time-based analysis.
Run:  python analysis.py
Creates: outputs/*.png and outputs/summary_tables.xlsx
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

FILE = "Afficionado_Coffee_Roasters.xlsx"
os.makedirs("outputs", exist_ok=True)
sns.set_theme(style="whitegrid")

# ---------- 1. Load + validate ----------
df = pd.read_excel(FILE)
print("Rows, columns:", df.shape)
print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0])
print("Duplicate transaction_id:", df.transaction_id.duplicated().sum())
print("Non-positive qty:", (df.transaction_qty <= 0).sum(), "| Non-positive price:", (df.unit_price <= 0).sum())
print("Missing ID gaps:", df.transaction_id.max() - len(df))

# ---------- 2. Feature engineering ----------
df["revenue"] = df.transaction_qty * df.unit_price
df["hour"] = pd.to_datetime(df.transaction_time.astype(str), format="%H:%M:%S").dt.hour

def bucket(h):
    if 6 <= h <= 11: return "Morning"
    if 12 <= h <= 16: return "Afternoon"
    if 17 <= h <= 21: return "Evening"
    return "Late hours"
df["time_bucket"] = df.hour.map(bucket)

# ---------- 3. Hourly analysis ----------
hourly = df.groupby("hour").agg(transactions=("transaction_id", "count"),
                                revenue=("revenue", "sum"),
                                quantity=("transaction_qty", "sum")).reset_index()
hourly["txn_share_%"] = (hourly.transactions / hourly.transactions.sum() * 100).round(1)

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(hourly.hour, hourly.transactions, color="#6f4e37")
ax.set(title="Hourly Transaction Volume (All Stores)", xlabel="Hour of day", ylabel="Transactions")
ax.set_xticks(range(6, 21))
plt.tight_layout(); plt.savefig("outputs/01_hourly_transactions.png", dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(hourly.hour, hourly.revenue, marker="o", color="#c8873a")
ax.set(title="Hourly Revenue (All Stores)", xlabel="Hour of day", ylabel="Revenue ($)")
ax.set_xticks(range(6, 21))
plt.tight_layout(); plt.savefig("outputs/02_hourly_revenue.png", dpi=150); plt.close()

# ---------- 4. Time buckets ----------
buckets = (df.groupby("time_bucket").agg(transactions=("transaction_id", "count"), revenue=("revenue", "sum"))
             .reindex(["Morning", "Afternoon", "Evening"]).reset_index())
buckets["txn_share_%"] = (buckets.transactions / buckets.transactions.sum() * 100).round(1)
fig, ax = plt.subplots(figsize=(6, 5))
ax.bar(buckets.time_bucket, buckets.transactions, color=["#6f4e37", "#c8873a", "#8a9a5b"])
ax.set(title="Transactions by Time Bucket", ylabel="Transactions")
plt.tight_layout(); plt.savefig("outputs/03_time_buckets.png", dpi=150); plt.close()

# ---------- 5. Store comparison ----------
store = df.groupby("store_location").agg(transactions=("transaction_id", "count"),
                                         revenue=("revenue", "sum"),
                                         quantity=("transaction_qty", "sum")).reset_index()
store["avg_ticket"] = (store.revenue / store.transactions).round(2)

store_hour = df.pivot_table(index="store_location", columns="hour", values="transaction_id",
                            aggfunc="count", fill_value=0)
fig, ax = plt.subplots(figsize=(12, 3.8))
sns.heatmap(store_hour, cmap="YlOrBr", annot=True, fmt="d", ax=ax, cbar_kws={"label": "Transactions"})
ax.set(title="Store x Hour Heatmap (Transactions)", xlabel="Hour", ylabel="")
plt.tight_layout(); plt.savefig("outputs/04_store_hour_heatmap.png", dpi=150); plt.close()

share = store_hour.div(store_hour.sum(axis=1), axis=0) * 100
fig, ax = plt.subplots(figsize=(10, 5))
for s in share.index:
    ax.plot(share.columns, share.loc[s], marker="o", label=s)
ax.set(title="Hourly Demand Profile by Store (% of store's transactions)", xlabel="Hour", ylabel="% of transactions")
ax.set_xticks(range(6, 21)); ax.legend()
plt.tight_layout(); plt.savefig("outputs/05_store_profiles.png", dpi=150); plt.close()

store_bucket = df.pivot_table(index="store_location", columns="time_bucket", values="transaction_id",
                              aggfunc="count", fill_value=0)[["Morning", "Afternoon", "Evening"]]
store_bucket_pct = store_bucket.div(store_bucket.sum(axis=1), axis=0).mul(100).round(1)

# ---------- 6. Product mix ----------
cat = df.groupby("product_category").revenue.sum().sort_values(ascending=False).reset_index()
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(cat.product_category[::-1], cat.revenue[::-1], color="#6f4e37")
ax.set(title="Revenue by Product Category", xlabel="Revenue ($)")
plt.tight_layout(); plt.savefig("outputs/06_category_revenue.png", dpi=150); plt.close()

cat_hour = df.pivot_table(index="product_category", columns="hour", values="revenue", aggfunc="sum", fill_value=0)

# ---------- 7. Save tables ----------
with pd.ExcelWriter("outputs/summary_tables.xlsx") as w:
    hourly.to_excel(w, sheet_name="hourly", index=False)
    buckets.to_excel(w, sheet_name="time_buckets", index=False)
    store.to_excel(w, sheet_name="stores", index=False)
    store_hour.to_excel(w, sheet_name="store_hour")
    store_bucket_pct.to_excel(w, sheet_name="store_bucket_pct")
    cat.to_excel(w, sheet_name="categories", index=False)
    cat_hour.to_excel(w, sheet_name="category_hour")

print("\nHOURLY\n", hourly)
print("\nBUCKETS\n", buckets)
print("\nSTORES\n", store)
print("\nSTORE BUCKET %\n", store_bucket_pct)
print("\nPeak hour per store:\n", store_hour.idxmax(axis=1))
print("\nDone. Charts + tables saved in /outputs")
