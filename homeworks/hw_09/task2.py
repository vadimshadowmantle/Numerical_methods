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


x_table = np.linspace(-2, 2, 9)
y_table = np.abs(x_table)

print(f"{'x':>6} | {'|x|':>6} | {'линейная':>9} | {'ошибка лин':>10} | {'Лагранж':>9} | {'ошибка Лагр':>11}")
print("-" * 66)
for x in [-1.75, -0.75, -0.25, 0.25, 0.75, 1.75]:
    true_val = abs(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    print(f"{x:>6.2f} | {true_val:>6.2f} | {lin:>9.4f} | {abs(lin - true_val):>10.2e} | "
          f"{lag:>9.4f} | {abs(lag - true_val):>11.2e}")

x_dense = np.linspace(-2, 2, 400)
y_lag = np.array([lagrange(x_table, y_table, x) for x in x_dense])
print(f"\nмаксимальная ошибка Лагранжа на [-2, 2]: {np.max(np.abs(y_lag - np.abs(x_dense))):.4f}")

plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.abs(x_dense), 'k--', lw=1, label='|x| — истина')
plt.plot(x_dense, [linear_interp(x_table, y_table, x) for x in x_dense], 'b-', lw=2, label='линейная')
plt.plot(x_dense, y_lag, 'r-', lw=1.5, label='Лагранж (степень 8)')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Задача 2: интерполяция |x|')
plt.xlabel('x')
plt.ylabel('y')
plt.show()
