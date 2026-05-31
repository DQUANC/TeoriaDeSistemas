import numpy as np
import matplotlib.pyplot as plt

# Señal de entrada
x = np.array([1, 2, 3, 4, 5])

# Sistemas
y1 = 2 * x
y2 = x ** 2
y3 = np.arange(len(x)) * x

print("Entrada x[n]:", x)
print("Sistema 1: y[n] = 2x[n] ->", y1)
print("Sistema 2: y[n] = x^2[n] ->", y2)
print("Sistema 3: y[n] = nx[n] ->", y3)

n = np.arange(len(x))

plt.figure()
plt.stem(n, x)
plt.title("Entrada x[n]")
plt.xlabel("n")
plt.ylabel("Amplitud")
plt.grid(True)
plt.show()

plt.figure()
plt.stem(n, y1)
plt.title("Sistema lineal: y[n] = 2x[n]")
plt.xlabel("n")
plt.ylabel("Amplitud")
plt.grid(True)
plt.show()

plt.figure()
plt.stem(n, y2)
plt.title("Sistema no lineal: y[n] = x^2[n]")
plt.xlabel("n")
plt.ylabel("Amplitud")
plt.grid(True)
plt.show()

plt.figure()
plt.stem(n, y3)
plt.title("Sistema variante en el tiempo: y[n] = nx[n]")
plt.xlabel("n")
plt.ylabel("Amplitud")
plt.grid(True)
plt.show()