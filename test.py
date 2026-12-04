import numpy as np
import math
import matplotlib.pyplot as plt
rng = np.random.default_rng()

#Define activation function
def tanh(unactivatedSignal):
    return np.tanh(unactivatedSignal)

#Define input set and expected output set
inputs = np.linspace( -1 * math.pi, math.pi,400)
targets = 0.5 * (np.sin(inputs) + np.sin(2 * inputs))

#constrain range of inputs for the network
inputs = inputs /(math.pi)

#Some characteristics of the network
sampleSize = 400
learningRate = 0.4
epochs = 15000
layers = [1,16,16,16,1]

#Setting up the weights, biases and error matrices
weights = []
biases = []
error = [None] * (math.floor(epochs/10))

#Initializing weights and biases
for n in range(len(layers) - 1):
    weights.append(rng.standard_normal((layers[n + 1], layers[n])) * 0.8 )
    biases.append(rng.standard_normal((layers[n + 1], 1)) * 0.8)

#Training loop that runs for the value that epochs is set to
for epoch in range(epochs):
    #Forward pass
    A = [inputs.reshape(1, sampleSize)]
    Z = [None] * len(layers)

    for n in range(1, len(layers)):
        Z[n] = (weights[n - 1] @ A[n - 1]) + biases[n - 1]
        A.append(tanh(Z[n]))

    #Calculating the Error
    MSE = (np.sum((targets.reshape(1,sampleSize) - A[len(layers)-1])**2))/sampleSize

    #Backpropagation Setup
    Y = targets.reshape(1, sampleSize)
    L = len(layers) - 1

    dA = (2/sampleSize) * (A[L] - Y)

    dZ = [None] * len(layers)
    dW = [None] * L
    dB = [None] * L

    #Calculating the gradient
    dZ[L] = dA * (1 - A[L]**2)
    dW[L-1] = (dZ[L] @ A[L-1].T) / sampleSize
    dB[L-1] = np.mean(dZ[L], axis=1, keepdims=True)

    for n in range(L-1, 0, -1):
        dA = weights[n].T @ dZ[n+1]
        dZ[n] = dA * (1 - A[n]**2)
        dW[n-1] = (dZ[n] @ A[n-1].T) / sampleSize
        dB[n-1] = np.mean(dZ[n], axis=1, keepdims=True)

    #Updating weights
    for i in range(L):
        weights[i] -= learningRate * dW[i]
        biases[i] -= learningRate * dB[i]
    if(epoch % 10 == 0):
        print("For epoch: " + str(epoch) + " the MSE is: " + str(MSE))
        error[math.floor(epoch/10)] = MSE 


#Collecting the networks output for our input after training
outputs = A[len(layers)-1][0,:]
inputs = inputs * (math.pi)

#Use X and error[] to plot the error versus epoch and see how the error goes down
X = np.linspace(0,epochs, math.floor(epochs/10))

#Plot the network's approximation and the actual values of the function
fig, ax = plt.subplots()
ax.plot(inputs, outputs, color="blue", marker="o", linestyle="--", label="Neural Approxmiation")
ax.plot(inputs, targets, color="red", linestyle="--", label="True values")
ax.set_title("0.5(sin(x) + sin(2x)")
ax.set_xlabel("X-Axis")
ax.set_ylabel("Y-Axis")
ax.legend()
plt.show()