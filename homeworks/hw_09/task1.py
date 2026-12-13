import numpy as np
import matplotlib.pyplot as plt


def linear_interp(x_nodes, y_nodes, x):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")


def lagrange(x_nodes, y_nodes, x):
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result


x_table = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_table = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])
h = 0.5

print(f"{'x':>5} | {'e^x':>10} | {'линейная':>10} | {'ошибка лин':>10} | {'Лагранж':>10} | "
      f"{'ошибка Лагр':>11} | {'h²/8·e^x':>9}")
print("-" * 85)
for x in [0.25, 0.75, 1.25, 1.75, 2.25, 2.75]:
    true_val = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    print(f"{x:>5.2f} | {true_val:>10.6f} | {lin:>10.6f} | {abs(lin - true_val):>10.2e} | "
          f"{lag:>10.6f} | {abs(lag - true_val):>11.2e} | {h**2 / 8 * np.exp(x):>9.2e}")

x_dense = np.linspace(0, 3, 300)
plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.exp(x_dense), 'k--', lw=1, label='e^x — истина')
plt.plot(x_dense, [linear_interp(x_table, y_table, x) for x in x_dense], 'b-', lw=2, label='линейная')
plt.plot(x_dense, [lagrange(x_table, y_table, x) for x in x_dense], 'r-', lw=1.5, label='Лагранж')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Задача 1: интерполяция e^x')
plt.xlabel('x')
plt.ylabel('y')
plt.show()
