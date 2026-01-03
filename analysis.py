import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("student_data.csv")

# Attendance Percentage
df["Attendance_%"] = np.round(
    (df["Attended_Classes"] / df["Total_Classes"]) * 100, 2
)

# Total Marks
df["Total_Marks"] = df["Internal_Marks"] + df["External_Marks"]

# Performance Index (Weighted Formula)
df["Performance_Index"] = np.round(
    (0.5 * df["Total_Marks"]) + (0.5 * df["Attendance_%"]), 2
)

# Risk Classification
conditions = [
    df["Performance_Index"] >= 75,
    (df["Performance_Index"] >= 60) & (df["Performance_Index"] < 75),
    df["Performance_Index"] < 60
]

labels = ["Safe", "Medium Risk", "High Risk"]
df["Risk_Level"] = np.select(conditions, labels, default="Unknown")

print("\nFinal Student Analysis:\n")
print(df)

# 1. Risk Level Distribution
df["Risk_Level"].value_counts().plot(kind="bar")
plt.title("Student Risk Level Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Number of Students")
plt.show()

# 2. Attendance vs Performance
plt.scatter(df["Attendance_%"], df["Performance_Index"])
plt.xlabel("Attendance Percentage")
plt.ylabel("Performance Index")
plt.title("Attendance vs Performance")
plt.show()

# 3. Marks Comparison
df.set_index("Name")[["Internal_Marks", "External_Marks"]].plot(kind="bar")
plt.title("Internal vs External Marks")
plt.ylabel("Marks")
plt.show()
