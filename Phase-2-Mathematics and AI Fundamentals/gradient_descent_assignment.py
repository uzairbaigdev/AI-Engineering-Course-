"""Use gradient descent to minimize the loss L(w) = (w - 5)^2."""


def calculate_loss(weight):
    """Return the loss value L(w) = (w - 5) squared."""
    return (weight - 5) ** 2


def calculate_gradient(weight):
    """Return the derivative of the loss: dL/dw = 2 * (w - 5)."""
    return 2 * (weight - 5)


def gradient_descent(initial_weight, learning_rate, epochs, display_iterations=True):
    """Update a weight by gradient descent and return its final value.

    The update rule is weight = weight - learning_rate * gradient.
    """
    weight = initial_weight

    for iteration in range(1, epochs + 1):
        current_loss = calculate_loss(weight)
        gradient = calculate_gradient(weight)
        weight = weight - learning_rate * gradient

        if display_iterations:
            print(
                f"Iteration {iteration:2}: weight={weight:.6f}, "
                f"gradient={gradient:.6f}, loss={current_loss:.6f}"
            )

    return weight


initial_weight = 0
learning_rate = 0.1
epochs = 15
initial_loss = calculate_loss(initial_weight)

print("Gradient Descent Run")
print(f"Initial weight: {initial_weight}")
print(f"Learning rate: {learning_rate}")
print(f"Total epochs: {epochs}")
print("\nIteration details:")
final_weight = gradient_descent(initial_weight, learning_rate, epochs)
final_loss = calculate_loss(final_weight)

print("\nResults")
print(f"Final weight: {final_weight:.6f}")
print(f"Initial loss: {initial_loss:.6f}")
print(f"Final loss: {final_loss:.6f}")
print(f"Loss decreased: {final_loss < initial_loss}")

print("\nBonus: learning-rate comparison")
for comparison_rate in (0.01, 0.1, 0.5):
    comparison_weight = gradient_descent(
        initial_weight,
        comparison_rate,
        epochs,
        display_iterations=False,
    )
    comparison_loss = calculate_loss(comparison_weight)
    print(
        f"Learning rate {comparison_rate}: "
        f"final weight={comparison_weight:.6f}, final loss={comparison_loss:.6f}"
    )
