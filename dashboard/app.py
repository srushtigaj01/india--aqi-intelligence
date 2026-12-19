import sqlite3

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="India AQI Intelligence", layout="wide")
st.title("India Air Quality Intelligence")
st.caption(
    "Hourly US AQI for 5 Indian cities. "
    "Source: Open-Meteo Air Quality API (model-based estimates, not ground sensors)."
)


@st.cache_data
def load_data():
    conn = sqlite3.connect("data/aqi.db")
    df = pd.read_sql("SELECT * FROM air_quality", conn)
    conn.close()
    df["time"] = pd.to_datetime(df["time"])
    return df


df = load_data()

all_cities = sorted(df["city"].unique())
cities = st.sidebar.multiselect("Cities", all_cities, default=all_cities)
data = df[df["city"].isin(cities)]

col1, col2, col3 = st.columns(3)
col1.metric("Average AQI", round(data["us_aqi"].mean(), 1))
col2.metric("Worst AQI", int(data["us_aqi"].max()))
col3.metric("Rows analysed", len(data))

st.subheader("Average AQI by city")
avg_city = (
    data.groupby("city", as_index=False)["us_aqi"]
    .mean()
    .sort_values("us_aqi", ascending=False)
)
st.plotly_chart(
    px.bar(avg_city, x="city", y="us_aqi", labels={"us_aqi": "Average AQI"})
)

st.subheader("AQI trend over time")
daily = data.groupby(["date", "city"], as_index=False)["us_aqi"].mean()
st.plotly_chart(px.line(daily, x="date", y="us_aqi", color="city"))

st.subheader("Average AQI by hour of day")
hourly = data.groupby(["hour", "city"], as_index=False)["us_aqi"].mean()
st.plotly_chart(px.line(hourly, x="hour", y="us_aqi", color="city"))