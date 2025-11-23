import math


def build_system(n, r, t):
    A = [[0.0] * n for _ in range(n)]
    b = [0.0] * n
    for i in range(n):
        idx = i + 1
        A[i][i] = 14.0 * idx ** (r / 3.0)
        for j in range(n):
            if i == j:
                continue
            jdx = j + 1
            denom = abs(idx - jdx) ** t
            A[i][j] = 1e-2 * math.sinh(r / denom)
        b[i] = 9.5 * idx ** (t / 2.0)
    return A, b


def lu_decompose(A):
    n = len(A)
    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]
    for i in range(n):
        L[i][i] = 1.0
    for k in range(n):
        for j in range(k, n):
            s = 0.0
            for p in range(k):
                s += L[k][p] * U[p][j]
            U[k][j] = A[k][j] - s
        for i in range(k + 1, n):
            s = 0.0
            for p in range(k):
                s += L[i][p] * U[p][k]
            if U[k][k] == 0.0:
                raise ZeroDivisionError("Нулевой главный элемент в LU-разложении")
            L[i][k] = (A[i][k] - s) / U[k][k]
    return L, U


def lu_solve(A, b):
    n = len(A)
    A2 = [row[:] for row in A]
    L, U = lu_decompose(A2)
    y = [0.0] * n
    for i in range(n):
        s = 0.0
        for j in range(i):
            s += L[i][j] * y[j]
        y[i] = b[i] - s
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = 0.0
        for j in range(i + 1, n):
            s += U[i][j] * x[j]
        x[i] = (y[i] - s) / U[i][i]
    return x


def gauss_seidel(A, b, eps=1e-8, kmax=1000):
    n = len(A)
    x = [0.0] * n
    for k in range(1, kmax + 1):
        maxdiff = 0.0
        for i in range(n):
            s1 = 0.0
            for j in range(i):
                s1 += A[i][j] * x[j]
            s2 = 0.0
            for j in range(i + 1, n):
                s2 += A[i][j] * x[j]
            xi = (b[i] - s1 - s2) / A[i][i]
            d = abs(xi - x[i])
            if d > maxdiff:
                maxdiff = d
            x[i] = xi
        if maxdiff < eps:
            return x, k
    return x, kmax


def residual_norm(A, x, b):
    n = len(A)
    s = 0.0
    for i in range(n):
        r = 0.0
        for j in range(n):
            r += A[i][j] * x[j]
        r -= b[i]
        s += r * r
    return math.sqrt(s)


def main():
    try:
        n = int(input("Введите размер системы n (например 5..20): "))
        r = float(input("Введите параметр r: "))
        t = float(input("Введите параметр t: "))
        eps = float(input("Введите точность eps (например 1e-8): "))
    except ValueError:
        print("Некорректный ввод")
        return

    A, b = build_system(n, r, t)

    if n <= 5:
        print("\nМатрица A:")
        for row in A:
            print(" ".join(f"{v: .6e}" for v in row))
        print("\nВектор b:")
        for bi in b:
            print(f"{bi: .6e}")

    x_lu = lu_solve(A, b)
    res_lu = residual_norm(A, x_lu, b)

    x_gs, it = gauss_seidel(A, b, eps=eps)
    res_gs = residual_norm(A, x_gs, b)

    print("\nРешение методом факторизации (LU):")
    for i, xi in enumerate(x_lu, 1):
        print(f"x{i} = {xi:.10e}")
    print(f"Норма невязки ||Ax-b|| = {res_lu:.10e}")

    print("\nРешение методом Зейделя:")
    for i, xi in enumerate(x_gs, 1):
        print(f"x{i} = {xi:.10e}")
    print(f"Число итераций = {it}")
    print(f"Норма невязки ||Ax-b|| = {res_gs:.10e}")


if __name__ == "__main__":
    main()
