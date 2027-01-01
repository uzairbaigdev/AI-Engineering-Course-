"""Evaluate binary classification and regression predictions."""

import numpy as np

actual_values = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0]
predicted_values = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1]

actual_prices = [250000, 320000, 180000, 410000, 275000, 360000]
predicted_prices = [260000, 310000, 200000, 390000, 280000, 370000]


def calculate_confusion_counts(actual, predicted):
    """Return TP, TN, FP, and FN counts for binary labels (1 positive, 0 negative)."""
    if len(actual) != len(predicted):
        raise ValueError("Actual and predicted classification lists must have equal length.")
    if not actual:
        raise ValueError("Classification data must contain at least one record.")
    if any(value not in (0, 1) for value in actual + predicted):
        raise ValueError("Classification labels must be binary: 0 or 1.")

    true_positive = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
    true_negative = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
    false_positive = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    false_negative = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))
    return true_positive, true_negative, false_positive, false_negative


def calculate_accuracy(tp, tn, fp, fn):
    """Calculate (TP + TN) / (TP + TN + FP + FN), safely."""
    total = tp + tn + fp + fn
    return (tp + tn) / total if total else 0.0


def calculate_precision(tp, fp):
    """Calculate TP / (TP + FP), safely."""
    denominator = tp + fp
    return tp / denominator if denominator else 0.0


def calculate_recall(tp, fn):
    """Calculate TP / (TP + FN), safely."""
    denominator = tp + fn
    return tp / denominator if denominator else 0.0


def calculate_f1_score(precision, recall):
    """Calculate 2 * precision * recall / (precision + recall), safely."""
    denominator = precision + recall
    return 2 * precision * recall / denominator if denominator else 0.0


def calculate_regression_errors(actual, predicted):
    """Return MAE, MSE, and RMSE for equally sized numeric lists."""
    if len(actual) != len(predicted):
        raise ValueError("Actual and predicted price lists must have equal length.")
    if not actual:
        raise ValueError("Regression data must contain at least one record.")

    errors = np.array(actual, dtype=float) - np.array(predicted, dtype=float)
    mean_absolute_error = float(np.mean(np.abs(errors)))
    mean_squared_error = float(np.mean(errors ** 2))
    root_mean_squared_error = float(np.sqrt(mean_squared_error))
    return mean_absolute_error, mean_squared_error, root_mean_squared_error


def display_report(confusion_counts, metrics, regression_errors):
    """Print confusion counts and classification and regression metrics."""
    tp, tn, fp, fn = confusion_counts
    accuracy, precision, recall, f1_score = metrics
    mae, mse, rmse = regression_errors

    print("MODEL EVALUATION REPORT")
    print("=" * 28)
    print("Classification (1 = Positive, 0 = Negative)")
    print(f"True Positive (TP):  {tp}")
    print(f"True Negative (TN):  {tn}")
    print(f"False Positive (FP): {fp}")
    print(f"False Negative (FN): {fn}")
    print("\nConfusion matrix (rows = actual, columns = predicted):")
    print("                Predicted 0  Predicted 1")
    print(f"Actual 0:       {tn:11d}  {fp:11d}")
    print(f"Actual 1:       {fn:11d}  {tp:11d}")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-Score:  {f1_score:.4f}")
    print("\nRegression errors (price units):")
    print(f"MAE:  {mae:,.2f}")
    print(f"MSE:  {mse:,.2f}")
    print(f"RMSE: {rmse:,.2f}")


confusion_counts = calculate_confusion_counts(actual_values, predicted_values)
tp, tn, fp, fn = confusion_counts
accuracy = calculate_accuracy(tp, tn, fp, fn)
precision = calculate_precision(tp, fp)
recall = calculate_recall(tp, fn)
f1_score = calculate_f1_score(precision, recall)
regression_errors = calculate_regression_errors(actual_prices, predicted_prices)

display_report(
    confusion_counts,
    (accuracy, precision, recall, f1_score),
    regression_errors,
)

# Bonus: compare the manual metrics with scikit-learn when it is installed.
try:
    from sklearn.metrics import accuracy_score, f1_score as sklearn_f1_score
    from sklearn.metrics import precision_score, recall_score
except ImportError:
    print("\nScikit-learn comparison skipped: install it with 'py -m pip install scikit-learn'.")
else:
    sklearn_metrics = (
        accuracy_score(actual_values, predicted_values),
        precision_score(actual_values, predicted_values, zero_division=0),
        recall_score(actual_values, predicted_values, zero_division=0),
        sklearn_f1_score(actual_values, predicted_values, zero_division=0),
    )
    manual_metrics = (accuracy, precision, recall, f1_score)
    metric_names = ("Accuracy", "Precision", "Recall", "F1-Score")

    print("\nManual vs. scikit-learn comparison")
    for metric_name, manual_value, sklearn_value in zip(
        metric_names, manual_metrics, sklearn_metrics
    ):
        print(
            f"{metric_name}: manual={manual_value:.4f}, "
            f"scikit-learn={sklearn_value:.4f}, "
            f"match={np.isclose(manual_value, sklearn_value)}"
        )
