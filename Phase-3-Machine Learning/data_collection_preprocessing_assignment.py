"""Collect and preprocess student data with Pandas and scikit-learn."""

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

# The missing study-hours value demonstrates numeric imputation.
student_data = {
    "study_hours": [2.0, 3.5, None, 5.0, 1.5, 4.0, 6.0],
    "attendance": [78, 85, 92, 96, 70, 88, 99],
    "exam_score": [62, 74, 88, 95, 55, 81, 98],
}
student_dataset = pd.DataFrame(student_data)

print("Original student dataset:")
print(student_dataset.to_string(index=False))

# Save the original records, preserving the missing value as an empty CSV cell.
csv_file_name = "student_dataset.csv"
student_dataset.to_csv(csv_file_name, index=False)

feature_columns = ["study_hours", "attendance"]
target_column = "exam_score"
X = student_dataset[feature_columns]
y = student_dataset[target_column]

# Replace missing feature values with the mean of their respective columns.
imputer = SimpleImputer(strategy="mean")
X_imputed_values = imputer.fit_transform(X)
X_imputed = pd.DataFrame(X_imputed_values, columns=feature_columns)

# Standardize the imputed features to zero mean and unit variance.
scaler = StandardScaler()
X_scaled_values = scaler.fit_transform(X_imputed)
X_preprocessed = pd.DataFrame(X_scaled_values, columns=feature_columns)

print("\nFeatures (X) after imputation and standardization:")
print(X_preprocessed.to_string(index=False))
print("\nTarget (y):")
print(y.to_string(index=False))

preprocessed_dataset = X_preprocessed.copy()
preprocessed_dataset[target_column] = y.reset_index(drop=True)
print("\nPreprocessed dataset (scaled features and original target):")
print(preprocessed_dataset.to_string(index=False))
print(f"\nOriginal dataset saved to: {csv_file_name}")
