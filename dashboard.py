import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Load CSV
df = pd.read_csv("sales.csv")

# 2️⃣ Calculate Profit
df["Profit"] = df["Quantity"] * (df["UnitPrice"] - df["Cost"])

# 3️⃣ Monthly Profit
df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M").astype(str)
monthly = df.groupby("Month")["Profit"].sum()

# 4️⃣ Profit by Region
region = df.groupby("Region")["Profit"].sum()

# 5️⃣ Create a single figure with 2 subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14,5), facecolor="#EDE5E8EE")

# Line chart for monthly profit
ax1.plot(monthly.index, monthly.values, marker="o", color="green")
ax1.set_title("Monthly Profit")
ax1.set_xlabel("Month")
ax1.set_ylabel("Profit")
ax1.tick_params(axis='x', rotation=45)

# Bar chart for region profit
ax2.bar(region.index, region.values, color="skyblue")
ax2.set_title("Profit by Region")
ax2.set_ylabel("Profit")
ax2.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

# 6️⃣ Top Products by Quantity
top_products = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
print("\nTop Products by Quantity:\n", top_products)




