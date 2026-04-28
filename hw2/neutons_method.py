from typing import Tuple
import math

def f_1(x):
    return math.sin(x) - 2 * x ** 2 + 0.5

def df_1(x):
    return math.cos(x) - 4 * x

def construct_f_2(n_a, a):
    def made_f_2(x):
        return x ** n_a - a
    return made_f_2

def construct_df_2(n_a):
    def made_df_2(x):
        return n_a * x ** (n_a - 1)
    return made_df_2

def f__2(x, n_a, a):
    return x ** n_a - a

def df__2(x, n_a):
    return n_a * x ** (n_a - 1)

def f_3(x):
    return math.sqrt(1 - x ** 2) - math.exp(x) + 0.1

def df_3(x):
    return -x / math.sqrt(1 - x ** 2) - math.exp(x)

def f_4(x):
    return x**6 - 5 * x**3 - 2

def df_4(x):
    return 6 * x ** 5 - 15 * x ** 2

def f_5(x):
    return math.log2(x) - 1 / (1 + x ** 2)

def df_5(x):
    return 1 / (x * math.log(2)) + 2*x / (1 + x**2)**2

def f_6(x):
    return math.sin(x / 2) - 1

def df_6(x):
    return 0.5 * math.cos(x / 2)

def f_7(x):
    return math.log(x) - 1

def df_7(x):
    return 1 / x

def neutons_method(f, df, x, eps, max_iters=100) -> Tuple[float, int]:
    print('№ итерации      значение х          значение f(x)')
    print('-'*55)
    for i in range(max_iters):
        print(f'{i+1}         {x:20} {f(x):25}')
        if abs(f(x)) < eps:
            return x, i+1
    
        x = x - f(x)/df(x)

    return None, max_iters

def find_roots(f, df, eps, a=-10, b=10, step=0.1, max_roots=3):
    roots = []
    x_left = a
    while x_left < b and len(roots) < max_roots:
        x_right = x_left + step
        if x_right > b:
            x_right = b

        f_left = f(x_left)
        f_right = f(x_right)

        if f_left * f_right <= 0:
            x0 = (x_left + x_right) / 2
            root , n_iter = neutons_method(f, df, x0, eps)

            if root:
                if all(abs(r - root) > eps for r in roots):
                    roots.append(root)
                    print(f'Найден корень х = {root} за {n_iter} итераций\n')
            else:
                print(f'Достигнуто максимальное число итераций:{n_iter}\n')
        
        x_left = x_right
    
    roots.sort(key=abs)
    return roots

n = int(input('Введите показатель приближения (эпсилон = 10^(-n) ): '))
print("Доступные уравнения:")
print("** Все уравнения приводятся к виду f(x) = 0")
print("1) sin(x) - 2*x^2 + 0.5 = 0")
print("2) x^n = a")
print("3) sqrt(1 - x^2) - e^x + 0,1 = 0")
print("4) x^6 = 5*x^3 + 2")
print("5) log2(x) = 1/(1 + x^2)")
print("6) sin(x/2) = 1")
print("7) ln(x) = 1")
func = int(input("Выберите уравнение: "))
if func == 1:
    print('Найденные корни: ', *find_roots(f_1, df_1, 10 ** (-n), -5, 5))
elif func == 2:
    while ((n_a := int(input("Введите показатель n: "))) <= 0):
        print("Показатель должен быть натуральным!")
    while ((a := float(input("Введите значение a: "))) <= 0):
        print("Значение должно быть положительным!")
    f_2 = construct_f_2(n_a, a)
    df_2 = construct_df_2(n_a)
    print('Найденные корни: ', *find_roots(f_2, df_2, 10 ** (-n), 0, max(1, a)))
elif func == 3:
    print('Найденные корни: ', *find_roots(f_3, df_3, 10 ** (-n), -1, 1))
elif func == 4:
    print('Найденные корни: ', *find_roots(f_4, df_4, 10 ** (-n), -10, 10))
elif func == 5:
    print('Найденные корни: ', *find_roots(f_5, df_5, 10 ** (-n), 1, 4))
elif func == 6:
    roots = []
    roots.append(neutons_method(f_6, df_6, 3, 10 ** (-n))[0])
    roots.append(neutons_method(f_6, df_6, 9, 10 ** (-n))[0])
    roots.append(neutons_method(f_6, df_6, 15, 10 ** (-n))[0])
    print('Найденные корни: ', *roots)
elif func == 7:
    print('Найденные корни: ', *find_roots(f_7, df_7, 10 ** (-n), 1, 5))
else:
    print("Неизвестная команда")