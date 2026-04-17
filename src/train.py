import pandas as pd
import numpy as np
import os

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

np.random.seed(42)

n = 800

df = pd.DataFrame({
    "Age": np.random.randint(22, 60, n),
    "Experience": np.random.randint(1, 30, n),
    "Salary": np.random.randint(30000, 150000, n),
    "Training_Hours": np.random.randint(5, 120, n),
    "Attendance": np.random.randint(50, 100, n),
    "Work_Hours": np.random.randint(6, 12, n)
})

# Performance logic (HR simulation)
def performance(row):
    score = (
        row["Experience"] * 2.5 +
        row["Training_Hours"] * 0.6 +
        row["Attendance"] * 0.4
    )

    if score > 90:
        return "High"
    elif score > 60:
        return "Medium"
    else:
        return "Low"

df["Performance"] = df.apply(performance, axis=1)

# Save dataset
file_path = "data/employee_data.csv"
df.to_csv(file_path, index=False)

print("✅ Dataset created successfully at:", file_path)
print(df.head())