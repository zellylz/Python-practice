def f1(x):
    return x**3 - 2*x**2 - 5

a = 2
b = 4

for _ in range(4):
    c = (a + b) / 2
    if f1(a)*f1(c) < 0:
        b = c
    else:
        a = c

print("Kök:", c)


def f2(x):
    return x**3 + 4*x**2 - 10

a = 1
b = 2
epsilon = 1e-6
c_old = a

while True:
    c = (a + b) / 2
    if abs((c - c_old)/c) < epsilon:
        break
    if f2(a)*f2(c) < 0:
        b = c
    else:
        a = c
    c_old = c

print("Kök:", c)