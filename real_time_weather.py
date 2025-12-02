# dedupe_weather_csv.py
import pandas as pd

infile = "data/weather_log.csv"
try:
    df = pd.read_csv(infile, parse_dates=["timestamp"])
except FileNotFoundError:
    print("No CSV found at", infile)
    raise SystemExit(0)

# Normalize description and keep first occurrence of each (temp, desc)
df["weather_desc_clean"] = df["weather_desc"].astype(str).str.strip().str.lower()
df_clean = df.drop_duplicates(subset=["temp_c", "weather_desc_clean"], keep="first").drop(columns=["weather_desc_clean"])

df_clean.to_csv(infile, index=False)
print("Dedup complete — rows now:", len(df_clean))
