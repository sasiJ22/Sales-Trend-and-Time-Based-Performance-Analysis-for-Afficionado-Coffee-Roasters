# Afficionado Coffee Roasters: Time-Based Sales Analysis

## Run
```
pip install -r requirements.txt
python analysis.py        # creates charts + tables in /outputs
streamlit run app.py      # opens the dashboard in your browser
```
Keep `Afficionado_Coffee_Roasters.xlsx` in the same folder.

## Files
- `analysis.py`: validation, feature engineering, charts, summary tables
- `app.py`: Streamlit dashboard
- `research_paper.md`: research paper (paste into Word or export to PDF)
- `executive_summary.md`: one-page summary
- `outputs/`: charts (PNG) and `summary_tables.xlsx`

## Note
The dataset has no date column, so day-of-week and daily/weekly trend analysis are not included. If you get a dataset with `transaction_date`, the dashboard enables those tabs automatically.
