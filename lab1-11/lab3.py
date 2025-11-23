import math


def y_func(x, a, b, k, m):
    return (a + b * (x ** m)) ** (-k)


def main():
    try:
        a = float(input("Введите a (1..5): "))
        b = float(input("Введите b (1..5): "))
        k = int(input("Введите k (1..4): "))
        m = int(input("Введите m (1..4): "))
        n = int(input("Введите n (20..100): "))
    except ValueError:
        print("Некорректный ввод")
        return

    h = 1.0 / n
    N = n + 1

    xs = [0.0] * N
    ys = [0.0] * N
    for j in range(N):
        xj = j * h
        xs[j] = xj
        ys[j] = y_func(xj, a, b, k, m)

    delta1 = [0.0] * (N - 1)
    for j in range(N - 1):
        delta1[j] = ys[j + 1] - ys[j]

    div2 = [0.0] * (N - 2)
    for j in range(N - 2):
        div2[j] = (delta1[j + 1] - delta1[j]) / (2.0 * h * h)

    mh = n - 1
    eps_list = [0.0] * mh

    print("j   x_(j+1/2)           P(x)                y(x)                eps")
    for j in range(mh):
        xh = xs[j] + 0.5 * h
        pj = ys[j] + (xh - xs[j]) * (delta1[j] / h) + (xh - xs[j]) * (xh - xs[j + 1]) * div2[j]
        y_true = y_func(xh, a, b, k, m)
        eps = pj - y_true
        eps_list[j] = eps
        print(f"{j:2d}  {xh: .10f}  {pj: .10f}  {y_true: .10f}  {eps: .10e}")

    abs_eps = [abs(e) for e in eps_list]
    eps_max = max(abs_eps)
    sq_sum = sum(e * e for e in eps_list)
    mean_sq = sq_sum / mh
    eps_m = math.sqrt(mean_sq)

    print("\nε_max =", f"{eps_max:.10e}")
    print("Средний квадрат погрешности =", f"{mean_sq:.10e}")
    print("Среднеквадратичная погрешность ε_m =", f"{eps_m:.10e}")


if __name__ == "__main__":
    main()
