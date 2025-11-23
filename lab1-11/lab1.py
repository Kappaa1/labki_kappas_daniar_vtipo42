import math


def f_variant8(x, l, k, m):
    """
    Вариант 8:
    f(x) = e^(-x^l) - x^k * sin(pi * x^m / 2)
    Параметры l, k, m принимают значения от 1 до 4.
    """
    return math.exp(-x ** l) - (x ** k) * math.sin(math.pi * (x ** m) / 2.0)


def main():
    print("АНАЛИЗ ПОСЛЕДОВАТЕЛЬНОСТИ ДАННЫХ (вариант 8)")
    print("f(x) = e^(-x^l) - x^k * sin(pi * x^m / 2)")
    print("Интервал: 0 <= x <= 1")

    # --- ввод n ---
    try:
        n = int(input("Введите n (рекомендуется 50–1000): "))
    except ValueError:
        n = 100
        print("Некорректный ввод, берём n = 100")

    # --- ввод параметров l, k, m ---
    def read_param(name):
        while True:
            try:
                val = int(input(f"Введите {name} (1..4): "))
                if 1 <= val <= 4:
                    return val
                else:
                    print("Параметр должен быть от 1 до 4.")
            except ValueError:
                print("Введите целое число!")

    l = read_param("l")
    k = read_param("k")
    m = read_param("m")

    # --- построение сетки по x и вычисление значений функции ---
    a = 0.0
    b = 1.0
    h = (b - a) / n       # шаг
    N = n + 1             # число точек

    xs = [0.0] * N        # массив x_i
    fs = [0.0] * N        # массив f_i

    for i in range(N):    # i = 0..n
        x_i = a + i * h
        f_i = f_variant8(x_i, l, k, m)
        xs[i] = x_i
        fs[i] = f_i

    # --- поиск max, min, сумм и подсчёт знаков ---
    f_max = fs[0]
    f_min = fs[0]
    i_max = 0
    i_min = 0

    sum_f = 0.0
    sum_f2 = 0.0
    n_pos = 0
    n_neg = 0

    for i in range(N):
        f_i = fs[i]

        if f_i > f_max:
            f_max = f_i
            i_max = i

        if f_i < f_min:
            f_min = f_i
            i_min = i

        sum_f += f_i
        sum_f2 += f_i * f_i

        if f_i > 0:
            n_pos += 1
        elif f_i < 0:
            n_neg += 1

    # --- среднее, средний квадрат, среднеквадратичное значение ---
    mean_f = sum_f / N
    mean_f2 = sum_f2 / N
    rms_f = math.sqrt(mean_f2)

    # --- относительное число положительных и отрицательных ---
    r_pos = n_pos / N
    r_neg = n_neg / N

    # --- среднеквадратичное отклонение от среднего ---
    sum_sq_dev = 0.0
    for f_i in fs:
        sum_sq_dev += (f_i - mean_f) ** 2
    std_dev = math.sqrt(sum_sq_dev / N)

    # --- вывод результатов ---
    print("\nРЕЗУЛЬТАТЫ ДЛЯ ВАРИАНТА 8")
    print("----------------------------------------")
    print(f"a = {a:.4f}, b = {b:.4f}, n = {n}, N = {N}, h = {h:.6f}")
    print("----------------------------------------")
    print("Максимум f_max = {:.10f} в узле i_max = {} (x = {:.6f})"
          .format(f_max, i_max, xs[i_max]))
    print("Минимум f_min = {:.10f} в узле i_min = {} (x = {:.6f})"
          .format(f_min, i_min, xs[i_min]))
    print("----------------------------------------")
    print("Среднее значение <f>        = {:.10f}".format(mean_f))
    print("Средний квадрат <f^2>       = {:.10f}".format(mean_f2))
    print("Среднеквадратичное fm       = {:.10f}".format(rms_f))
    print("----------------------------------------")
    print("Положительные: n+ = {}, p+ = {:.4f}".format(n_pos, r_pos))
    print("Отрицательные: n- = {}, p- = {:.4f}".format(n_neg, r_neg))
    print("----------------------------------------")
    print("Среднеквадратичное отклонение σ = {:.10f}".format(std_dev))


if __name__ == "__main__":
    main()
