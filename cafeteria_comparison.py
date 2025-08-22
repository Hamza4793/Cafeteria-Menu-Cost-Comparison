import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

# Calculate differences
df["Price_Diff"] = df["Cafeteria_Price"] - df["Market_Price"]
df["%_Diff"] = (df["Price_Diff"] / df["Market_Price"]) * 100

# Print results
print("Cafeteria Menu Cost Comparison:\n")
print(df)

# Highlight overpriced items
overpriced = df[df["Price_Diff"] > 0]
print("\nOverpriced Items:")
print(overpriced)

# Plot comparison
df.plot(x="Item", y=["Cafeteria_Price", "Market_Price"], kind="bar")
plt.title("Cafeteria vs Market Prices")
plt.ylabel("Price")
plt.savefig("price_comparison_chart.png")
plt.show()
