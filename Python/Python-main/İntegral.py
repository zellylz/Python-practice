def f(x):
    return x**3 - 2*x + 1

h = 0.5
x = [0, 0.5, 1.0, 1.5, 2.0]
fx = [f(i) for i in x]

# Trapez
I_trap = h * ((fx[0] + fx[-1]) / 2 + sum(fx[1:-1]))
print("Trapez:", I_trap)

# Simpson 3/8 (ilk 3 aralık)
I_s38 = (3*h/8) * (fx[0] + 3*fx[1] + 3*fx[2] + fx[3])

# Son aralık trapez
I_last = (h/2) * (fx[3] + fx[4])

I_simpson = I_s38 + I_last
print("Simpson 3/8:", I_simpson)

# Gerçek değer
import sympy as sp
x_sym = sp.symbols('x')
real = sp.integrate(x_sym**3 - 2*x_sym + 1, (x_sym, 0, 2))
print("Gerçek:", float(real))