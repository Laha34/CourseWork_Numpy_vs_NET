import numpy as np
import json
import time

# Дані
N = 10_000_000
a = np.arange(N, dtype=np.float64)
b = np.arange(N, dtype=np.float64)

# Методи
methods = {
    "Add": lambda: np.add(a, b),
    "Multiply": lambda: np.multiply(a, b),
    "Sqrt": lambda: np.sqrt(a),
    "Dot": lambda: np.dot(a, b),
    "Sin": lambda: np.sin(a),
    "Cos": lambda: np.cos(a),
    "Exp": lambda: np.exp(a),
    "Log": lambda: np.log(a + 1),
    "Sum": lambda: np.sum(a),
    "Mean": lambda: np.mean(a),
    "Std": lambda: np.std(a),
    "Var": lambda: np.var(a),
    "Max": lambda: np.max(a),
    "Min": lambda: np.min(a),
    "Sort": lambda: np.sort(a)
}

results = []

warmup_runs = 3
actual_runs = 10

for name, func in methods.items():
    measurements = []

    for _ in range(warmup_runs):
        func()

    for _ in range(actual_runs):
        start = time.time()
        func()
        end = time.time()
        measurements.append(int((end - start) * 1e9))  

    arr = np.array(measurements)

    stats = {
        "Mean": float(np.mean(arr)),
        "StdDev": float(np.std(arr)),
        "Variance": float(np.var(arr)),
        "Min": float(np.min(arr)),
        "Max": float(np.max(arr)),
        "Median": float(np.median(arr)),
    }

    results.append({
        "Method": name,
        "Statistics": stats,
        "Measurements": measurements
    })

# Запис у JSON у структурі максимально наближеній до BenchmarkDotNet
with open("results/results_python_full.json", "w") as f:
    json.dump(results, f, indent=2)

print("Python бенчмарки завершені. Результати у results_python_full.json")
