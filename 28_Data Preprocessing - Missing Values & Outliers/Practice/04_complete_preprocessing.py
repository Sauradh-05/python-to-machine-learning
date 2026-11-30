
import pandas as pd
import numpy as np

# Create sample dataset
data = {
    "Student": ["A", "B", "C", "D", "E",
                "F", "G", "H", "I", "J"],
    "Marks": [55, 60, np.nan, 65, 68,
              70, 72, 75, 80, 150],
    "Attendance": [85, 90, 88, np.nan, 92,
                   80, 95, 87, 89, 91]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Step 1: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 2: Impute missing numerical values
df["Marks"] = df["Marks"].fillna(
    df["Marks"].median()
)

df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].median()
)

# Step 3: Detect outliers using IQR
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["Marks"] < lower) |
    (df["Marks"] > upper)
]

print("\nDetected Outliers:")
print(outliers)

# Step 4: Filter potential outliers
df_cleaned = df[
    (df["Marks"] >= lower) &
    (df["Marks"] <= upper)
].copy()

# Step 5: Final dataset
print("\nCleaned Dataset:")
print(df_cleaned)

print("\nRemaining Missing Values:")
print(df_cleaned.isnull().sum())
