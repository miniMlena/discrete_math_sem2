from typing import List

def normalize_polynomials(F: List[float], G: List[float]) -> None:
    degree = max(len(F), len(G))
    F.extend([0.0] * (degree - len(F)))
    G.extend([0.0] * (degree - len(G)))

def calculate_value_of_polynomial(F: List[float], x: float) -> float:
    res = 0
    for i in range(len(F)):
        res += F[i] * x ** i
    return res

def find_limit_num(F: List[float], G: List[float], a: float) -> float | None:
    if calculate_value_of_polynomial(G, a) == 0:
        return None
    else:
        return calculate_value_of_polynomial(F, a) / calculate_value_of_polynomial(G, a)

def find_limit_inf(F: List[float], G: List[float]) -> float | None:
    if F[-1] != 0 and G[-1] == 0:
        return None
    elif F[-1] == 0 and G[-1] != 0:
        return 0.0
    else:
        return F[-1] / G[-1]

F = [float(i) for i in input('Type coefficients of f(x) starting from the youngest: ').split()]
G = [float(i) for i in input('Type coefficients of g(x) starting from the youngest: ').split()]

normalize_polynomials(F, G)

A = float(input("Type a value that x approaches to: "))

print("limit of f(x)/g(x) while x->inf:", find_limit_inf(F, G) if find_limit_inf(F, G) else 'inf')
print(f"limit of f(x)/g(x) while x->{A}:", find_limit_num(F, G, A) if find_limit_num(F, G, A) else 'inf')