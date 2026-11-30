
import pandas as pd
import numpy as np

# Sample student marks
data = {
    "Student": ["A", "B", "C", "D", "E",
                "F", "G", "H", "I", "J"],
    "Marks": [55, 60, 62, 65, 68,
              70, 72, 75, 80, 150]
}

df = pd.DataFrame(data)

# Calculate mean and standard deviation
mean = df["Marks"].mean()
std = df["Marks"].std(ddof=0)

# Calculate Z-score
df["Z_Score"] = (df["Marks"] - mean) / std

# Identify potential outliers
outliers = df[df["Z_Score"].abs() > 3]

print("Mean:", mean)
print("Standard Deviation:", std)

print("\nDataset with Z-scores:")
print(df)

print("\nPotential Outliers:")
print(outliers)
