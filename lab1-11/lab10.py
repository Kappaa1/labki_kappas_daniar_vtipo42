import math


def phi(x, m, n):
    return abs(x) ** m * abs(math.sin(x)) ** n


def golden_section(a, b, eps, m, n, kmax=50):
    tau = (math.sqrt(5.0) - 1.0) / 2.0
    y = a + (1.0 - tau) * (b - a)
    z = a + tau * (b - a)
    fy = phi(y, m, n)
    fz = phi(z, m, n)
    k = 0
    print("k    a_k             b_k             delta_k")
    while (b - a) / 2.0 > eps and k < kmax:
        k += 1
        if fy <= fz:
            b = z
            z = y
            fz = fy
            y = a + (1.0 - tau) * (b - a)
            fy = phi(y, m, n)
        else:
            a = y
            y = z
            fy = fz
            z = a + tau * (b - a)
            fz = phi(z, m, n)
        delta = b - a
        print(f"{k:2d}  {a: .10f}  {b: .10f}  {delta: .10e}")
    x_min = 0.5 * (a + b)
    f_min = phi(x_min, m, n)
    return x_min, f_min, k


def main():
    try:
        a = float(input("Введите левую границу a: "))
        b = float(input("Введите правую границу b: "))
        eps = float(input("Введите точность eps: "))
        m = int(input("Введите m (1 или 2): "))
        n = int(input("Введите n (1 или 2): "))
    except ValueError:
        print("Некорректный ввод")
        return
    if a >= b:
        print("Должно выполняться a < b")
        return
    if m not in (1, 2) or n not in (1, 2):
        print("m и n должны быть 1 или 2")
        return
    x_min, f_min, k = golden_section(a, b, eps, m, n)
    print("\nРезультат:")
    print(f"x̄ ≈ {x_min:.10f}")
    print(f"Φ(x̄) ≈ {f_min:.10e}")
    print(f"Число итераций k = {k}")


if __name__ == "__main__":
    main()
