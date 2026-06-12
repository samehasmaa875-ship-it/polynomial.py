import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)
x=np.linspace(-10,10,10)
y=x+x**2+x**3+np.random.randn(len(x))
plt.figure(figsize=(10,10))
plt.scatter(x,y)
U=1e-5
epchs=50000
w=np.random.rand(3)
b=np.random.rand(1)[0]
def _X_(X):
    return np.column_stack(
        [X,X**2,X**3]
    )

for i in range(epchs):
    yth=_X_(np.linspace(-9,9,10))@w+b
    error=yth-y
    cost=np.mean(error**2)
    w=w-U*(x.T@error)/len(x)
    b=b-U*np.mean(error)
    if cost < 1e-5:
        break

x=np.linspace(-15,15,10)
y1=x+x**2+x**3+np.random.randn(len(x))+b
plt.plot(x,y1)
plt.show()
