import pandas as pd

# Load the dataset
data = pd.read_csv("../data/loan_data.csv")

print("=" * 50)
print("Dataset Shape")
print("=" * 50)
print(data.shape)

print("\n")

print("=" * 50)
print("Column Names")
print("=" * 50)
print(data.columns)

print("\n")

print("=" * 50)
print("Data Types")
print("=" * 50)
print(data.dtypes)

print("\n")

print("=" * 50)
print("Missing Values")
print("=" * 50)
print(data.isnull().sum())

print("\n")

print("=" * 50)
print("Default Flag Distribution")
print("=" * 50)
print(data["Default_Flag"].value_counts())