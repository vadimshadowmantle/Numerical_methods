import math
import matplotlib.pyplot as plt
from bisection import bisection


def f(x):
    return math.exp(x) - 3 * x


a, b = 0, 1
print(f"f(0) = {f(a):.4f}, f(1) = {f(b):.4f} -> смена знака есть\n")

eps_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
iters = []
print(f"{'eps':>7} | итераций | теория log2(1/eps) | длина финального интервала | |f(корень)|")
for eps in eps_list:
    root, journal, status = bisection(f, a, b, eps=eps)
    n = len(journal)
    iters.append(n)
    print(f"{eps:>7.0e} | {n:>8} | {math.log2((b - a) / eps):>18.2f} | "
          f"{journal[-1]['length']:>26.2e} | {abs(f(root)):.2e}")

plt.semilogx(eps_list, iters, 'bo-')
plt.gca().invert_xaxis()
plt.grid(True, which="both", alpha=0.3)
plt.xlabel('ε (лог-шкала)')
plt.ylabel('число итераций')
plt.title('Число итераций бисекции от точности')
plt.show()
