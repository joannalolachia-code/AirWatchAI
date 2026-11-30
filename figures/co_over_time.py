import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("clean_dataJoanna(1).csv")

# Convert Datetime column
df["Datetime"] = pd.to_datetime(df["Datetime"])

# Plot CO levels
plt.figure(figsize=(12,6))
plt.plot(df["Datetime"], df["CO(GT)"], color="blue")

plt.title("Carbon Monoxide Levels Over Time")
plt.xlabel("Date")
plt.ylabel("CO(GT)")
plt.grid(True)

plt.tight_layout()

plt.savefig("co_over_time.png")

plt.show()
