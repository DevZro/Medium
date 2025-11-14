import numpy as np

def sigmoid(z):
        return (1 / (1 + np.exp(-z)))
                
class Network:
    
    def __init__(self, size):  # size should be a list of the length of each layer e.g [4, 5, 5, 3] 
        self.size = size
        self.weights = [np.random.normal(size=(size[i + 1], size[i])) for i in range(len(size)-1)] # list of all weight matrices
        self.biases = [np.random.normal(size=(size[i], 1)) for i in range(1, len(size))] # list of all bias vectors
        
    def feedforward(self, x): # method for finding the output of the network, x must be a numpy vector
        a = x
        for w, b in zip(self.weights, self.biases): # performs the same computations for each layer
            z = np.matmul(w, a) + b
            a = sigmoid(z)
        return a