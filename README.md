# Weather Collector
Fetches today's forecast for Pokhara, Kathmandu and Biratnagar
from Open-Meteo and saves it to PostgreSQL.

Open-Meteo API -> fetch.py -> PostgreSQL

## How to run
1. Create a database called weather and run schema.sql in it
2. Create a .env file containing DB_PASSWORD=your_password
3. pip install -r requirements.txt
4. python fetch.py