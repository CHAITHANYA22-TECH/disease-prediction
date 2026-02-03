import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

data = pd.read_csv("../data/disease_data.csv")

X = data[["rainfall", "temperature", "population"]]
y = data["cases"]

model = RandomForestRegressor()
model.fit(X, y)

joblib.dump(model, "rf_model.pkl")
print("Random Forest model trained")
