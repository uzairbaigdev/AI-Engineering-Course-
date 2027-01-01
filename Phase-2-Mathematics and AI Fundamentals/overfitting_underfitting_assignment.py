"""Evaluate model fit, compare models, and demonstrate regularization."""

models = {
    "Model A": {"training_accuracy": 55, "validation_accuracy": 53},
    "Model B": {"training_accuracy": 92, "validation_accuracy": 90},
    "Model C": {"training_accuracy": 98, "validation_accuracy": 70},
    "Model D": {"training_accuracy": 78, "validation_accuracy": 74},
    "Model E": {"training_accuracy": 68, "validation_accuracy": 64},
}


def calculate_performance_difference(training_accuracy, validation_accuracy):
    """Return the absolute gap between training and validation accuracy."""
    return abs(training_accuracy - validation_accuracy)


def evaluate_model(training_accuracy, validation_accuracy):
    """Classify a model using the assignment's simplified fit rules."""
    difference = calculate_performance_difference(
        training_accuracy, validation_accuracy
    )

    if training_accuracy < 70 and validation_accuracy < 70:
        return "Underfitting"
    if training_accuracy > 85 and difference > 15:
        return "Overfitting"
    return "Good fitting"


def recommend_improvement(evaluation):
    """Return a suggested next step for the model's evaluation category."""
    recommendations = {
        "Underfitting": "Increase model complexity or add useful features.",
        "Overfitting": "Apply regularization or collect more representative data.",
        "Good fitting": "Continue evaluating generalization on unseen data.",
    }
    return recommendations[evaluation]


def display_model_report(model_name, performance):
    """Display performance measurements and evaluation for one model."""
    training = performance["training_accuracy"]
    validation = performance["validation_accuracy"]
    difference = calculate_performance_difference(training, validation)
    evaluation = evaluate_model(training, validation)

    print(f"{model_name}")
    print(f"  Training accuracy:   {training:.1f}%")
    print(f"  Validation accuracy: {validation:.1f}%")
    print(f"  Performance gap:     {difference:.1f} percentage points")
    print(f"  Evaluation:          {evaluation}")
    print(f"  Recommendation:      {recommend_improvement(evaluation)}")
    return evaluation


print("MODEL PERFORMANCE REPORT")
print("=" * 25)
evaluations = {}
for model_name, performance in models.items():
    evaluations[model_name] = display_model_report(model_name, performance)

highest_training_model = max(
    models, key=lambda name: models[name]["training_accuracy"]
)
highest_validation_model = max(
    models, key=lambda name: models[name]["validation_accuracy"]
)
largest_gap_model = max(
    models,
    key=lambda name: calculate_performance_difference(
        models[name]["training_accuracy"], models[name]["validation_accuracy"]
    ),
)

print("\nMODEL COMPARISON")
print("=" * 16)
print(
    f"Highest training accuracy: {highest_training_model} "
    f"({models[highest_training_model]['training_accuracy']}%)"
)
print(
    f"Highest validation accuracy: {highest_validation_model} "
    f"({models[highest_validation_model]['validation_accuracy']}%)"
)
print(
    f"Largest performance gap: {largest_gap_model} "
    f"({calculate_performance_difference(models[largest_gap_model]['training_accuracy'], models[largest_gap_model]['validation_accuracy']):.1f} percentage points)"
)
print(f"Underfitted models: {sum(result == 'Underfitting' for result in evaluations.values())}")
print(f"Overfitted models: {sum(result == 'Overfitting' for result in evaluations.values())}")
print(f"Well-fitted models: {sum(result == 'Good fitting' for result in evaluations.values())}")

regularization_demo = {
    "original_training_accuracy": 98,
    "original_validation_accuracy": 70,
    "training_accuracy_after_regularization": 90,
    "validation_accuracy_after_regularization": 84,
}

training_change = (
    regularization_demo["training_accuracy_after_regularization"]
    - regularization_demo["original_training_accuracy"]
)
validation_change = (
    regularization_demo["validation_accuracy_after_regularization"]
    - regularization_demo["original_validation_accuracy"]
)

print("\nREGULARIZATION DEMONSTRATION")
print("=" * 29)
print(f"Original training accuracy: {regularization_demo['original_training_accuracy']}%")
print(f"Original validation accuracy: {regularization_demo['original_validation_accuracy']}%")
print(
    "Training accuracy after regularization: "
    f"{regularization_demo['training_accuracy_after_regularization']}%"
)
print(
    "Validation accuracy after regularization: "
    f"{regularization_demo['validation_accuracy_after_regularization']}%"
)
print(f"Training accuracy change: {training_change:+.1f} percentage points")
print(f"Validation accuracy change: {validation_change:+.1f} percentage points")
if validation_change > 0:
    print("Validation performance improved after regularization in this simulation.")
elif validation_change < 0:
    print("Validation performance decreased after regularization in this simulation.")
else:
    print("Validation performance stayed the same in this simulation.")
