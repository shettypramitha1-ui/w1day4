import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../week1day3/customers_cleaned.csv")

print("--- INFO ---")
print(df.info())
print("\n--- DESCRIBE ---")
print(df.describe())
print("\n--- MISSING ---")
print(df.isnull().sum())

# Plots
plt.figure(figsize=(6,4))
sns.histplot(df["MonthlyCharges"], kde=True)
plt.title("MonthlyCharges Distribution")
plt.savefig("monthly_charges_dist.png")
plt.close()

plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.close()

plt.figure(figsize=(6,4))
df["Contract"].value_counts().head(10).plot(kind="bar")
plt.title("Top Contract Types")
plt.savefig("top_contract.png")
plt.close()

print("\nPlots saved!")
print(df["Contract"].value_counts())