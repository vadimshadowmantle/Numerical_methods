import numpy as np

def f(x):
    return np.exp(x) - 3 * x

def bisection(a, b, eps):
    k = 0
    while abs(b - a) > eps:
        m = (a + b) / 2
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
        k += 1
    return (a + b) / 2, k

xs = np.linspace(0, 2, 5)
for x in xs:
    print(f"f({x:.1f}) = {f(x):>8.4f}")
intervals = [(float(xs[i]), float(xs[i + 1])) for i in range(len(xs) - 1) if f(xs[i]) * f(xs[i + 1]) < 0]
print("интервалы с f(a)f(b) < 0:", intervals)
print(f"на всём [0, 2]: f(0)f(2) = {f(0) * f(2):.4f} > 0 -> бисекция на [0, 2] неприменима\n")

for a, b in intervals:
    m = (a + b) / 2
    new = [a, m] if f(a) * f(m) < 0 else [m, b]
    exact, _ = bisection(a, b, 1e-12)
    print(f"[{a}, {b}]: m = {m}, f(m) = {f(m):.4f}, новый интервал {new}")
    x_round = round(exact, 3)
    abs_err = abs(exact - x_round)
    print(f"  корень x* = {exact:.8f}, округлённый {x_round}, "
          f"абс. погр. {abs_err:.2e}, отн. {abs_err / exact:.2e}")
    print(f"  погрешность приближения m: |m - x*| = {abs(m - exact):.4f}\n")

for a, b in [(0.6, 0.65), (0.5, 1.0), (0.0, 1.4)]:
    print(a, b, "итераций:", bisection(a, b, 1e-6)[1])
