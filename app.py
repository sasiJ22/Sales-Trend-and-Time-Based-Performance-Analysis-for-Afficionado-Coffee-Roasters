"""Afficionado Coffee Roasters - Streamlit dashboard.
Run:  streamlit run app.py
If your dataset version has a date column (transaction_date), the trend and
day-of-week tabs switch on automatically.
"""
import pandas as pd
import plotly.express as px
import streamlit as st

FILE = "Afficionado_Coffee_Roasters.xlsx"
st.set_page_config(page_title="Afficionado Coffee Roasters", page_icon="☕", layout="wide")


@st.cache_data
def load():
    df = pd.read_excel(FILE)
    df["revenue"] = df.transaction_qty * df.unit_price
    df["hour"] = pd.to_datetime(df.transaction_time.astype(str), format="%H:%M:%S").dt.hour

    def bucket(h):
        if 6 <= h <= 11: return "Morning"
        if 12 <= h <= 16: return "Afternoon"
        if 17 <= h <= 21: return "Evening"
        return "Late hours"
    df["time_bucket"] = df.hour.map(bucket)
    if "transaction_date" in df.columns:
        df["transaction_date"] = pd.to_datetime(df.transaction_date)
        df["day_of_week"] = df.transaction_date.dt.day_name()
    return df


df = load()
has_date = "transaction_date" in df.columns
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")
stores = st.sidebar.multiselect("Store location", sorted(df.store_location.unique()),
                                default=sorted(df.store_location.unique()))
hmin, hmax = int(df.hour.min()), int(df.hour.max())
hours = st.sidebar.slider("Hour range", hmin, hmax, (hmin, hmax))
metric_label = st.sidebar.radio("Metric", ["Revenue", "Quantity"])
metric = "revenue" if metric_label == "Revenue" else "transaction_qty"
if has_date:
    days = st.sidebar.multiselect("Day of week", DAYS, default=DAYS)
else:
    st.sidebar.info("Day-of-week selector unavailable: dataset has no date column.")

f = df[df.store_location.isin(stores) & df.hour.between(*hours)]
if has_date:
    f = f[f.day_of_week.isin(days)]
if f.empty:
    st.warning("No data for the selected filters.")
    st.stop()

# ---------------- Header + KPIs ----------------
st.title("☕ Afficionado Coffee Roasters: Time-Based Sales Analysis")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Revenue", f"${f.revenue.sum():,.0f}")
c2.metric("Transactions", f"{len(f):,}")
c3.metric("Units sold", f"{f.transaction_qty.sum():,}")
peak = f.groupby("hour")[metric].sum().idxmax()
c4.metric("Peak hour", f"{peak}:00")

tabs = ["Overview", "Hourly demand", "Heatmaps", "Location comparison", "Products"]
if has_date:
    tabs = ["Sales trend", "Day of week"] + tabs
t = dict(zip(tabs, st.tabs(tabs)))

# ---------------- Date-based tabs (only if dates exist) ----------------
if has_date:
    with t["Sales trend"]:
        daily = f.groupby("transaction_date")[metric].sum().reset_index()
        st.plotly_chart(px.line(daily, x="transaction_date", y=metric, title=f"Daily {metric_label}"),
                        width="stretch")
        weekly = f.set_index("transaction_date").resample("W")[metric].sum().reset_index()
        st.plotly_chart(px.line(weekly, x="transaction_date", y=metric, title=f"Weekly {metric_label}"),
                        width="stretch")
    with t["Day of week"]:
        dow = (f.groupby(["transaction_date", "day_of_week"])[metric].sum().reset_index()
                 .groupby("day_of_week")[metric].mean().reindex(DAYS).reset_index())
        st.plotly_chart(px.bar(dow, x="day_of_week", y=metric, title=f"Average daily {metric_label} by weekday"),
                        width="stretch")

# ---------------- Overview ----------------
with t["Overview"]:
    b = (f.groupby("time_bucket")[metric].sum()
          .reindex(["Morning", "Afternoon", "Evening", "Late hours"]).dropna().reset_index())
    a, b2 = st.columns(2)
    a.plotly_chart(px.pie(b, names="time_bucket", values=metric, title=f"{metric_label} share by time bucket"),
                   width="stretch")
    s = f.groupby("store_location")[metric].sum().reset_index()
    b2.plotly_chart(px.bar(s, x="store_location", y=metric, title=f"{metric_label} by store"),
                    width="stretch")

# ---------------- Hourly ----------------
with t["Hourly demand"]:
    h = f.groupby("hour").agg(transactions=("transaction_id", "count"), value=(metric, "sum")).reset_index()
    a, b2 = st.columns(2)
    a.plotly_chart(px.bar(h, x="hour", y="transactions", title="Transactions per hour"), width="stretch")
    b2.plotly_chart(px.line(h, x="hour", y="value", markers=True, title=f"{metric_label} per hour"),
                    width="stretch")

# ---------------- Heatmaps ----------------
with t["Heatmaps"]:
    piv = f.pivot_table(index="store_location", columns="hour", values=metric, aggfunc="sum", fill_value=0)
    st.plotly_chart(px.imshow(piv, aspect="auto", color_continuous_scale="YlOrBr",
                              title=f"Store x Hour heatmap ({metric_label})"), width="stretch")
    if has_date:
        piv2 = f.pivot_table(index="day_of_week", columns="hour", values=metric, aggfunc="sum",
                             fill_value=0).reindex(DAYS)
        st.plotly_chart(px.imshow(piv2, aspect="auto", color_continuous_scale="YlOrBr",
                                  title=f"Day x Hour heatmap ({metric_label})"), width="stretch")

# ---------------- Location comparison ----------------
with t["Location comparison"]:
    lh = f.groupby(["store_location", "hour"])[metric].sum().reset_index()
    lh["share_%"] = lh[metric] / lh.groupby("store_location")[metric].transform("sum") * 100
    st.plotly_chart(px.line(lh, x="hour", y="share_%", color="store_location", markers=True,
                            title="Hourly demand profile (% of each store's total)"), width="stretch")
    summary = (f.groupby("store_location")
                 .agg(transactions=("transaction_id", "count"), revenue=("revenue", "sum"),
                      units=("transaction_qty", "sum")).round(0))
    summary["avg_ticket"] = (summary.revenue / summary.transactions).round(2)
    summary["peak_hour"] = f.groupby(["store_location", "hour"])[metric].sum().groupby(level=0).idxmax().str[1]
    st.dataframe(summary, width="stretch")

# ---------------- Products ----------------
with t["Products"]:
    cat = f.groupby("product_category")[metric].sum().sort_values().reset_index()
    st.plotly_chart(px.bar(cat, x=metric, y="product_category", orientation="h",
                           title=f"{metric_label} by category"), width="stretch")
    ch = f.pivot_table(index="product_category", columns="hour", values=metric, aggfunc="sum", fill_value=0)
    st.plotly_chart(px.imshow(ch, aspect="auto", color_continuous_scale="YlOrBr",
                              title="Category x Hour"), width="stretch")

st.caption("Data: Afficionado Coffee Roasters transactions, 2025.")
