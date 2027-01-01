"""Supervised learning examples using labeled data."""

labeled_examples = [
    {"features": {"message_has_link": True, "sender_known": False, "urgent_words": 3}, "label": "spam"},
    {"features": {"message_has_link": False, "sender_known": True, "urgent_words": 0}, "label": "not spam"},
    {"features": {"message_has_link": True, "sender_known": True, "urgent_words": 1}, "label": "not spam"},
    {"features": {"message_has_link": False, "sender_known": False, "urgent_words": 2}, "label": "spam"},
    {"features": {"message_has_link": True, "sender_known": False, "urgent_words": 0}, "label": "spam"},
]

classification_example = "An email spam filter predicts a category such as spam or not spam."
regression_example = "A home-price model predicts a numeric sale price from features such as size and location."

print("Labeled training examples (features and correct labels):")
for index, example in enumerate(labeled_examples, start=1):
    print(f"Example {index}: features={example['features']}, label={example['label']}")

print("\nClassification example:")
print(classification_example)

print("\nRegression example:")
print(regression_example)

print("\nDifference:")
print("Classification predicts a discrete category or class label.")
print("Regression predicts a continuous numeric value.")
