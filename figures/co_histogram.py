import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("clean_dataJoanna(1).csv")

plt.figure(figsize=(8,5))

plt.hist(
    df["CO(GT)"],
    bins=25,
    color="green",
    edgecolor="black"
)

plt.title("Distribution of CO Concentration")
plt.xlabel("CO(GT)")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("co_histogram.png")

plt.show()
