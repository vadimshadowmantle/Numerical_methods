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


hours = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], dtype=float)
temps = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1, 24.0, 23.2, 20.1, 17.5, 15.8])

mask = hours != 12
x_nodes, y_nodes = hours[mask], temps[mask]
true_12 = 23.1

print(f"{'метод':<9} | {'t(12)':>5} | {'абс. ошибка':>11} | {'отн. ошибка, %':>14}")
print("-" * 49)
for name, fn in [("линейная", linear_interp), ("Лагранж", lagrange)]:
    val = round(fn(x_nodes, y_nodes, 12), 1)
    print(f"{name:<9} | {val:>5.1f} | {abs(val - true_12):>11.1f} | {abs(val - true_12) / true_12 * 100:>14.2f}")

print(f"\n{'час':>4} | {'линейная':>8} | {'Лагранж':>7} | {'разница':>7}")
for x in [3, 7, 13, 19]:
    lin = linear_interp(x_nodes, y_nodes, x)
    lag = lagrange(x_nodes, y_nodes, x)
    print(f"{x:>4} | {lin:>8.1f} | {lag:>7.1f} | {abs(lin - lag):>7.2f}")

x_dense = np.linspace(0, 22, 400)
plt.figure(figsize=(10, 6))
plt.plot(x_dense, [linear_interp(x_nodes, y_nodes, x) for x in x_dense], 'b-', lw=2, label='линейная')
plt.plot(x_dense, [lagrange(x_nodes, y_nodes, x) for x in x_dense], 'r-', lw=1.5, label='Лагранж (11 узлов)')
plt.plot(x_nodes, y_nodes, 'ko', markersize=7, label='измерения')
plt.plot(12, linear_interp(x_nodes, y_nodes, 12), 'bs', markersize=9, label='восстановлено (лин.)')
plt.plot(12, lagrange(x_nodes, y_nodes, 12), 'r^', markersize=9, label='восстановлено (Лагр.)')
plt.plot(12, true_12, 'g*', markersize=14, label='настоящее 23.1')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Задача 3: температура за сутки')
plt.xlabel('час')
plt.ylabel('t, °C')
plt.show()
