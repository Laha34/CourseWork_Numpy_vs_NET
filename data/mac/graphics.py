import json
import pandas as pd
import matplotlib.pyplot as plt
import os

BASE = os.path.dirname(__file__)  # папка де лежить graphics.py

with open(os.path.join(BASE, "results_python_full.json"), "r") as f:
    py_data = json.load(f)

with open(os.path.join(BASE, "mcdotnet.json"), "r") as f:
    net_data = json.load(f)


# ---- ПЕРЕТВОРЕННЯ У DATAFRAME ----
def to_df(data, source_name):
    rows = []
    for entry in data:
        stats = entry["Statistics"] if "Statistics" in entry else entry["statistics"]
        row = {"Method": entry["Method"], "Source": source_name}
        row.update(stats)
        rows.append(row)
    return pd.DataFrame(rows)

df_py = to_df(py_data, "Python")
df_net = to_df(net_data, ".NET")

df = pd.concat([df_py, df_net], ignore_index=True)

# ---- ЛИШЕ ПОТРІБНІ МЕТРИКИ ----
metrics = ["Mean", "Min", "Max", "StdDev", "Variance", "Median"]

# ---- ПІДПИСИ ОДИНИЦЬ ВИМІРЮВАННЯ ----
metric_labels = {
    "Mean": "Mean time of execution, sec",
    "Min": "Minimum execution time, sec",
    "Max": "Maximum execution time, sec",
    "StdDev": "Standard deviation of execution time, sec",
    "Variance": "Variance of execution time, sec²",
    "Median": "Median execution time, sec"
}

# ---- ПОБУДОВА ГРАФІКІВ ----
for metric in metrics:
    pivot = df.pivot(index="Method", columns="Source", values=metric)

    plt.figure(figsize=(12, 6))
    logy = True if metric == "Variance" else False  # Логарифмічна шкала тільки для Variance
    pivot.plot(kind="bar", figsize=(12, 6), logy=logy)
    
    plt.title(f"Comparison: {metric} (Python vs .NET)")
    plt.ylabel(metric_labels[metric])
    plt.xlabel("Method")
    plt.xticks(rotation=45)
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig(f"comparison_{metric.lower()}.png", dpi=200)
    plt.close()

print("Hotovo! Graphics saved in PNG.")
