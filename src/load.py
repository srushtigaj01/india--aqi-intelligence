import sqlite3
import pandas as pd

df = pd.read_csv("data/clean_aqi.csv")

conn = sqlite3.connect("data/aqi.db")
df.to_sql("air_quality", conn, if_exists="replace", index=False)

query = """
SELECT city,
       COUNT(*) AS total_rows,
       ROUND(AVG(us_aqi), 1) AS avg_aqi
FROM air_quality
GROUP BY city
ORDER BY avg_aqi DESC
"""
print(pd.read_sql(query, conn))
conn.close()