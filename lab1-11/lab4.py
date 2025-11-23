import math


def y_func(x, q):
    return math.log(1.0 + x ** (1.0 / q))


def det3(a, b, c, d, e, f, g, h, i):
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def main():
    try:
        q = int(input("Введите q (1..3): "))
        n = int(input("Введите n (10..50): "))
    except ValueError:
        print("Некорректный ввод")
        return

    a = 0.0
    b = 1.0
    h = (b - a) / n
    N = n + 1

    xs = [0.0] * N
    ys = [0.0] * N
    for j in range(N):
        xj = a + j * h
        xs[j] = xj
        ys[j] = y_func(xj, q)

    s_x1 = s_x2 = s_x3 = s_x4 = 0.0
    s_y = s_xy = s_x2y = 0.0
    for j in range(N):
        x = xs[j]
        y = ys[j]
        x2 = x * x
        x3 = x2 * x
        x4 = x2 * x2
        s_x1 += x
        s_x2 += x2
        s_x3 += x3
        s_x4 += x4
        s_y += y
        s_xy += x * y
        s_x2y += x2 * y

    invN = 1.0 / N
    m1 = s_x1 * invN
    m2 = s_x2 * invN
    m3 = s_x3 * invN
    m4 = s_x4 * invN
    K01 = s_y * invN
    K11 = s_xy * invN
    K21 = s_x2y * invN

    D = det3(1.0, m1, m2,
             m1, m2, m3,
             m2, m3, m4)
    D0 = det3(K01, m1, m2,
              K11, m2, m3,
              K21, m3, m4)
    D1 = det3(1.0, K01, m2,
              m1, K11, m3,
              m2, K21, m4)
    D2 = det3(1.0, m1, K01,
              m1, m2, K11,
              m2, m3, K21)

    c0 = D0 / D
    c1 = D1 / D
    c2 = D2 / D

    phi = [0.0] * N
    eps = [0.0] * N
    for j in range(N):
        x = xs[j]
        ph = c0 + c1 * x + c2 * x * x
        phi[j] = ph
        eps[j] = ph - ys[j]

    print(f"c0 = {c0:.10f}")
    print(f"c1 = {c1:.10f}")
    print(f"c2 = {c2:.10f}\n")

    print("j   x_j               y_j               phi_j             eps_j")
    for j in range(N):
        print(f"{j:2d}  {xs[j]: .10f}  {ys[j]: .10f}  {phi[j]: .10f}  {eps[j]: .10e}")

    abs_eps = [abs(e) for e in eps]
    eps_max = max(abs_eps)
    mean_sq = sum(e * e for e in eps) * invN
    eps_m = math.sqrt(mean_sq)

    print("\nε_max =", f"{eps_max:.10e}")
    print("Средний квадрат погрешности =", f"{mean_sq:.10e}")
    print("Среднеквадратичная погрешность ε_m =", f"{eps_m:.10e}")


if __name__ == "__main__":
    main()
