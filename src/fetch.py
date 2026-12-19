import os
import requests
import pandas as pd

CITIES = {
    "Nagpur": (21.1458, 79.0882),
    "Pune": (18.5204, 73.8567),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946),
}

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

def fetch_city(city, lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm10,pm2_5,us_aqi",
        "past_days": 30,
        "timezone": "Asia/Kolkata",
    }
    r = requests.get(URL, params=params, timeout=30)
    r.raise_for_status()
    df = pd.DataFrame(r.json()["hourly"])
    df["city"] = city
    return df

def fetch_all():
    frames = [fetch_city(c, lat, lon) for c, (lat, lon) in CITIES.items()]
    return pd.concat(frames, ignore_index=True)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = fetch_all()
    df.to_csv("data/raw_aqi.csv", index=False)
    print(df.shape)
    print(df.head())