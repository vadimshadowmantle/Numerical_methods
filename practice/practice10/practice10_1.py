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
    [1, 2, 3, 4],
    [2, 3, 4, 1],
    [3, 4, 1, 2],
    [4, 1, 2, 3],
]
b = [30, 25, 24, 27]


print("det A =", round(np.linalg.det(A), 6))
print("rank A =", np.linalg.matrix_rank(A))
print("cond A =", round(np.linalg.cond(A), 6))

print("\n=== БЕЗ выбора ведущего элемента ===")
x1, s1 = gauss_solve(A, b, pivoting=False)
print("\n=== С выбором ведущего элемента ===")
x2, s2 = gauss_solve(A, b, pivoting=True)


x_np = np.linalg.solve(np.array(A, dtype=float), np.array(b, dtype=float))
print("\nБез pivoting:", [round(v, 6) for v in x1], "совпадает с NumPy:", np.allclose(x1, x_np))
print("С pivoting:  ", [round(v, 6) for v in x2], "совпадает с NumPy:", np.allclose(x2, x_np))
print("NumPy:       ", x_np)
print("Перестановок строк: без pivoting —", s1, ", с pivoting —", s2)


print("\nПроверка подстановкой:")
for i in range(len(A)):
    lhs = sum(A[i][j] * x2[j] for j in range(len(A)))
    print(f"уравнение {i+1}: {lhs:.4f} = {b[i]}")
