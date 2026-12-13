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


def poisson(n):
    h = 1 / (n + 1)
    A = (np.diag(2 * np.ones(n)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)) / h**2
    b = np.ones(n)
    x = np.arange(1, n + 1) * h
    return A, b, x


results = {}
for n in [20, 50]:
    A, b, x = poisson(n)
    diag = np.abs(np.diag(A))
    other = np.abs(A).sum(axis=1) - diag
    print(f"===== n = {n} =====")
    print("трёхдиагональная:", np.allclose(A, np.triu(np.tril(A, 1), -1)))
    print("строгое преобладание во всех строках:", bool(np.all(diag > other)),
          f"| крайние строки: {diag[0]:.0f} > {other[0]:.0f}, внутренние: {diag[1]:.0f} = {other[1]:.0f}")

    B = np.eye(n) - A / np.diag(A)[:, None]
    rho = max(abs(np.linalg.eigvals(B)))

    u, journal, status = jacobi(A, b, eps=1e-8, max_iter=100000)
    u_exact = x * (1 - x) / 2
    err = np.max(np.abs(u - u_exact))
    print(f"итераций {len(journal)}, статус {status}, ρ(B_J) = {rho:.6f}, max|u - u_точн| = {err:.2e}\n")
    results[n] = (x, u, u_exact, journal, err, rho)

print("  n | итераций |  ρ(B_J)  | макс. ошибка")
for n, (x, u, ue, j, err, rho) in results.items():
    print(f"{n:>3} | {len(j):>8} | {rho:.6f} | {err:.2e}")

x, u, u_exact, journal, _, _ = results[20]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.plot(x, u_exact, 'k-', label='точное u(x) = x(1-x)/2')
ax1.plot(x, u, 'ro', label='Якоби, n = 20')
ax1.set_xlabel('x')
ax1.set_ylabel('u')
ax1.set_title('Решение')
ax1.grid(True, alpha=0.3)
ax1.legend()
for n in results:
    ax2.semilogy([r["residual"] for r in results[n][3]], label=f'n = {n}')
ax2.set_xlabel('итерация')
ax2.set_ylabel('невязка ||Ax - b||')
ax2.set_title('Невязка по итерациям')
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()
plt.tight_layout()
plt.show()
