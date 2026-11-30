
import pandas as pd

# Sample student marks
data = {
    "Student": ["A", "B", "C", "D", "E",
                "F", "G", "H", "I", "J"],
    "Marks": [55, 60, 62, 65, 68,
              70, 72, 75, 80, 150]
}

df = pd.DataFrame(data)

# Calculate Q1 and Q3
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

# Calculate IQR
IQR = Q3 - Q1

# Calculate lower and upper limits
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

# Identify outliers
outliers = df[
    (df["Marks"] < lower_limit) |
    (df["Marks"] > upper_limit)
]

print("\nDetected Outliers:")
print(outliers)

# Filter outliers
df_filtered = df[
    (df["Marks"] >= lower_limit) &
    (df["Marks"] <= upper_limit)
]

print("\nDataset after removing outliers:")
print(df_filtered)
