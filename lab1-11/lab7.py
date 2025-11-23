import math
import random


def rho(x1, x2, x3, a, p, q):
    v = 1.0
    xs = (x1, x2, x3)
    for i in range(3):
        v *= math.exp(-p[i] * abs(xs[i] - a[i]) ** q[i])
    return v


def monte_carlo(N, R, a, p, q):
    R1, R2, R3 = R
    vol_W = 8.0 * R1 * R2 * R3
    m = 0
    s_rho = 0.0
    for _ in range(N):
        x1 = (2.0 * random.random() - 1.0) * R1
        x2 = (2.0 * random.random() - 1.0) * R2
        x3 = (2.0 * random.random() - 1.0) * R3
        if (x1 / R1) ** 2 + (x2 / R2) ** 2 + (x3 / R3) ** 2 <= 1.0:
            m += 1
            s_rho += rho(x1, x2, x3, a, p, q)
    if m == 0:
        return 0.0, 0.0
    V_est = vol_W * m / N
    I_est = vol_W * s_rho / N
    return I_est, V_est


def read_triplet(prompt):
    vals = []
    for i in range(1, 4):
        vals.append(float(input(f"{prompt}{i}: ")))
    return vals


def main():
    print("Вычисление объемного заряда методом Монте-Карло")
    R = read_triplet("Введите полуоси эллипсоида R")
    print("Параметры функции плотности ρ(x) = Π exp(-p_i |x_i - a_i|^{q_i})")
    a = read_triplet("a")
    p = read_triplet("p")
    q = read_triplet("q")
    N_list_str = input("Введите значения N через пробел (например: 100 300 1000 3000 10000): ")
    N_list = [int(s) for s in N_list_str.split() if s]

    print("\nR =", R)
    print("a =", a)
    print("p =", p)
    print("q =", q)
    print("\n   N          I~(N)                |V~(N)|")
    for N in N_list:
        I_est, V_est = monte_carlo(N, R, a, p, q)
        print(f"{N:6d}  {I_est: .10e}  {V_est: .10e}")


if __name__ == "__main__":
    main()
