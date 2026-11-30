
import pandas as pd
import numpy as np

# Create a sample student dataset
data = {
    "Student": ["A", "B", "C", "D", "E", "F"],
    "Maths": [85, 90, np.nan, 75, 80, np.nan],
    "Science": [78, np.nan, 88, 92, 85, 78],
    "Gender": ["Male", "Female", "Male", np.nan, "Female", "Male"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

# Mean imputation
df["Maths_Mean"] = df["Maths"].fillna(
    df["Maths"].mean()
)

# Median imputation
df["Maths_Median"] = df["Maths"].fillna(
    df["Maths"].median()
)

# Mode imputation
df["Gender_Mode"] = df["Gender"].fillna(
    df["Gender"].mode()[0]
)

# Drop rows containing missing values
df_dropped = df[["Student", "Maths", "Science", "Gender"]].dropna()

print("\nDataset after Imputation:")
print(df)

print("\nDataset after dropping missing values:")
print(df_dropped)
