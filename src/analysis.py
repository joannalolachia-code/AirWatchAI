import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("clean_dataJoanna.csv")

# Basic information
print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nSummary Statistics:")
print(df.describe())

# Histogram of CO levels
plt.figure(figsize=(8,5))
plt.hist(df["CO(GT)"], bins=20)
plt.title("Distribution of CO Levels")
plt.xlabel("CO(GT)")
plt.ylabel("Frequency")
plt.savefig("co_histogram.png")

print("Analysis Complete")
