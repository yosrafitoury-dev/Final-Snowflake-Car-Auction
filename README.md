# MADSC102 — Used Car Auction Prices Analytics (SnowflakeDB)

Big data analytics project built in **SnowflakeDB** using the Kaggle **Used Car Auction Prices** (`car_prices.csv`) dataset.

## Dataset
- **Source**: Kaggle — *Used Car Auction Prices* (`car_prices.csv`). The raw CSV is not uploaded to this repository; download it from Kaggle to reproduce raw ingestion.
- **Snowflake Tables**:
  - Raw table: `CARS_DB.RAW.CARS_RAW`
  - Cleaned table: `CARS_DB.RAW.CARS_CLEAN` (558,783 rows)

## Files in This Repository
- `clean_cars.ipynb`: Snowpark Python notebook for data cleaning, saving `CARS_CLEAN`, exploratory analysis, top-10 make visualization, and Markdown insights.
- `Setup.sql`: Snowflake setup and analytical SQL queries on `CARS_DB.RAW.CARS_CLEAN` (by make and by year).
- `streamlit_app.py`: Interactive Streamlit dashboard connected to `CARS_DB.RAW.CARS_CLEAN` with sidebar filters, KPIs, and two charts.

## Key Insights
- High-volume makes such as Ford, Chevrolet, Nissan, and Toyota appear frequently with lower average prices, while luxury makes like BMW have higher average selling prices among top-listed makes.
- Average selling prices and odometer readings vary across makes and model years, which can be explored dynamically in the Streamlit dashboard.

## How to Run
1. Load `car_prices.csv` into `CARS_DB.RAW.CARS_RAW` in Snowflake.
2. Run `clean_cars.ipynb` to create `CARS_DB.RAW.CARS_CLEAN` and view exploratory results.
3. Run the queries in `Setup.sql` against `CARS_DB.RAW.CARS_CLEAN`.
4. Open and run `streamlit_app.py` as a Streamlit app in Snowflake.
