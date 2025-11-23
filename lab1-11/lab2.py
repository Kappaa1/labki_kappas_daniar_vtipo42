import math


def f(x, l, k, m):
    return math.exp(-x ** l) - x ** k * math.sin(math.pi * x ** m / 2.0)


def dichotomy(a, b, eps, imax, l, k, m):
    fa = f(a, l, k, m)
    fb = f(b, l, k, m)
    if fa * fb > 0:
        return None, 0
    c = (a + b) / 2.0
    for i in range(1, imax + 1):
        c = (a + b) / 2.0
        fc = f(c, l, k, m)
        if abs(fc) < eps or (b - a) / 2.0 < eps:
            return c, i
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    return c, imax


def secant(x0, x1, eps, imax, l, k, m):
    f0 = f(x0, l, k, m)
    f1 = f(x1, l, k, m)
    x2 = x1
    for i in range(1, imax + 1):
        if f1 == f0:
            return x1, i
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        f2 = f(x2, l, k, m)
        if abs(x2 - x1) < eps or abs(f2) < eps:
            return x2, i
        x0, x1, f0, f1 = x1, x2, f1, f2
    return x2, imax


def read_param(name):
    while True:
        try:
            val = int(input(f"Введите {name} (1..4): "))
            if 1 <= val <= 4:
                return val
            else:
                print("Параметр должен быть от 1 до 4.")
        except ValueError:
            print("Введите целое число.")


def main():
    print("РЕШЕНИЕ НЕЛИНЕЙНОГО УРАВНЕНИЯ f(x)=0, вариант 8")
    try:
        eps = float(input("Введите eps (например 1e-6): "))
        if eps <= 0:
            raise ValueError
    except ValueError:
        eps = 1e-6
        print("Некорректный ввод, eps = 1e-6")

    l = read_param("l")
    k = read_param("k")
    m = read_param("m")

    a = 0.0
    b = 1.0
    imax = 30

    x0 = 0.2
    x1 = x0 + 50 * eps

    root_dich, it_dich = dichotomy(a, b, eps, imax, l, k, m)
    if root_dich is None:
        print("Метод дихотомии: на концах отрезка [0,1] функция имеет одинаковый знак.")
    else:
        print(f"Метод дихотомии: корень ≈ {root_dich:.10f}, итераций = {it_dich}")

    root_sec, it_sec = secant(x0, x1, eps, imax, l, k, m)
    print(f"Метод секущих:   корень ≈ {root_sec:.10f}, итераций = {it_sec}")


if __name__ == "__main__":
    main()
