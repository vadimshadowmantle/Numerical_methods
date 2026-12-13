import numpy as np

def print_augmented(A, b, title=""):

    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")

def gauss_solve(A, b, pivoting=True, verbose=True, eps=1e-12):

    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0

    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    for k in range(n):

        pivot = k
        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")

        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)

    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x, swaps

def dominance(A):
    rows = []
    for i in range(len(A)):
        diag = abs(A[i][i])
        other = sum(abs(A[i][j]) for j in range(len(A)) if j != i)
        rows.append((diag, other, diag > other))
    return rows

systems = {
    "A": ([[10, 2, 1], [1, 8, 2], [2, 1, 12]], [13, 11, 15]),
    "B": ([[1, 2, 10], [2, 8, 1], [12, 1, 2]], [13, 11, 15]),
}

table = []
for name, (A, b) in systems.items():
    print(f"\n#################### Система {name} ####################")
    rows = dominance(A)
    for i, (d, o, ok) in enumerate(rows):
        print(f"строка {i + 1}: |a_ii| = {d} > {o} -> {ok}")
    dom = all(r[2] for r in rows)
    det = np.linalg.det(A)
    cond = np.linalg.cond(A)
    print(f"det = {det:.4f}, cond = {cond:.4f}")

    x_np = np.linalg.solve(A, b)
    print("\n--- без pivoting ---")
    x_no, _ = gauss_solve(A, b, pivoting=False)
    print("\n--- с pivoting ---")
    x_piv, s = gauss_solve(A, b, pivoting=True)
    err_no = np.linalg.norm(np.array(x_no) - x_np)
    err_piv = np.linalg.norm(np.array(x_piv) - x_np)
    print(f"\nnumpy.solve: {x_np}")
    print(f"ошибка без pivoting: {err_no:.2e}, с pivoting: {err_piv:.2e}, перестановок {s}")
    table.append((name, dom, det, cond, err_no, err_piv))

print("\nсистема | преобладание |    det    |  cond(A) | ошибка без pivoting | ошибка с pivoting")
for name, dom, det, cond, e1, e2 in table:
    print(f"   {name}    | {str(dom):>12} | {det:>9.2f} | {cond:>8.4f} | {e1:>19.2e} | {e2:>17.2e}")
