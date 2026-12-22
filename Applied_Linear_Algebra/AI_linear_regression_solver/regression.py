import pandas as pd
import numpy as np

def add_bias(X:np.ndarray) -> np.ndarray:
    X = np.column_stack((np.ones(X.shape[0]), X))
    return X

def fit_model(X:np.ndarray, y:np.ndarray) -> np.ndarray:
    X_biased = add_bias(X)
    A = (X_biased.T)@X_biased
    B = (X_biased.T)@y
    theta = np.linalg.inv(A)@B
    return theta

def predict(X:np.ndarray, theta:np.ndarray) -> np.ndarray:
    X_biased = add_bias(X)
    pred = X_biased@theta
    return pred


