CREATE TABLE daily_weather (
    city       TEXT,
    date       DATE,
    max_temp   REAL,
    min_temp   REAL,
    rain_mm    REAL,
    PRIMARY KEY (city, date)
);