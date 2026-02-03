import pandas as pd
from sklearn.ensemble import IsolationForest

data = pd.read_csv("../data/disease_data.csv")

model = IsolationForest(contamination=0.1)
data["anomaly"] = model.fit_predict(data[["cases"]])

data.to_csv("anomaly_results.csv", index=False)
print("Anomaly detection completed")
