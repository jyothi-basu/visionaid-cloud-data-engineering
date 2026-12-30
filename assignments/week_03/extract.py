# Extract the current temperature for each city from cities.csv
# Calls the free Open-Meteo API. No key is needed.

# Imports
import pandas as pd
import requests
import json

# Main program
URL = "https://api.open-meteo.com/v1/forecast"
cities = pd.read_csv("cities.csv")
rows = []
for c in cities.itertuples():
    p = {"latitude": c.lat, "longitude": c.lon, "current": "temperature_2m"}
    r = requests.get(URL, params=p, timeout=30)
    r.raise_for_status()
    temp = r.json()["current"]["temperature_2m"]
    rows.append({"city": c.city, "temp_c": temp})

with open("weather.json", "w") as f:
    json.dump(rows, f, indent=2)

print(pd.read_json("weather.json"))