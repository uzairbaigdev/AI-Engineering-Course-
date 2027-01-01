"""Clean a student dataset containing duplicates, missing, and invalid values."""

import pandas as pd

student_records = [
    {"name": "  ava johnson ", "age": 18, "exam_score": 82},
    {"name": "Liam Carter", "age": 19, "exam_score": 76},
    {"name": "MIA CHEN", "age": 17, "exam_score": 91},
    {"name": "Noah Patel", "age": 20, "exam_score": 105},  # Invalid score
    {"name": "  ava johnson ", "age": 18, "exam_score": 82},  # Duplicate
    {"name": "Sophia Garcia", "age": None, "exam_score": 88},
    {"name": "Ethan Brooks", "age": 21, "exam_score": None},
    {"name": "Olivia Reed", "age": 16, "exam_score": 73},  # Invalid age
    {"name": "Lucas Kim", "age": 22, "exam_score": 89},
    {"name": "Isabella Diaz", "age": 19, "exam_score": 94},
]

original_dataset = pd.DataFrame(student_records)
print("Original student dataset:")
print(original_dataset.to_string(index=False))
records_before = len(original_dataset)

# Normalize names before duplicate detection so spacing/case variants match.
cleaned_dataset = original_dataset.copy()
cleaned_dataset["name"] = (
    cleaned_dataset["name"].astype("string").str.strip().str.title()
)
cleaned_dataset = cleaned_dataset.drop_duplicates().copy()

# Fill missing ages with the median and exam scores with the mean.
cleaned_dataset["age"] = cleaned_dataset["age"].fillna(cleaned_dataset["age"].median())
cleaned_dataset["exam_score"] = cleaned_dataset["exam_score"].fillna(
    cleaned_dataset["exam_score"].mean()
)

# Keep plausible student ages and exam scores within the 0-100 range.
valid_records = (
    cleaned_dataset["age"].between(5, 100)
    & cleaned_dataset["exam_score"].between(0, 100)
    & cleaned_dataset["name"].notna()
    & cleaned_dataset["name"].ne("")
)
cleaned_dataset = cleaned_dataset.loc[valid_records].copy()
cleaned_dataset["age"] = cleaned_dataset["age"].astype(int)
cleaned_dataset["exam_score"] = cleaned_dataset["exam_score"].round(1)

print("\nCleaned student dataset:")
print(cleaned_dataset.to_string(index=False))
print(f"\nRecords before cleaning: {records_before}")
print(f"Records after cleaning:  {len(cleaned_dataset)}")
