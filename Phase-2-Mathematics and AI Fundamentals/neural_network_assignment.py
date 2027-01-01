"""Calculate the output of a basic artificial neuron."""


def calculate_weighted_sum(inputs, weights, bias):
    """Return z = sum(input * weight) + bias after validating the lists."""
    if len(inputs) != len(weights):
        raise ValueError("Each input must have a corresponding weight.")

    return sum(input_value * weight for input_value, weight in zip(inputs, weights)) + bias


def relu(value):
    """Apply the ReLU activation function: max(0, value)."""
    return max(0, value)


# Example input features and their corresponding weights.
input_values = [0.7, -1.2, 0.3]
weights = [0.8, -0.5, 1.1]
bias = 0.2

weighted_sum = calculate_weighted_sum(input_values, weights, bias)
neuron_output = relu(weighted_sum)

print("Basic Neural Network Neuron")
print(f"Inputs: {input_values}")
print(f"Weights: {weights}")
print(f"Bias: {bias}")
print(f"Weighted sum (z): {weighted_sum:.3f}")
print(f"Final output (ReLU(z)): {neuron_output:.3f}")
