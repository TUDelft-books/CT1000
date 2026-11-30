import sympy as sym

F, delta_T, EI, EA, alpha, L1, L2, L3, h = sym.symbols('F delta_T EI EA alpha L1 L2 L3 h')

L1 = sym.Integer(5)
L2 = sym.Integer(4)
h = sym.Rational(4)/10
alpha = sym.nsimplify(1e-5)
delta_T = sym.Integer(34)
EI = sym.Integer(5000)
EA = sym.Integer(200)
F = sym.Integer(17)

#alpha = sym.Rational(1e-4)

N = sym.symbols('N')

w1 = N * L2 / EA

T = alpha * delta_T / h * EI

print('T =', T)

w2 = (F-N) * L1**3 / (EI * 3) - T * L1**2 / (EI * 2)

eq1 = sym.Eq(w1, w2)
print(eq1.simplify())
N = sym.solve(eq1, N)[0]

print('N =', N)
