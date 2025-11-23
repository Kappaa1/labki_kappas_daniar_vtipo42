import math


def phi(x, m, n):
    return abs(x) ** m * abs(math.sin(x)) ** n


def f_xy(x, y, a, b, beta, m, n):
    return (
        a * phi(x, m, n)
        + b * phi(y, m, n)
        + beta * (x * x + y * y)
    )


def golden_section_1d(func, left, right, eps, kmax=100):
    tau = (math.sqrt(5.0) - 1.0) / 2.0
    y = left + (1.0 - tau) * (right - left)
    z = left + tau * (right - left)
    fy = func(y)
    fz = func(z)
    k = 0
    while (right - left) / 2.0 > eps and k < kmax:
        k += 1
        if fy <= fz:
            right = z
            z = y
            fz = fy
            y = left + (1.0 - tau) * (right - left)
            fy = func(y)
        else:
            left = y
            y = z
            fy = fz
            z = left + tau * (right - left)
            fz = func(z)
    return 0.5 * (left + right)


def coordinate_descent(a, b, beta, m, n, eps, kmax=100):
    d = math.sqrt(a * a + b * b)
    alpha = math.sqrt(1.0 - beta * beta)

    x = d
    y = d
    fk = f_xy(x, y, a, b, beta, m, n)

    print(f"a = {a}, b = {b}, beta = {beta}, alpha = {alpha}")
    print("k    x_k              y_k              f(x_k,y_k)        delta_k")
    print(f"0  {x: .10f}  {y: .10f}  {fk: .10e}  {0.0: .10e}")

    for k in range(1, kmax + 1):
        def fx(t):
            return f_xy(t, y, a, b, beta, m, n)

        x_new = golden_section_1d(fx, -d, d, eps)

        def fy(t):
            return f_xy(x_new, t, a, b, beta, m, n)

        y_new = golden_section_1d(fy, -d, d, eps)

        fk_new = f_xy(x_new, y_new, a, b, beta, m, n)
        delta = math.sqrt((x_new - x) ** 2 + (y_new - y) ** 2)

        print(f"{k:2d}  {x_new: .10f}  {y_new: .10f}  {fk_new: .10e}  {delta: .10e}")

        if delta < eps or abs(fk_new - fk) < eps:
            return x_new, y_new, fk_new, k

        x, y, fk = x_new, y_new, fk_new

    return x, y, fk, kmax


def main():
    try:
        a = float(input("Введите параметр a: "))
        b = float(input("Введите параметр b: "))
        beta = float(input("Введите параметр β: "))
        m = int(input("Введите m (1 или 2): "))
        n = int(input("Введите n (1 или 2): "))
        eps = float(input("Введите ε (точность): "))
        kmax = int(input("Введите k_max: "))
    except ValueError:
        print("Некорректный ввод")
        return

    if m not in (1, 2) or n not in (1, 2):
        print("m и n должны быть 1 или 2")
        return

    x_min, y_min, f_min, k = coordinate_descent(a, b, beta, m, n, eps, kmax)

    print("\nРезультат:")
    print(f"x* ≈ {x_min:.10f}")
    print(f"y* ≈ {y_min:.10f}")
    print(f"f(x*,y*) ≈ {f_min:.10e}")
    print(f"Число итераций k = {k}")


if __name__ == "__main__":
    main()
