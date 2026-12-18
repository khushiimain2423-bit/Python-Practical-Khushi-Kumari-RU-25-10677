import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(3)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = rng.integers(80000, 150000, 12)
expenses = rng.integers(50000, 100000, 12)
ad_spend = rng.integers(5000, 20000, 12)
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": revenue - expenses, "Ad_Spend": ad_spend})
df.to_csv("business_data.csv", index=False)

categories = {"Electronics": 420000, "Clothing": 310000, "Grocery": 280000,
              "Furniture": 190000, "Books": 120000}
order_values = rng.normal(1500, 400, 300)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard 2026", fontsize=18, fontweight="bold")

# (1) Line plot
ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", color="green", label="Revenue")
ax.plot(df["Month"], df["Expenses"], marker="s", color="red", linestyle="--", label="Expenses")
ax.set_title("Monthly Revenue vs Expenses")
ax.set_ylabel("Amount (Rs.)")
ax.yaxis.set_major_formatter(lambda x, _: f"{x/1000:.0f}K")
ax.legend(); ax.grid(alpha=0.4)

# (2) Scatter plot
ax = axes[0, 1]
ax.scatter(df["Ad_Spend"], df["Profit"], c="purple", s=80, alpha=0.7, label="Months")
ax.set_title("Ad Spend vs Profit")
ax.set_xlabel("Ad Spend (Rs.)"); ax.set_ylabel("Profit (Rs.)")
ax.legend(); ax.grid(alpha=0.4)

# (3) Bar chart
ax = axes[1, 0]
ax.bar(categories.keys(), categories.values(), color="#3498db", label="Sales")
ax.set_title("Category-wise Sales")
ax.set_ylabel("Sales (Rs.)")
ax.tick_params(axis="x", rotation=30)
ax.legend(); ax.grid(axis="y", alpha=0.4)

# (4) Histogram
ax = axes[1, 1]
ax.hist(order_values, bins=15, color="orange", edgecolor="black", label="Orders")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order Value (Rs.)"); ax.set_ylabel("Frequency")
ax.legend(); ax.grid(alpha=0.4)

plt.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=300)
print("Saved dashboard.png")
plt.show()