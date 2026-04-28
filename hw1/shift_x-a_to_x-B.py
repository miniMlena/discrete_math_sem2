from decimal import Decimal

def shift_polynom_to_x_minus_a_basis(A, a, B):
    n = len(A) - 1
    res = [Decimal(0)] * (n + 1)
    C = B - a # все аналогично прошлой задаче, но замена теперь t = x-B = x-a +a-B
    # x-a = t + B-a, т.е. просто вместо а в прошлом задании ставим B-a

    for a_i in reversed(A):
        res[1:] = res[:-1]
        res[0] = Decimal(0)

        for k in range(1, n + 1):
            res[k-1] += res[k] * C
        res[0] += a_i

    return res

a = Decimal(input("Введите число а: "))
F = [Decimal(i) for i in input("Введите коэффициенты, начиная с младшего: ").split()]
B = Decimal(input("Введите число B: "))

G = shift_polynom_to_x_minus_a_basis(F, a, B)
print("Разложение данного многочлена по степеням (х - B): ", *[str(g) for g in G])