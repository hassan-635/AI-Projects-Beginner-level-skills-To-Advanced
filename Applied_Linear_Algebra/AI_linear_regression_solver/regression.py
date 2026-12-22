import pandas as pd
import numpy as np

def add_bias(X:np.ndarray) -> np.ndarray:
    X = np.column_stack((np.ones(X.shape[0]), X))
    return X

def fit_model(X:np.ndarray, y:np.ndarray) -> np.ndarray:
    add_bias(X)
    A = (X.T)@X
    B = (X.T)@y
    theta = np.linalg.inv(A)@B
    return theta

def predict(X:np.ndarray, theta:np.ndarray) -> np.ndarray:
    pred = X@theta
    return pred


