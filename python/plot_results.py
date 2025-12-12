import json
import matplotlib.pyplot as plt

with open("results/python_results.json") as f:
    py = json.load(f)
with open("results/dotnet_results.json") as f:
    net = json.load(f)

labels = list(py.keys())
py_vals = [py[k] for k in labels]
net_vals = [net[k] for k in labels]

x = range(len(labels))
plt.bar(x, py_vals, width=0.4, label="Python", align="center")
plt.bar(x, net_vals, width=0.4, label=".NET", align="edge")
plt.xticks(x, labels, rotation=45, ha="right")
plt.ylabel("Seconds")
plt.legend()
plt.tight_layout()
plt.savefig("results/comparison_plot.png")
