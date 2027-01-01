"""Explore a student dataset, its features, and its target values."""

student_dataset = [
    {"name": "Ava", "age": 18, "study_hours": 2.5, "attendance_percentage": 92, "exam_score": 78},
    {"name": "Noah", "age": 19, "study_hours": 4.0, "attendance_percentage": 96, "exam_score": 88},
    {"name": "Mia", "age": 18, "study_hours": 1.5, "attendance_percentage": 81, "exam_score": 68},
    {"name": "Liam", "age": 20, "study_hours": 5.0, "attendance_percentage": 98, "exam_score": 94},
    {"name": "Sophia", "age": 19, "study_hours": 3.0, "attendance_percentage": 89, "exam_score": 80},
    {"name": "Ethan", "age": 21, "study_hours": 2.0, "attendance_percentage": 85, "exam_score": 72},
]

feature_names = ["age", "study_hours", "attendance_percentage"]
target_name = "exam_score"


def extract_features_and_target(dataset, features, target):
    """Return X feature rows and y target values from student records."""
    feature_rows = []
    target_values = []

    for student in dataset:
        feature_rows.append([student[feature] for feature in features])
        target_values.append(student[target])

    return feature_rows, target_values


def calculate_average_score(dataset):
    """Return the arithmetic mean of exam scores in the dataset."""
    if not dataset:
        return 0
    return sum(student["exam_score"] for student in dataset) / len(dataset)


X, y = extract_features_and_target(student_dataset, feature_names, target_name)
average_exam_score = calculate_average_score(student_dataset)

print(f"Total number of samples: {len(student_dataset)}")
print("\nDataset records:")
for student in student_dataset:
    print(student)

print(f"\nFeature columns (X): {feature_names}")
print("Feature values (X):")
for feature_row in X:
    print(feature_row)

print(f"\nTarget column (y): {target_name}")
print(f"Target values (y): {y}")
print(f"\nAverage exam score: {average_exam_score:.2f}")
