# India Air Quality Intelligence

An end-to-end data project that tracks hourly air quality (US AQI) for five Indian cities: Nagpur, Pune, Mumbai, Delhi and Bengaluru.

**Live dashboard:** https://india-aqi-intellignce.streamlit.app/

## What it does
1. **Fetch** - pulls hourly PM10, PM2.5 and US AQI data from the Open-Meteo Air Quality API (`src/fetch.py`)
2. **Clean** - fixes data types, removes duplicates, future forecast rows and missing values, and adds date, hour and weekday columns (`src/clean.py`)
3. **Store** - loads the clean data into a SQLite database (`src/load.py`)
4. **Analyse** - answers business questions with SQL (`src/queries.py`)
5. **Visualise** - interactive Streamlit dashboard (`dashboard/app.py`)

## Tech stack
Python, Pandas, SQL (SQLite), Plotly, Streamlit, REST API

## Key findings (last ~30 days)
- Delhi and Mumbai had the worst single-hour AQI readings (265 and 262), while Nagpur had the lowest (163).
- Average AQI was higher on weekends (146.1) than on weekdays (137.1).

## Project structure
- `src/` - fetch, clean, load and query scripts
- `data/` - raw data, clean data and SQLite database
- `dashboard/` - Streamlit app

## Run it locally
pip install -r requirements.txt
python src/fetch.py
python src/clean.py
python src/load.py
python -m streamlit run dashboard/app.py

## Note
The data comes from model-based estimates, not ground sensors, and covers only about 30 days, so findings are indicative, not conclusive.
