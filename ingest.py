import pandas as pd
from pymongo import MongoClient

client = MongoClient("mongodb://mongodb:27017")
db = client.disease_db

df = pd.read_csv("data/raw/disease_weekly.csv")

# Feature engineering
df["cases_per_100k"] = (df["disease_cases"] / 100000) * 100000
df.fillna(0, inplace=True)

db.raw_data.insert_many(df.to_dict("records"))

df.to_csv("data/processed/cleaned_data.csv", index=False)

print("✅ Data ingested & cleaned")
