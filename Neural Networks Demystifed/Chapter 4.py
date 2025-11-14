import numpy as np

def trainLinearModel(x, y):
    # linear model is initialised with zero gradient and intercept
    m = 0.0
    c = 0.0
    epochs = 1000 
    learning_rate = 0.01
    costs = [] # stores cost history

    cost = np.sum(np.square(y - (m*x + c)))/x.shape[0]
    costs.append(cost)
    print(f"Cost is {cost}")

    for i in range(epochs):
        m_gradient = np.sum(2*(m*np.square(x) + x*c - x*y))/x.shape[0]
        c_gradient = np.sum(2*(m*x + c - y))/x.shape[0]

        m -= learning_rate * m_gradient
        c -= learning_rate * c_gradient 

        cost = np.sum(np.square(y - (m*x + c)))/x.shape[0]
        costs.append(cost)
        if (i + 1) % 100 == 0: # keep track of progress 
            print(f"Iter {i}")
            print(f"Cost is {cost}")
    return m, c