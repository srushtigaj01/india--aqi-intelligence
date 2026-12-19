import sqlite3
import pandas as pd

conn = sqlite3.connect("data/aqi.db")

def run(title, query):
    print("\n=== " + title + " ===")
    print(pd.read_sql(query, conn).to_string(index=False))

run("1. Most polluted cities (average AQI)", """
SELECT city, ROUND(AVG(us_aqi), 1) AS avg_aqi
FROM air_quality
GROUP BY city
ORDER BY avg_aqi DESC
""")

run("2. Hours with the highest pollution (all cities)", """
SELECT hour, ROUND(AVG(us_aqi), 1) AS avg_aqi
FROM air_quality
GROUP BY hour
ORDER BY avg_aqi DESC
LIMIT 5
""")

run("3. Hours with the highest pollution in Nagpur", """
SELECT hour, ROUND(AVG(us_aqi), 1) AS avg_aqi
FROM air_quality
WHERE city = 'Nagpur'
GROUP BY hour
ORDER BY avg_aqi DESC
LIMIT 5
""")

run("4. Weekday vs weekend (average AQI)", """
SELECT CASE WHEN weekday IN ('Saturday', 'Sunday')
            THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       ROUND(AVG(us_aqi), 1) AS avg_aqi
FROM air_quality
GROUP BY day_type
""")

run("5. Worst AQI recorded in each city", """
SELECT city, MAX(us_aqi) AS worst_aqi
FROM air_quality
GROUP BY city
ORDER BY worst_aqi DESC
""")

conn.close()