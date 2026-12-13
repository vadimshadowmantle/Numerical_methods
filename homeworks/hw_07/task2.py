import numpy as np
import matplotlib.pyplot as plt
from bisection import bisection


def f(x):
    return x**3 - 4 * x


print("Значения f с шагом 0.5:")
for x in np.arange(-3, 3.01, 0.5):
    print(f"f({x:>4.1f}) = {f(x):>7.3f}")

intervals = [(-3, -1.5), (-0.5, 0.5), (1.5, 3)]
exact = [-2, 0, 2]

print(f"\n{'интервал':>12} | {'корень (числ.)':>15} | {'аналит.':>7} | {'|Δ|':>9} | итераций")
for (a, b), x_exact in zip(intervals, exact):
    root, journal, status = bisection(f, a, b, eps=1e-8)
    print(f"[{a:>4}, {b:>4}] | {root:>15.10f} | {x_exact:>7} | {abs(root - x_exact):>9.2e} | {len(journal)} ({status})")

root, journal, status = bisection(f, -3, 3, eps=1e-8)
print(f"\nбисекция на [-3, 3] целиком: корень {root}, итераций {len(journal)}, статус {status}")

x = np.linspace(-3, 3, 300)
plt.plot(x, f(x), 'b-', label='f(x) = x³ − 4x')
plt.plot(exact, [0, 0, 0], 'ro', label='корни')
plt.axhline(0, color='gray', lw=0.5)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Локализация корней')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.show()
