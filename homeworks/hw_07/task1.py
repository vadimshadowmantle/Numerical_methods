import math
from bisection import bisection, print_journal


def f(x):
    return x**3 - 2 * x - 5


a, b, eps = 2, 3, 1e-6
print(f"f(2) = {f(a)}, f(3) = {f(b)} -> смена знака есть")

root, journal, status = bisection(f, a, b, eps=eps)
print_journal(journal, "f(x) = x³ − 2x − 5,  [2, 3]")

first = next(row["iter"] for row in journal if row["length"] < eps)
print(f"\nкорень = {root:.6f}, статус: {status}")
print(f"|f(корень)| = {abs(f(root)):.2e} < 1e-6: {abs(f(root)) < 1e-6}")
print(f"длина интервала впервые < 1e-6 на итерации {first}")
print(f"теория: log2(Δ0 / ε) = log2(1 / 1e-6) = {math.log2((b - a) / eps):.2f}")
