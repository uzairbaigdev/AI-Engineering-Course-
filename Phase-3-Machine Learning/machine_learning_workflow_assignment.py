"""Train and evaluate a linear regression model for exam scores."""

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# Each row contains study hours; the matching score is the target value.
study_hours = [[1], [1.5], [2], [2.5], [3], [3.5], [4], [4.5], [5], [5.5], [6], [7]]
exam_scores = [48, 52, 57, 61, 65, 70, 74, 78, 83, 86, 91, 96]

X_train, X_test, y_train, y_test = train_test_split(
    study_hours,
    exam_scores,
    test_size=0.25,
    random_state=42,
)

model = LinearRegression()
model.fit(X_train, y_train)

predicted_scores = model.predict(X_test)
mae = mean_absolute_error(y_test, predicted_scores)

print("Student Exam Score Prediction")
print(f"Training samples: {len(X_train)}")
print(f"Testing samples: {len(X_test)}")
print("\nActual and predicted test scores:")
for actual, predicted in zip(y_test, predicted_scores):
    print(f"Actual: {actual:5.1f} | Predicted: {predicted:5.1f}")

print(f"\nMean Absolute Error (MAE): {mae:.2f} points")

new_student_hours = [[6]]
new_student_prediction = model.predict(new_student_hours)[0]
print(
    "Predicted exam score for a student studying 6 hours: "
    f"{new_student_prediction:.1f}"
)
