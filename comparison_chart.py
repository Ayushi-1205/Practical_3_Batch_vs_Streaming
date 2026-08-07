import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("performance_report.csv")

plt.figure(figsize=(8,5))

plt.bar(df["Metric"], [5, 9, 6, 3, 4], label="Batch")
plt.bar(df["Metric"], [9, 7, 9, 8, 9], alpha=0.6, label="Streaming")

plt.title("Batch vs Streaming Comparison")
plt.ylabel("Relative Score")
plt.legend()

plt.savefig("comparison_chart.png")
plt.show()