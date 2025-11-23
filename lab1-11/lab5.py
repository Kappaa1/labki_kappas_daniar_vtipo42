import math


def y(x):
    return math.exp(x * x / 2.0)


def dy_exact(x):
    return x * math.exp(x * x / 2.0)


def d2y_exact(x):
    return (x * x + 1.0) * math.exp(x * x / 2.0)


def main():
    try:
        n = int(input("Введите n (20..100): "))
    except ValueError:
        print("Некорректный ввод")
        return
    if n < 20 or n > 100:
        print("n вне диапазона")
        return

    a = 0.0
    b = 1.0
    h = (b - a) / n
    N = n + 1

    xs = [0.0] * N
    yv = [0.0] * N
    dy = [0.0] * N
    d2y = [0.0] * N
    dy_num = [0.0] * N
    d2y_num = [0.0] * N
    e1 = [0.0] * N
    e2 = [0.0] * N

    for j in range(N):
        x = a + j * h
        xs[j] = x
        yv[j] = y(x)
        dy[j] = dy_exact(x)
        d2y[j] = d2y_exact(x)

    dy_num[0] = (-3.0 * yv[0] + 4.0 * yv[1] - yv[2]) / (2.0 * h)
    d2y_num[0] = (2.0 * yv[0] - 5.0 * yv[1] + 4.0 * yv[2] - yv[3]) / (h * h)

    dy_num[n] = (3.0 * yv[n] - 4.0 * yv[n - 1] + yv[n - 2]) / (2.0 * h)
    d2y_num[n] = (2.0 * yv[n] - 5.0 * yv[n - 1] + 4.0 * yv[n - 2] - yv[n - 3]) / (h * h)

    for j in range(1, n):
        dy_num[j] = (yv[j + 1] - yv[j - 1]) / (2.0 * h)
        d2y_num[j] = (yv[j + 1] - 2.0 * yv[j] + yv[j - 1]) / (h * h)

    for j in range(N):
        e1[j] = dy_num[j] - dy[j]
        e2[j] = d2y_num[j] - d2y[j]

    abs_e1 = [abs(x) for x in e1]
    abs_e2 = [abs(x) for x in e2]

    eps1_max = max(abs_e1)
    eps2_max = max(abs_e2)
    j1_max = abs_e1.index(eps1_max)
    j2_max = abs_e2.index(eps2_max)

    invN = 1.0 / N
    mean_sq1 = sum(x * x for x in e1) * invN
    mean_sq2 = sum(x * x for x in e2) * invN
    eps1_m = math.sqrt(mean_sq1)
    eps2_m = math.sqrt(mean_sq2)

    print(f"\nn = {n}, h = {h:.6f}\n")
    print("j   x_j           y_j            y'_точн        y'_числ        e1            y''_точн       y''_числ       e2")
    for j in range(N):
        print(f"{j:2d}  {xs[j]: .8f}  {yv[j]: .8f}  {dy[j]: .8f}  {dy_num[j]: .8f}  {e1[j]: .2e}  {d2y[j]: .8f}  {d2y_num[j]: .8f}  {e2[j]: .2e}")

    print("\nПервая производная:")
    print(f"ε1_max = {eps1_max:.6e}, j1_max = {j1_max}")
    print(f"Средний квадрат погрешности = {mean_sq1:.6e}")
    print(f"Среднеквадратичная погрешность ε1_m = {eps1_m:.6e}")

    print("\nВторая производная:")
    print(f"ε2_max = {eps2_max:.6e}, j2_max = {j2_max}")
    print(f"Средний квадрат погрешности = {mean_sq2:.6e}")
    print(f"Среднеквадратичная погрешность ε2_m = {eps2_m:.6e}")


if __name__ == "__main__":
    main()
