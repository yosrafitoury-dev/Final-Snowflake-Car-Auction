import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark import functions as F

st.set_page_config(page_title="Used Car Auction Dashboard", layout="wide")
st.title("Used Car Auction Prices Dashboard")
st.caption("Interactive exploration of cleaned auction listings from CARS_DB.RAW.CARS_CLEAN")

session = get_active_session()
df = session.table("CARS_DB.RAW.CARS_CLEAN")

# Sidebar filters
st.sidebar.header("Filters")
makes_rows = (
    df.filter(F.col("make") != "unknown")
    .select("make")
    .distinct()
    .order_by("make")
    .limit(50)
    .collect()
)
make_options = ["All"] + [r["MAKE"] for r in makes_rows if r["MAKE"]]
selected_make = st.sidebar.selectbox("Vehicle Make", make_options)

year_bounds = df.select(F.min("year").alias("min_y"), F.max("year").alias("max_y")).collect()[0]
min_year = int(year_bounds["MIN_Y"]) if year_bounds["MIN_Y"] else 1990
max_year = int(year_bounds["MAX_Y"]) if year_bounds["MAX_Y"] else 2025
selected_years = st.sidebar.slider("Model Year Range", min_year, max_year, (min_year, max_year))

filtered_df = df.filter(
    (F.col("year") >= selected_years[0]) & (F.col("year") <= selected_years[1])
)
if selected_make != "All":
    filtered_df = filtered_df.filter(F.col("make") == selected_make)

# KPI metrics
kpi_row = filtered_df.agg(
    F.count("*").alias("total_cars"),
    F.avg("sellingprice").alias("avg_price"),
    F.avg("odometer").alias("avg_odometer"),
).collect()[0]

c1, c2, c3 = st.columns(3)
c1.metric("Total Listings", f"{int(kpi_row['TOTAL_CARS'] or 0):,}")
c2.metric("Average Selling Price", f"${float(kpi_row['AVG_PRICE'] or 0):,.2f}")
c3.metric("Average Odometer", f"{float(kpi_row['AVG_ODOMETER'] or 0):,.0f} mi")

# Chart 1: Average Selling Price by Make (Top 10)
st.subheader("Average Selling Price by Make (Top 10)")
by_make_pd = (
    filtered_df.filter(F.col("make") != "unknown")
    .group_by("make")
    .agg(F.round(F.avg("sellingprice"), 2).alias("avg_price"))
    .order_by(F.col("avg_price").desc())
    .limit(10)
    .to_pandas()
    .set_index("MAKE")
)
st.bar_chart(by_make_pd["AVG_PRICE"])

# Chart 2: Average Selling Price by Model Year
st.subheader("Average Selling Price by Model Year")
by_year_pd = (
    filtered_df.group_by("year")
    .agg(F.round(F.avg("sellingprice"), 2).alias("avg_price"))
    .order_by("year")
    .to_pandas()
    .set_index("YEAR")
)
st.line_chart(by_year_pd["AVG_PRICE"])
