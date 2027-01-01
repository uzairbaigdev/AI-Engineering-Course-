"""Engineer student features and standardize numerical model inputs."""

import pandas as pd
from sklearn.preprocessing import StandardScaler

student_data = {
    "name": [
        "Ava", "Liam", "Mia", "Noah", "Sophia", "Ethan", "Isabella", "Lucas", "Amir"
    ],
    "daily_study_hours": [1.5, 2.0, 3.5, 4.0, 2.5, 5.0, 3.0, 1.0, 4.5],
    "attendance": [72, 80, 95, 88, 67, 98, 76, 60, 91],
    "age": [18, 19, 18, 20, 17, 21, 19, 18, 20],
    "exam_score": [62, 70, 89, 85, 58, 96, 78, 51, 92],
}

original_dataset = pd.DataFrame(student_data)
print("Original student dataset:")
print(original_dataset.to_string(index=False))

engineered_dataset = original_dataset.copy()
engineered_dataset["weekly_study_hours"] = (
    engineered_dataset["daily_study_hours"] * 7
)
engineered_dataset["age_group"] = pd.cut(
    engineered_dataset["age"],
    bins=[0, 17, 19, float("inf")],
    labels=["Under 18", "18-19", "20+"],
    include_lowest=True,
)
engineered_dataset["attendance_status"] = engineered_dataset["attendance"].apply(
    lambda attendance: "Good" if attendance >= 75 else "Low"
)

feature_columns = ["daily_study_hours", "weekly_study_hours", "attendance", "age"]
target_column = "exam_score"
X = engineered_dataset[feature_columns]
y = engineered_dataset[target_column]

scaler = StandardScaler()
X_scaled = pd.DataFrame(
    scaler.fit_transform(X),
    columns=feature_columns,
    index=engineered_dataset.index,
)

engineered_dataset["daily_study_hours"] = X_scaled["daily_study_hours"]
engineered_dataset["weekly_study_hours"] = X_scaled["weekly_study_hours"]
engineered_dataset["attendance"] = X_scaled["attendance"]
engineered_dataset["age"] = X_scaled["age"]

print("\nEngineered dataset (numerical features standardized):")
print(engineered_dataset.to_string(index=False))
print("\nSelected standardized features (X):")
print(X_scaled.to_string(index=False))
print("\nTarget (y):")
print(y.to_string(index=False))
print(f"\nSelected feature columns: {feature_columns}")
print(f"Target column: {target_column}")
