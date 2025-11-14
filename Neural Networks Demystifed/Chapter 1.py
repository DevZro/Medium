class Perceptron:
    def __init__(self, weights, bias):
        self.weights = weights
        self.bias = bias

    def activation(self, z): 
        return 1 if z > 0 else 0

    def evaluate(self, inputs):
        z = sum(i * w for i, w in zip(inputs, self.weights)) - self.bias
        return self.activation(z)
    
# Perceptron to predict habitability of planet
# inputs = [has_oxygen , has_liquid_water, is_in_goldilocks_zone, moderate_axis_tilt]

planetNN = Perceptron([0.5, 0.5, 0.5, 0.5], 1.5)

print(planetNN.evaluate([1, 1, 1, 1])) # planet like earth
print(planetNN.evaluate([0, 0, 1, 1])) # planet like mars