from typing import List
from decimal import Decimal

def solve_eq_gauss(M: List[List[float]]):
    row_amount = len(M[0])
    col_amount = len(M)
    
    cur_row = 0
    pivots = [-1] * col_amount
    for i in range(col_amount):
        # ищем максимальный по модулю элемент в столбце, начиная с текущего ряда и ниже
        pivot_index = max(range(cur_row, row_amount), key=lambda x: abs(M[i][x]))
        if abs(M[i][pivot_index]) == 0:
            continue # столбец полностью из нулей, не надо его приводить

        # меняем местами строки
        for j in range(col_amount):
            M[j][cur_row], M[j][pivot_index] = M[j][pivot_index], M[j][cur_row]
        #print("После перестановки строк: ", M)

        pivots[i] = cur_row

        # Нормализуем ведущий элемент:
        pivot_val = M[i][cur_row]
        for k in range(i, col_amount):
            M[k][cur_row] /= pivot_val

        # Занулим все остальные строки, и выше, и ниже:
        for j in range(row_amount):
            if j != cur_row:
                factor = M[i][j]
                for k in range(col_amount):
                    M[k][j] -= factor *M[k][cur_row]
        #print('После зануления: ', M)
        cur_row += 1
        if cur_row >= row_amount:
            break

    #print('Итог: ', M)
    '''
    for i in range(row_amount):
        for j in range(col_amount):
            print(M[j][i], end='   ')
        print('\n')'''

    # Проверяем совместность:
    for r in range(row_amount):
        if all(M[c][r] == 0 for c in range(col_amount - 1)) and M[col_amount - 1][r] != 0:
            return None
        
    # выдаем частное решение:
    solution = [0] * (col_amount - 1)
    for i in range(col_amount):
        if pivots[i] != -1:
            solution[i] = M[col_amount - 1][pivots[i]]
    
    return solution

k = int(input('Напишите сколько многочленов будет в вашей линейной оболочке: '))
Lin = []
print('Введи коэффициенты многочленов вашей линейной оболочки, начиная с самых младших: ')
for i in range(k):
    g = [Decimal(a) for a in input(f'многочлен №{i + 1}: ').split()]
    Lin.append(g)

print('Введите коэффициенты многочлена, который вы хотите проверить на принадлежность этой линейной оболочке:')
f = [Decimal(a) for a in input().split()]

A = Lin
A.append(f)

sol = solve_eq_gauss(A)
if sol:
    sol = [float(s) for s in sol]
    print("Данный многочлен является частью линейной оболочки, разложение имеет следующие коэффициенты: ", sol)
else:
    print("Данный многочлен не принадлежит данной линейной оболочке")