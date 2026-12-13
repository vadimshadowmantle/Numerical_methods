import itertools
import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):

    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):

        x_new = (b - A @ x + diag * x) / diag

        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")

        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"

def check_dominance(A, title):
    print(title)
    for i in range(len(A)):
        diag = abs(A[i, i])
        other = np.sum(np.abs(A[i])) - diag
        print(f"  строка {i + 1}: |a_ii| = {diag:.0f}, сумма остальных = {other:.0f} -> {'да' if diag > other else 'НЕТ'}")

A = np.array([[1, 2, -3, 1],
              [4, -1, 1, 2],
              [2, 3, 1, -1],
              [1, -2, 3, 5]], dtype=float)
b = np.array([5, 0, 10, 3], dtype=float)
x_np = np.linalg.solve(A, b)
print("точное решение:", x_np, "\n")

check_dominance(A, "Доминирование до перестановки:")
B = np.eye(4) - A / np.diag(A)[:, None]
print(f"ρ(B_J) = {max(abs(np.linalg.eigvals(B))):.4f}\n")

x1, j1, s1 = jacobi(A, b, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"Эксперимент 1: статус {s1}, итераций {len(j1)}, последняя невязка {j1[-1]['residual']:.2e}\n")

P = [1, 0, 3, 2]
A2, b2 = A[P], b[P]
check_dominance(A2, "Доминирование после перестановки строк 1<->2 и 3<->4:")
B2 = np.eye(4) - A2 / np.diag(A2)[:, None]
print(f"ρ(B_J) = {max(abs(np.linalg.eigvals(B2))):.4f}\n")

x2, j2, s2 = jacobi(A2, b2, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"Эксперимент 2: статус {s2}, итераций {len(j2)}\n")

print("Перебор всех перестановок строк, где ρ(B_J) < 1:")
for p in itertools.permutations(range(4)):
    d = np.diag(A[list(p)])
    if np.any(d == 0):
        continue
    rho = max(abs(np.linalg.eigvals(np.eye(4) - A[list(p)] / d[:, None])))
    if rho < 1:
        print(f"  порядок строк {[i + 1 for i in p]}: ρ(B_J) = {rho:.4f}")

P3 = [1, 2, 0, 3]
A3, b3 = A[P3], b[P3]
check_dominance(A3, "\nДоминирование для порядка строк 2, 3, 1, 4:")
x3, j3, s3 = jacobi(A3, b3, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"Эксперимент 2б: статус {s3}, итераций {len(j3)}, x = {np.round(x3, 8)}")
print(f"ошибка относительно numpy: {np.linalg.norm(x3 - x_np):.2e}\n")

print("Эксперимент 3 (порядок строк 2, 3, 1, 4):")
print("   x0      | итераций | статус")
for name, x0 in [("нули", np.zeros(4)), ("единицы", np.ones(4)),
                 ("случайный", np.random.default_rng(0).normal(size=4))]:
    _, j, s = jacobi(A3, b3, x0=x0, eps=1e-10, max_iter=500)
    print(f" {name:<9} | {len(j):>8} | {s}")

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 5))
ax1.semilogy([r["residual"] for r in j1], 'r-')
ax1.set_title('Эксперимент 1: без перестановки')
ax2.semilogy([r["residual"] for r in j2], 'm-')
ax2.set_title('Эксперимент 2: строки 1<->2, 3<->4')
ax3.semilogy([r["residual"] for r in j3], 'b-o')
ax3.set_title('Эксперимент 2б: порядок 2, 3, 1, 4')
for ax in (ax1, ax2, ax3):
    ax.set_xlabel('итерация')
    ax.set_ylabel('невязка')
    ax.grid(True, which="both", alpha=0.3)
plt.tight_layout()
plt.show()
