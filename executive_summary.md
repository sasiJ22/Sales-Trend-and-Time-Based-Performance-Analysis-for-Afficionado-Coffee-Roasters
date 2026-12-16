# Executive Summary
**Time-Based Sales Analysis: Afficionado Coffee Roasters (2025)**

**Purpose.** To show when customers buy across three stores (Astoria, Hell's Kitchen, Lower Manhattan) so staffing and opening hours can be planned on evidence instead of intuition.

**Scope.** 149,116 transactions and $698,812 in revenue. The data passed all quality checks (no missing values, duplicates or invalid prices). It does not include calendar dates, so the analysis covers time of day and location, not day of week or monthly trends.

## Key findings
- **Mornings drive the business.** 55% of transactions occur between 06:00 and 11:59. The peak is 08:00-10:59, with 10:00 the busiest hour in all three stores.
- **Demand drops sharply at 11:00,** by about 47% from the 10:00 level, then stays flat at around 6% of daily transactions per hour until 17:00.
- **Evenings are quiet.** Only 15% of transactions occur after 17:00, and trading after 20:00 is negligible.
- **Stores differ in how long the day lasts.** Astoria has steady afternoon and evening demand. Hell's Kitchen has the strongest morning peak. Lower Manhattan is the most morning-heavy and nearly stops after 18:00.
- **Revenue follows volume,** so the same hours are peak whether measured by sales value or transactions.

## Recommendations
1. Put the strongest staffing in the 07:00-10:59 window in every store.
2. Scale staff down after 11:00 and keep a lean team through the afternoon.
3. Review evening staffing and hours at Lower Manhattan (after 18:00) and Hell's Kitchen (20:00); keep evening coverage at Astoria.
4. Add a date field to future data extracts to enable weekday, weekly and seasonal planning.

**Deliverables.** Research paper, interactive Streamlit dashboard (store filter, hour-range slider, revenue/quantity toggle, heatmaps) and supporting tables.
