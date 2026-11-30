import pandas as pd

df = pd.read_csv("clean_dataJoanna(1).csv")

print("FIRST 5 ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nSUMMARY STATISTICS")
print(df.describe())

print("\nAnalysis Complete!")
