"""Learn a simple numerical relationship and use it for inference."""


def train_model(training_dataset):
    """Learn a linear model y = slope * x + intercept from paired examples.

    The slope is estimated from the first and last training examples, then the
    intercept is averaged across all examples. This simple method is intended
    to demonstrate training and inference without machine-learning libraries.
    """
    if len(training_dataset) < 2:
        raise ValueError("Training requires at least two examples.")

    first_input = training_dataset[0]["input"]
    last_input = training_dataset[-1]["input"]
    input_difference = last_input - first_input
    if input_difference == 0:
        raise ValueError("The first and last training inputs must differ.")

    first_output = training_dataset[0]["expected_output"]
    last_output = training_dataset[-1]["expected_output"]
    slope = (last_output - first_output) / input_difference

    intercept = sum(
        example["expected_output"] - slope * example["input"]
        for example in training_dataset
    ) / len(training_dataset)

    return {"slope": slope, "intercept": intercept}


def inference(model, new_input):
    """Predict an output for new_input using the learned linear model."""
    return model["slope"] * new_input + model["intercept"]


training_dataset = [
    {"input": 1, "expected_output": 3},
    {"input": 2, "expected_output": 5},
    {"input": 3, "expected_output": 7},
    {"input": 4, "expected_output": 9},
    {"input": 5, "expected_output": 11},
]

learned_model = train_model(training_dataset)
test_inputs = [6, 8]

print("Simple AI Training and Inference")
print(f"Training examples: {len(training_dataset)}")
print(f"Learned slope: {learned_model['slope']:.2f}")
print(f"Learned intercept: {learned_model['intercept']:.2f}")
print(f"Learned relationship: output = {learned_model['slope']:.2f} * input + {learned_model['intercept']:.2f}")

print("\nPredictions for new inputs:")
for new_input in test_inputs:
    predicted_output = inference(learned_model, new_input)
    print(f"Input: {new_input} -> Predicted output: {predicted_output:.2f}")
