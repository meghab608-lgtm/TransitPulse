from pathlib import Path
import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "artifacts" / "demand_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_demand(route_id, hour, is_weekend):
    morning_peak = 1 if 7 <= hour <= 10 else 0
    evening_peak = 1 if 17 <= hour <= 20 else 0

    route_number = int(route_id.replace("TP-", ""))

    features = pd.DataFrame([{
        "route_id": route_number,
        "hour": hour,
        "is_weekend": int(is_weekend),
        "morning_peak": morning_peak,
        "evening_peak": evening_peak
    }])

    prediction = model.predict(features)[0]

    return {
        "route_id": route_id,
        "hour": hour,
        "predicted_passengers": max(0, round(prediction)),
        "demand_level": (
            "High" if prediction >= 130
            else "Moderate" if prediction >= 80
            else "Low"
        ),
        "data_source": "Synthetic training data"
    }
