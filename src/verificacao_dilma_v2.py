"""Consultas LRA para o modelo; não compila código Lean."""
from sympy import And, Or, symbols, satisfiable, __version__

a, c, x, y, b, B, k = symbols('a c x y b B k', real=True)
H = And(a >= 0, c > a)
G = And(a > 0, c > a)
F = And(a >= 0, c >= a, c <= a)
U = (a-c, -c, -a-c)
seen = set()


def check(n, label, formula, expected):
    assert formula not in seen, ('Consulta repetida', n)
    seen.add(formula)
    result = satisfiable(formula, use_lra_theory=True)
    actual = 'UNSAT' if result is False else 'SAT'
    assert actual == expected, (n, label, result)
    print(f'{n:02} | {label} | {actual} | OK')


if __name__ == '__main__':
    print('SymPy', __version__)
    check(1, 'Hipóteses consistentes', H, 'SAT')
    labels = ('Vitória não negativa', 'Empate não negativo',
              'Derrota não negativa')
    for n, label, u in zip(range(2, 5), labels, U):
        check(n, label, And(H, u >= 0), 'UNSAT')
    check(5, 'Necessidade da perda estrita',
          And(a >= 0, *(u < 0 for u in U), c <= a), 'UNSAT')
    check(6, 'Vitória não nula na fronteira',
          And(F, Or(a-c > 0, a-c < 0)), 'UNSAT')
    check(7, 'Ganho positivo na fronteira',
          And(F, Or(*(u > 0 for u in U))), 'UNSAT')
    check(8, 'Soma negativa com ganho positivo',
          And(x+y < 0, x > 0, y < 0), 'SAT')
    check(9, 'Soma do conflito não negativa',
          And(c > 0, -2*c >= 0), 'UNSAT')
    check(10, 'Contraexemplo ao critério geral',
          And(b <= B, B < k, b-k >= 0), 'UNSAT')
    check(11, 'Desvio não prejudicial em (E,E)',
          And(G, -a-c >= -c), 'UNSAT')
    check(12, 'Ganho quando c >= a',
          And(a >= 0, c >= a, Or(*(u > 0 for u in U))),
          'UNSAT')
    check(13, 'Ausência de ganho quando c < a',
          And(a >= 0, c < a, *(u <= 0 for u in U)),
          'UNSAT')
    check(14, 'Limiar de risco de (N,N)',
          And(G, Or(And(c-a > a, c <= 2*a),
                    And(c-a <= a, c > 2*a))), 'UNSAT')
    check(15, 'Limiar de risco de (E,E)',
          And(G, Or(And(a > c-a, c >= 2*a),
                    And(a <= c-a, c < 2*a))), 'UNSAT')
    assert len(seen) == 15
    print(f'TOTAL: {len(seen)}/15 consultas aprovadas.')
