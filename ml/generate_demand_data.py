import pandas as pd
import numpy as np

np.random.seed(42)

routes = [
    "TP-001",
    "TP-002",
    "TP-003",
    "TP-004",
    "TP-005",
    "TP-006"
]

records = []

for route in routes:
    for day in range(1, 61):
        for hour in range(6, 23):
            is_weekend = 1 if day % 7 in [0, 6] else 0

            morning_peak = 1 if 7 <= hour <= 10 else 0
            evening_peak = 1 if 17 <= hour <= 20 else 0

            base_demand = 45

            demand = (
                base_demand
                + morning_peak * 65
                + evening_peak * 75
                - is_weekend * 15
                + np.random.normal(0, 12)
            )

            route_factor = routes.index(route) * 5
            demand += route_factor

            records.append({
                "route_id": route,
                "day": day,
                "hour": hour,
                "is_weekend": is_weekend,
                "morning_peak": morning_peak,
                "evening_peak": evening_peak,
                "passenger_count": max(0, round(demand))
            })

df = pd.DataFrame(records)

df.to_csv("data/processed/passenger_demand.csv", index=False)

print("Passenger demand dataset created successfully!")
print("Total records:", len(df))
print(df.head())
