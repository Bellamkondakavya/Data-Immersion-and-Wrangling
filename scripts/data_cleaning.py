import pandas as pd
import numpy as np

df = pd.read_csv("Sales_Dataset.csv")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

duplicates = df.duplicated().sum()
print(f"\nDuplicate Rows: {duplicates}")

df = df.drop_duplicates()

numerical_columns = df.select_dtypes(include=["int64", "float64"]).columns

for column in numerical_columns:
    df[column].fillna(df[column].median(), inplace=True)

categorical_columns = df.select_dtypes(include=["object"]).columns

for column in categorical_columns:
    df[column].fillna(df[column].mode()[0], inplace=True)


df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

for column in df.columns:
    if "date" in column:
        df[column] = pd.to_datetime(df[column], errors="coerce")


print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

df.to_csv("Cleaned_Sales_Dataset.csv", index=False)

print("\n===================================")
print("Data Cleaning Completed Successfully")
print("Cleaned dataset saved as:")
print("Cleaned_Sales_Dataset.csv")
print("===================================")