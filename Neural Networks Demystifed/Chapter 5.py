import numpy as np
from tensorflow import keras

def _positive_sigmoid(x):
    return 1 / (1 + np.exp(-x))


def _negative_sigmoid(x):
    exp = np.exp(x)
    return exp / (exp + 1)


def sigmoid(x):
    positive = x >= 0
    negative = ~positive

    result = np.empty_like(x, dtype=float)
    result[positive] = _positive_sigmoid(x[positive])
    result[negative] = _negative_sigmoid(x[negative])

    return result
    
def sigmoid_prime(z):
        return sigmoid(z) * (1 - sigmoid(z))

def quadratic_cost(a, y):
    return np.square(a - y)

def quadratic_cost_derivative(a, y):
    return 2 * (a - y)
                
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


    def train(self, learning_rate, batch_size, epochs, training_data, test_data):
        training_costs = []
        training_accuracies = []

        test_costs = []
        test_accuracies = []
        
        for i in range(epochs):
            permutation = np.random.permutation(training_data[0].shape[1])
            current_training_data = [training_data[0][:, permutation], training_data[1][:, permutation]]
    
            batches = [[current_training_data[0][ : , k : k + batch_size], current_training_data[1][ : , k : k + batch_size]] for k in range(0, training_data[0].shape[1], batch_size)]
            for batch in batches:
                self.update_parameters(batch, learning_rate)
                
            print(f"Epoch {i}")
            
            training_cost = self.compute_cost(training_data[0], training_data[1])
            training_accuracy = self.compute_accuracy(training_data[0], training_data[1])
            training_costs.append(training_cost)
            training_accuracies.append(training_accuracy)
                                                      
            
            print(f"Training Cost: {training_cost}")
            print(f"Training Accuracy : {training_accuracy}")

            test_cost = self.compute_cost(test_data[0], test_data[1])
            test_accuracy = self.compute_accuracy(test_data[0], test_data[1])
            test_costs.append(test_cost)
            test_accuracies.append(test_accuracy)

            
            print(f"Test Cost: {test_cost}")
            print(f"Test Accuracy : {test_accuracy}")

        return training_costs, training_accuracies, test_costs, test_accuracies

    def update_parameters(self, batch, learning_rate):
        delta_weights, delta_biases = self.backprop(batch)

        self.weights = [w - (learning_rate * dw) for (w, dw) in zip(self.weights, delta_weights)]
        self.biases = [b - (learning_rate * db) for (b, db) in zip(self.biases, delta_biases)]

    def backprop(self, batch):
        
        z_s = []
        a = batch[0]
        a_s = [a]
        
        for w, b in zip(self.weights, self.biases):
            z = np.matmul(w, a) + b
            z_s.append(z)
            a = sigmoid(z)
            a_s.append(a)

        deltas = [np.zeros((b.shape[0], batch[0].shape[1])) for b in self.biases]

        delta_weights = [np.zeros_like(w) for w in self.weights]
        delta_biases = [np.zeros_like(b) for b in self.biases]

        deltas[-1] = quadratic_cost_derivative(a_s[-1], batch[1]) * sigmoid_prime(z_s[-1])
        
        delta_biases[-1] = ((1/batch[0].shape[1]) * np.sum(deltas[-1], axis=-1)).reshape(-1, 1)
        delta_weights[-1] = (1/batch[0].shape[1]) * np.matmul(deltas[-1], np.transpose(a_s[-2]))


        for l in range(-2, -1 * len(self.size), -1):
            deltas[l] = np.matmul(np.transpose(self.weights[l + 1]), deltas[l+1]) * sigmoid_prime(z_s[l])

            delta_biases[l] = ((1/batch[0].shape[1]) * np.sum(deltas[l], axis=-1)).reshape(-1, 1)
            delta_weights[l] = (1/batch[0].shape[1]) * np.matmul(deltas[l], np.transpose(a_s[l-1]))

        return (delta_weights, delta_biases)

    def compute_cost(self, x, y):
        cost = 0
        for i in range(0, x.shape[1], 100):
            a = self.feedforward(x[ :, i : i + 100])
            cost += np.sum(quadratic_cost(a, y[ :, i : i + 100]))
        return cost/x.shape[1]


    def compute_accuracy(self, x, y):
        total = 0
        for i in range(0, x.shape[1]):
            a = self.feedforward(x[:, i : i + 1])
            if np.argmax(a) == np.argmax(y[:, i : i + 1]):
                total += 1
        return total / x.shape[1]

(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

x_train = x_train.transpose((1, 2, 0)) / 255
x_test = x_test.transpose((1, 2, 0)) / 255

x_train = x_train.reshape(784, -1)
x_test = x_test.reshape(784, -1)

y_train = np.eye(10)[y_train]
y_test = np.eye(10)[y_test]

y_train = y_train.transpose((1, 0))
y_test = y_test.transpose((1, 0))

nn = Network((784, 30, 10))
history = nn.train(1.5, 64, 30, [x_train, y_train], [x_test, y_test])