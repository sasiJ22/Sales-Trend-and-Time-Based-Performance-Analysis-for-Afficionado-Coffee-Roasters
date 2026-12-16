# Time-Based Sales Analysis for Afficionado Coffee Roasters

**Author:** Sisindri Jadala  |  **Project:** Sales Trend and Time-Based Performance Analysis  |  **Data:** 2025 transactions

---

## 1. Introduction
When sales happen matters as much as what is sold. Without evidence on demand timing, a store risks overstaffing slow hours, understaffing rush periods and wasting operating cost. This study analyses 149,116 transactions from three Afficionado Coffee Roasters stores (Astoria, Hell's Kitchen, Lower Manhattan) to find when demand peaks, how it differs across locations and what this means for staffing and operating hours.

**Objectives:** (1) identify peak transaction hours, (2) compare hourly demand across stores, (3) support staff scheduling and operational planning, (4) give evidence-based explanations for the patterns.

## 2. Data and Validation
| Check | Result |
|---|---|
| Records | 149,116 transactions, 11 columns |
| Missing values | None |
| Duplicate transaction_id | None |
| Non-positive quantity or price | None |
| Missing ID sequence | IDs run to 149,456, so about 340 IDs are absent (possible removed or filtered records) |
| Time coverage | 06:00 to 20:59 only (no transactions in the "Late hours" 22:00-05:59 bucket) |
| Date coverage | **The dataset has no date column. Only `year` (2025) and `transaction_time` are provided.** |

**Limitation:** Because no calendar date is available, daily and weekly trends, day-of-week comparison and weekday vs weekend analysis could not be performed. All findings below concern **time of day** and **location**. If a dated version of the data is supplied, `analysis.py` and `app.py` extend to these analyses (the dashboard switches the extra tabs on automatically when a `transaction_date` column is present).

## 3. Methodology
1. Loaded and validated the data (Section 2).
2. Engineered features: revenue = transaction_qty x unit_price; hour of day; time buckets (Morning 6-11, Afternoon 12-16, Evening 17-21).
3. Aggregated transactions, revenue and units by hour, time bucket, store and product category.
4. Built hourly curves, a store x hour heatmap and store demand profiles (each hour as a % of the store's total, so stores of different size can be compared).
5. Built an interactive Streamlit dashboard with store filter, hour-range slider and a revenue vs quantity toggle.

Tools: Python (pandas, matplotlib, seaborn, plotly), Streamlit.

## 4. Findings

### 4.1 Overall performance
Total revenue is $698,812 from 149,116 transactions (average ticket about $4.69). Stores are similar in size: Hell's Kitchen $236,511, Astoria $232,244 and Lower Manhattan $230,057.

### 4.2 Hourly demand
![Hourly transactions](outputs/01_hourly_transactions.png)

- **Morning rush: 08:00-10:59.** The three busiest hours (8, 9, 10) each carry 11.8% to 12.4% of all transactions; **10:00 is the single busiest hour** (18,545 transactions).
- **Sharp drop at 11:00.** Volume falls from 18,545 at 10:00 to 9,766 at 11:00 (about 47% lower).
- **Flat midday and afternoon plateau, 12:00-17:00.** Roughly 8,700 to 9,100 transactions per hour (about 6% each), with no clear second peak.
- **Evening decline.** Volume falls from 18:00 (7,498) to 19:00 (6,092) and is almost nil at 20:00 (603).
- **Early ramp-up.** 06:00 has 4,594 transactions and 07:00 jumps to 13,428.

![Hourly revenue](outputs/02_hourly_revenue.png)

Revenue follows transaction volume almost exactly, so the same hours are peak for both measures.

### 4.3 Time buckets
| Bucket | Transactions | Share | Revenue |
|---|---|---|---|
| Morning (6-11) | 81,751 | 54.8% | $388,289 |
| Afternoon (12-16) | 44,427 | 29.8% | $204,721 |
| Evening (17-21) | 22,938 | 15.4% | $105,803 |

More than half of all sales happen before noon.

### 4.4 Location comparison
![Store x hour heatmap](outputs/04_store_hour_heatmap.png)
![Store demand profiles](outputs/05_store_profiles.png)

| Store | Morning share | Afternoon share | Evening share | Peak hour |
|---|---|---|---|---|
| Astoria | 45.3% | 34.1% | 20.6% | 10:00 |
| Hell's Kitchen | 57.9% | 25.7% | 16.5% | 10:00 |
| Lower Manhattan | 61.6% | 29.7% | 8.7% | 10:00 |

- **Peak hour is aligned:** all three stores peak at 10:00.
- **Astoria has the flattest profile.** It carries demand through the afternoon and evening (about 6.6% to 7.1% of its transactions in each hour from 12:00 to 19:00) and is still busy at 19:00 (3,565 transactions). It records no transactions at 06:00 or 20:00.
- **Hell's Kitchen has the strongest, most concentrated morning peak.** It has about 6,800 to 6,960 transactions per hour at 8:00 to 10:00, and is the only store with meaningful 20:00 activity (528).
- **Lower Manhattan has the earliest and shortest day.** It is already busy at 06:00 (2,918) and 07:00 (5,792), but demand collapses after 18:00 (1,427), with only 125 transactions at 19:00.

*Interpretation (not proven by this dataset):* Lower Manhattan's profile looks like a commuter/office-area pattern, Astoria's like a residential neighbourhood with steadier all-day demand, and Hell's Kitchen's like a mix of morning commuters plus some late activity. Confirming these explanations would need data on customer type or local footfall.

### 4.5 Product mix by time
![Category revenue](outputs/06_category_revenue.png)

Coffee ($269,952) and Tea ($196,406) are the two largest categories, followed by Bakery ($82,316). Coffee's share of hourly revenue stays steady at roughly 36% to 42% across the day, so the morning peak is driven by overall volume rather than a change in what is bought.

## 5. Recommendations
1. **Concentrate staffing at 07:00-10:59** in every store; this window carries about 45% of all daily transactions (07:00-10:59).
2. **Plan for the 11:00 drop.** Reduce floor staff after 11:00 and run a steady, lean team through the 12:00-17:00 plateau.
3. **Tailor hours by store.** Review whether Lower Manhattan needs full staffing after 18:00 (very low demand) and whether Hell's Kitchen's 20:00 trading (528 transactions) justifies its cost. Astoria's evening demand supports keeping later hours.
4. **Use Astoria's afternoon/evening demand** as the place for promotions or bakery/food offers; use morning-focused offers (speed of service, pre-order) at Hell's Kitchen and Lower Manhattan.
5. **Improve the data:** add a transaction date field so day-of-week, weekly and seasonal patterns can be measured, and investigate the roughly 340 missing transaction IDs.

## 6. Limitations
- No date field: no daily/weekly trend or day-of-week analysis was possible.
- One year of data and three stores; patterns may not generalise.
- Behavioural explanations (commuters, residents) are interpretations, not tested hypotheses.
- Staffing suggestions are directional; actual rosters should also consider labour rules, costs and queue times.

## 7. Conclusion
Demand at Afficionado Coffee Roasters is strongly time-driven: a morning peak from 08:00 to 10:59 (busiest at 10:00), a flat afternoon and a fading evening. The stores share the same peak hour but differ in how long demand lasts, with Astoria the most evenly spread and Lower Manhattan the most morning-heavy. Aligning staff and opening hours to these store-specific profiles is the clearest opportunity.

## Appendix: How to reproduce
```
pip install -r requirements.txt
python analysis.py
streamlit run app.py
```
