
import numpy as np

def linear_regression_normal_equation(X, y):
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)

    theta = np.linalg.pinv(X) @ y

    return np.round(theta, 4).tolist()
