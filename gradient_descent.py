
import matplotlib.pyplot as plt

# Cost function: J(w) = (w - 3)^2
def cost_function(w):
    return (w - 3) ** 2

# Gradient of cost function
def gradient(w):
    return 2 * (w - 3)

# Gradient descent implementation
def gradient_descent(learning_rate):
    w = 0
    losses = []

    for i in range(50):
        loss = cost_function(w)
        losses.append(loss)

        w = w - learning_rate * gradient(w)

    return losses

# Compare two learning rates
loss_001 = gradient_descent(0.01)
loss_01 = gradient_descent(0.1)

print("Learning Rate 0.01")
print("Initial Loss:", loss_001[0])
print("Final Loss:", loss_001[-1])

print("\nLearning Rate 0.1")
print("Initial Loss:", loss_01[0])
print("Final Loss:", loss_01[-1])

# Plot loss against iterations
plt.plot(loss_001, label="Learning Rate 0.01")
plt.plot(loss_01, label="Learning Rate 0.1")

plt.xlabel("Iterations")
plt.ylabel("Loss")
plt.title("Gradient Descent Loss Comparison")
plt.legend()
plt.grid()

plt.savefig("loss_plot.png")
plt.show()
