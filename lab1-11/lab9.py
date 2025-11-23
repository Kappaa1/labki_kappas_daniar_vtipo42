import math
import random


def build_matrix(n, p, r, t, b):
    A = [[0.0] * n for _ in range(n)]
    for i in range(n):
        i1 = i + 1
        A[i][i] = 11.0 * (i1 ** (p / 4.0))
    for i in range(n):
        i1 = i + 1
        for j in range(i + 1, n):
            j1 = j + 1
            denom = (2.0 * i1 + j1) ** t
            val = b * math.sin(math.pi * r / denom)
            A[i][j] = val
            A[j][i] = val
    return A


def power_method(A, eps, kmax):
    n = len(A)
    x = [random.random() for _ in range(n)]
    lam_prev = 0.0
    k = 0
    while k < kmax:
        k += 1
        y = [0.0] * n
        for i in range(n):
            s = 0.0
            row = A[i]
            for j in range(n):
                s += row[j] * x[j]
            y[i] = s
        lam = max(y, key=lambda v: abs(v))
        if lam == 0.0:
            break
        for i in range(n):
            x[i] = y[i] / lam
        if abs(lam - lam_prev) < eps:
            break
        lam_prev = lam
    return lam, x, k


def main():
    try:
        n = int(input("Введите n (5..10): "))
        p = int(input("Введите p (1..4): "))
        r = float(input("Введите r (0.1..1.2): "))
        t = float(input("Введите t (0.1..1.2): "))
        b = float(input("Введите b (0.01..0.1): "))
        eps = float(input("Введите eps (0.1..0.001): "))
        kmax = int(input("Введите kmax: "))
    except ValueError:
        print("Некорректный ввод")
        return

    A = build_matrix(n, p, r, t, b)

    print("\nМатрица A:")
    for row in A:
        print(" ".join(f"{v: .6e}" for v in row))

    lam, x, k = power_method(A, eps, kmax)

    print(f"\nМаксимальное по модулю собственное значение λ1(A) ≈ {lam:.10e}")
    print(f"Число итераций k = {k}")
    print("Собственный вектор (нормированный по ∞-норме):")
    for i, xi in enumerate(x, 1):
        print(f"x{i} = {xi:.10e}")


if __name__ == "__main__":
    main()
