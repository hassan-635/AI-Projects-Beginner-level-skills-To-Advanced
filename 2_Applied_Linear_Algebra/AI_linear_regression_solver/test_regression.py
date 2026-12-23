from main import X, y
from regression import add_bias, fit_model, predict
import numpy as np

def test_bias_shape():
    result = add_bias(X)
    assert result.shape == (result.shape[0], 2)

def test_predict():
    theta = fit_model(X, y)
    result = predict(np.array([[2000]]), theta)
    np.testing.assert_allclose(result, [400])