import streamlit as st
import pandas as pd

st.set_page_config(page_title="Afficionado Coffee Roasters — Sales Analytics", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_excel('data/Afficionado_Coffee_Roasters.xlsx')
    df['sales_amount'] = df['transaction_qty'] * df['unit_price']
    df['hour'] = df['transaction_time'].apply(lambda t: t.hour)

    def time_bucket(h):
        if 6 <= h <= 11: return 'Morning'
        elif 12 <= h <= 16: return 'Afternoon'
        elif 17 <= h <= 21: return 'Evening'
        else: return 'Late'
    df['time_bucket'] = df['hour'].apply(time_bucket)
    return df

df = load_data()


st.title("☕ Afficionado Coffee Roasters — Sales Analytics")
st.caption("Time-based sales analysis across 3 NYC locations (hourly granularity — no calendar date available in source data)")
st.divider()

# Sidebar filters
st.sidebar.header("Filters")

locations = st.sidebar.multiselect(
    "Store Location",
    options=sorted(df['store_location'].unique()),
    default=sorted(df['store_location'].unique()),
    key="filter_locations"
)

hour_range = st.sidebar.slider(
    "Hour Range",
    min_value=int(df['hour'].min()),
    max_value=int(df['hour'].max()),
    value=(int(df['hour'].min()), int(df['hour'].max())),
    key="filter_hour_range"
)

metric = st.sidebar.radio(
    "Metric",
    options=["Revenue", "Transaction Count"],
    index=0,
    key="filter_metric"
)

# ✅ Reset button
if st.sidebar.button("Reset Filters"):
    # Clear all widget states safely
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()


filtered = df[
    (df['store_location'].isin(locations)) &
    (df['hour'].between(hour_range[0], hour_range[1]))
]

st.write(f"Showing {len(filtered):,} transactions matching your filters")
col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", f"{len(filtered):,}")
col2.metric("Total Revenue", f"${filtered['sales_amount'].sum():,.2f}")
col3.metric("Avg Transaction Value", f"${filtered['sales_amount'].mean():.2f}")
value_col = 'sales_amount' if metric == "Revenue" else 'transaction_id'
agg_func = 'sum' if metric == "Revenue" else 'count'

st.subheader("Hourly Demand")
hourly = filtered.groupby('hour').agg({value_col: agg_func})
st.bar_chart(hourly)

st.subheader("Time Bucket Performance")
bucket = filtered.groupby('time_bucket', observed=True).agg({value_col: agg_func})
bucket = bucket.reindex(['Morning', 'Afternoon', 'Evening', 'Late'])
st.bar_chart(bucket)

import plotly.express as px

st.subheader(f"{metric} by Location & Hour")
pivot = filtered.pivot_table(
    index='store_location', columns='hour',
    values=value_col, aggfunc=agg_func, fill_value=0
)
fig = px.imshow(
    pivot, aspect='auto', color_continuous_scale='YlOrBr',
    labels=dict(x="Hour", y="Store Location", color=metric)
)
st.plotly_chart(fig, use_container_width=True, key="heatmap_1")

st.subheader(f"{metric} by Product Category")
cat = (
    filtered.groupby('product_category')
    .agg({value_col: agg_func})
    .sort_values(value_col, ascending=False)
)
st.bar_chart(cat)

col_a, col_b = st.columns(2)

with col_a:
    st.subheader(f"{metric} by Hour")
    st.bar_chart(hourly)

with col_b:
    st.subheader(f"{metric} by Time Bucket")
    st.bar_chart(bucket)

st.divider()
st.caption("Note: This dataset contains only year and time-of-day fields (no calendar date), so analysis is scoped to hourly and time-bucket patterns rather than daily/weekly trends.")

