import numpy as np
import regression as r

X = np.array([
    [1000],
    [1500],
    [2000],
    [2500],
    [3000]
])

y = np.array([200, 300, 400, 500, 600])

theta = r.fit_model(X, y)
print(f"Paramters : {theta}")

result = r.predict(np.array([[2200]]), theta)

print(f"Predicted Price : {result}")