import os
import requests
import psycopg
from dotenv import load_dotenv

CITIES = {
    "Pokhara": (28.2096, 83.9856),
    "Kathmandu": (27.7172, 85.3240),
    "Biratnagar": (26.4525, 87.2718),
}

def fetch_weather(lat, lon):
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
            "timezone": "Asia/Kathmandu",
            "forecast_days": 1,
        },
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["daily"]

load_dotenv()

with psycopg.connect(
    host="localhost",
    dbname="weather",
    user="postgres",
    password=os.getenv("DB_PASSWORD"),
) as conn:
    for city, (lat, lon) in CITIES.items():
        daily = fetch_weather(lat, lon)
        conn.execute(
            """
            INSERT INTO daily_weather (city, date, max_temp, min_temp, rain_mm)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (city, date) DO UPDATE SET
                max_temp = EXCLUDED.max_temp,
                min_temp = EXCLUDED.min_temp,
                rain_mm  = EXCLUDED.rain_mm
            """,
            (
                city,
                daily["time"][0],
                daily["temperature_2m_max"][0],
                daily["temperature_2m_min"][0],
                daily["precipitation_sum"][0],
            ),
        )
        print("Saved", city)