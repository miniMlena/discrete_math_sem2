from typing import List
from decimal import Decimal
from math import factorial

def reverse_series(f: List[Decimal], n_koefs: int = 10) -> List[Decimal]:
    rev_f = [0] * n_koefs
    rev_f[0] = 1 / f[0]

    for i in range(1, n_koefs):
        others_sum = sum([f[k] * rev_f[i - k] for k in range(1, i + 1)])
        rev_f[i] = -rev_f[0] * others_sum

    return rev_f

print("Эта программа найдет первые n коэффициентов мультипликативного обратного к вашему степенному ряду!")
n = int(input("Введите n: "))
print("Доступные режимы:")
print("1 - Готовый ряд М Σ k=0 (x^k / k!)")
print("2 - Готовый ряд x^2 - x - 1")
print("3 - Ручной ввод кэффициентов")
mode = int(input("Выбереите режим: "))

if mode == 1:
    M = int(input("Введите М: "))
    f = [Decimal(1 / factorial(k)) for k in range(0, min(n, M + 1))]
    f.extend([0] * (n - len(f)))
elif mode == 2:
    f = [Decimal('-1'), Decimal('-1'), Decimal('1')]
    f.extend([0] * (n - len(f)))
elif mode == 3:
    f = [Decimal(i) for i in input(f"Введите первые {n} коэффициентов вашего ряда или меньше (недостающие будут приняты за 0): ").split()]
    if f[0] == 0:
        print("Свободный член не может быть нулем!")
        exit
    f.extend([0] * (n - len(f)))
else:
    print("Неизвестный режим!")
    exit

reversed_f = reverse_series(f, n)
print(f"Первые {n} коэффициентов обратного:", *reversed_f)