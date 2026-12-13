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

A = [
    [2, 4, -2],
    [1, 3, 1],
    [3, 5, -3],
]
b = [2, 7, 1]

print("det A =", round(np.linalg.det(A), 6))
print("rank A =", np.linalg.matrix_rank(A))
print("cond A =", round(np.linalg.cond(A), 4))

print("\n========== Без выбора ведущего элемента ==========")
x_no, swaps_no = gauss_solve(A, b, pivoting=False)
print("\n========== С выбором ведущего элемента ==========")
x_piv, swaps_piv = gauss_solve(A, b, pivoting=True)

x_np = np.linalg.solve(A, b)
print("\n  вариант      |            решение             | совпадает с NumPy | перестановок")
for name, x, s in [("без pivoting", x_no, swaps_no), ("с pivoting", x_piv, swaps_piv)]:
    print(f" {name:<13} | {np.round(x, 6)} | {str(np.allclose(x, x_np)):>17} | {s:>12}")
print(" numpy.solve   |", np.round(x_np, 6))

print("\nПроверка подстановкой (с pivoting):")
for i in range(3):
    left = sum(A[i][j] * x_piv[j] for j in range(3))
    print(f"уравнение {i + 1}: {left:.10f} = {b[i]}, невязка {abs(left - b[i]):.2e}")
