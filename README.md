# Coffee Sales Analysis Dashboard

Streamlit dashboard for Afficionado Coffee Roasters sales analytics.

## How to run
1. Clone this repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`

## Features
- Sidebar filters (location, hour, metric)
- Key metrics row
- Hourly demand chart
- Time bucket performance chart
- Location × hour heatmap
- Product category chart


## Key Findings
- Peak hour: 10:00 AM across all 3 locations
- Top time bucket: Morning ($388,288.67 revenue, 81,751 transactions)
- Top product category: Coffee (38.6% of total revenue)
- Hell's Kitchen leads total revenue ($236,511.17)

## Data Limitation
The source dataset contains only `year` and `transaction_time` (no calendar date),
so this analysis is scoped to hourly and time-bucket patterns rather than
daily/weekly trends.
