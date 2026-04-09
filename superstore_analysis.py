import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("superstore.csv")

# Clean column names
df.columns = df.columns.str.strip()

print("Columns:")
print(df.columns.tolist())

print("\nShape:")
print(df.shape)

print("\nPreview:")
print(df.head())

# Create a date label
df["period"] = df["year"].astype(str) + "-" + df["month"].astype(str)

# Summary stats
print("\nTotal Passengers:", df["passengers"].sum())
print("Average Passengers:", df["passengers"].mean())

# Yearly totals
yearly_passengers = df.groupby("year")["passengers"].sum()
print("\nPassengers by Year:")
print(yearly_passengers)

# Monthly averages
monthly_avg = df.groupby("month")["passengers"].mean()
print("\nAverage Passengers by Month:")
print(monthly_avg)

# Save summaries
yearly_passengers.to_csv("yearly_passengers_summary.csv")
monthly_avg.to_csv("monthly_average_passengers.csv")

# Plot 1: Yearly passengers
plt.figure(figsize=(8, 5))
yearly_passengers.plot(kind="line", marker="o")
plt.title("Yearly Passenger Totals")
plt.xlabel("Year")
plt.ylabel("Passengers")
plt.tight_layout()
plt.savefig("yearly_passengers.png")
plt.close()

# Plot 2: Monthly average passengers 
plt.figure(figsize=(8, 5))
monthly_avg.plot(kind="bar")
plt.title("Average passengers by Month")
plt.xlabel("Month")
plt.ylabel("Average passengers")
plt.tight_layout()
plt.savefig("monthly_avg_passengers.png")
plt.close()

print("\nFiles created:")
print("- yearly_passengers_summary.csv")
print("- monthly_average_passengers.csv")
print("- yearly_passengers.png")
print("- monthly_avg_passengers.png")

