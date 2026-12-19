import pandas as pd

df = pd.read_csv("data/raw_aqi.csv")
print("Pehle rows:", len(df))

# time ko sahi date-time format mein badlo
df["time"] = pd.to_datetime(df["time"])

# duplicate rows hatao
df = df.drop_duplicates()

# future ke forecast wale rows hatao (sirf ab tak ka asli data rakho)
df = df[df["time"] <= pd.Timestamp.now()]

# khaali values wali rows hatao
df = df.dropna(subset=["pm10", "pm2_5", "us_aqi"])

# analysis ke liye naye columns
df["date"] = df["time"].dt.date
df["hour"] = df["time"].dt.hour
df["weekday"] = df["time"].dt.day_name()

df.to_csv("data/clean_aqi.csv", index=False)
print("Baad ke rows:", len(df))
print(df.head())