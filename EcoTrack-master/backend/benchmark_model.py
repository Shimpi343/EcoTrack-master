
import time
import joblib
import pandas as pd
import numpy as np

# Load the trained model
model = joblib.load("co2_model.pkl")

# Sample input using your model's six features
sample = pd.DataFrame([{
    "travel_km": 10.0,
    "electricity_kwh": 5.0,
    "ac_hours": 2.0,
    "fan_hours": 6.0,
    "diet_type": 1,
    "vehicle_type": 2
}])

# Warm-up
for _ in range(10):
    model.predict(sample)

# Benchmark
times = []

for _ in range(1000):
    start = time.perf_counter()
    model.predict(sample)
    end = time.perf_counter()

    times.append((end - start) * 1000)

print("ML MODEL PERFORMANCE")
print("--------------------")
print(f"Average: {np.mean(times):.4f} ms")
print(f"Median:  {np.median(times):.4f} ms")
print(f"P95:     {np.percentile(times, 95):.4f} ms")
print(f"Minimum: {np.min(times):.4f} ms")