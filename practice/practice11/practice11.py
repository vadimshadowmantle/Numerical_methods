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


b = np.array([6, 25, -11], dtype=float)
matrices = {
    "A1": np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10]], dtype=float),
    "A2": np.array([[5, -1, 2], [-1, 6, -1], [2, -1, 5]], dtype=float),
    "A3": np.array([[3, -1, 2], [-1, 4, -1], [2, -1, 3]], dtype=float),
}
eps = 1e-10
journals = {}

for name, A in matrices.items():
    print(f"=== {name} ===")
    print(A)

    print("Проверка диагонального преобладания:")
    dominant = True
    for i in range(len(A)):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        ok = diag > off
        dominant = dominant and ok
        print(f"  строка {i+1}: |a_ii| = {diag:.1f}, сумма остальных = {off:.1f}, "
              f"{'OK' if ok else 'ПЛОХО'}")

    x, journal, status = jacobi(A, b, eps=eps, max_iter=1000)
    journals[name] = journal

    D_inv = np.diag(1 / np.diag(A))
    B_J = np.eye(len(A)) - D_inv @ A
    rho = max(abs(np.linalg.eigvals(B_J)))
    k_theory = np.log(eps) / np.log(rho)

    print(f"Доминирование: {'да' if dominant else 'нет'}")
    print(f"Статус: {status}, итераций: {len(journal)}")
    print(f"Решение: {np.round(x, 6)}, NumPy: {np.round(np.linalg.solve(A, b), 6)}")
    print(f"rho(B_J) = {rho:.4f}, теоретическая оценка k ≈ {k_theory:.1f}\n")

colors = {"A1": "steelblue", "A2": "seagreen", "A3": "crimson"}
for name, journal in journals.items():
    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    plt.semilogy(iters, residuals, "o-", color=colors[name], lw=2, ms=3, label=name)
plt.xlabel("Итерация")
plt.ylabel(r"$\|Ax^{(k)} - b\|$")
plt.title("Невязка метода Якоби")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()
