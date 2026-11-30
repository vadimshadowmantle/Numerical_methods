import numpy as np


def gauss_solve(A, b, eps=1e-12):

    A = [row[:] for row in A]
    b = b[:]
    n = len(A)


    for k in range(n):
        pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]

    # ── Обратный ход ──
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
    return x


cases = [
    ("A", [[1.0, 2.0], [2.0, 4.0]], [3.0, 6.0]),
    ("B", [[1.0, 2.0], [2.0, 4.0]], [3.0, 7.0]),
    ("C", [[1.0, 1.0], [1.0, 1.000001]], [2.0, 2.000001]),
]

for name, A, b in cases:
    Ab = np.column_stack([A, b])
    rank_A = np.linalg.matrix_rank(A)
    rank_Ab = np.linalg.matrix_rank(Ab)
    n = len(A)

    print(f"--- Случай {name} ---")
    print("det A =", np.linalg.det(A))
    print("rank A =", rank_A, ", rank [A|b] =", rank_Ab)
    print("cond A =", np.linalg.cond(A))


    if rank_A == rank_Ab == n:
        print("Тип решения: единственное")
    elif rank_A == rank_Ab:
        print("Тип решения: бесконечно много")
    else:
        print("Тип решения: решений нет")

    try:
        print("gauss_solve:", gauss_solve(A, b))
    except ValueError as e:
        print("gauss_solve: исключение —", e)
    print()


A = [[1.0, 1.0], [1.0, 1.000001]]
x = gauss_solve(A, [2.0, 2.000001])
print("--- Случай C: сравнение с точным ответом (1, 1) ---")
print("Вручную: (2) − (1) ⇒ 0.000001·x2 = 0.000001 ⇒ x2 = 1, x1 = 1")
print("gauss_solve:", x)
print("ошибка =", max(abs(x[0] - 1), abs(x[1] - 1)))


x_new = gauss_solve(A, [2.0, 2.000002])
print("\n--- Случай C с b = (2, 2.000002) ---")
print("gauss_solve:", [round(v, 6) for v in x_new])
print("b изменилась на 1e-6, решение изменилось на", round(max(abs(x_new[0] - x[0]), abs(x_new[1] - x[1])), 6))
print("cond A =", np.linalg.cond(A))
