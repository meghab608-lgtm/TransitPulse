import pandas as pd
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

DATA_FILE = Path("data/processed/passenger_demand.csv")
MODEL_DIR = Path("artifacts")
MODEL_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

features = [
    "route_id",
    "hour",
    "is_weekend",
    "morning_peak",
    "evening_peak"
]

df["route_id"] = df["route_id"].str.replace("TP-", "").astype(int)

X = df[features]
y = df["passenger_count"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    max_depth=12
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

joblib.dump(model, MODEL_DIR / "demand_model.pkl")

print("Passenger demand model trained successfully!")
print(f"Mean Absolute Error: {mae:.2f}")
print(f"R2 Score: {r2:.3f}")
print("Model saved to artifacts/demand_model.pkl")
