import numpy as np
import matplotlib.pyplot as plt

n = np.arange(5)
x = np.array([1, 2, 3, 4, 5])

sistemas = {
    "A: y[n] = 6x[n]\n(Lineal, Invariante, Causal)":       6 * x,
    "B: y[n] = x[n] + x[n-1]\n(Lineal, Con memoria)":      x + np.roll(x, 1),  # x[n-1] desplazado
    "C: y[n] = x²[n]\n(No lineal)":                         x**2,
    "D: y[n] = x[n+2]\n(No causal)":                        np.roll(x, -2),     # anticipa 2 muestras
    "E: y[n] = n²·x[n]\n(Variante en el tiempo)":           n**2 * x,
    "F: y[n] = x[n] + 5\n(No lineal por offset)":           x + 5,
}

fig, axes = plt.subplots(2, 3, figsize=(14, 7))
axes = axes.flatten()

for ax, (titulo, y) in zip(axes, sistemas.items()):
    ax.stem(n, y, basefmt=" ")
    ax.set_title(titulo, fontsize=10)
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitud")
    ax.grid(True, alpha=0.4)

plt.suptitle("Clasificación de Sistemas Discretos", fontsize=13, fontweight='bold')
plt.tight_layout()
plt.show()