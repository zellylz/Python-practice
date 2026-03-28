import pandas as pd
import matplotlib.pyplot as plt
import random

df = pd.read_csv("Kidem_ve_Maas_VeriSeti.csv")

x = df[df.columns[0]].values
y = df[df.columns[1]].values

def maliyet(x, y, w, b):
    n = len(x)
    toplam = 0
    for i in range(n):
        y_hat = w*x[i] + b
        toplam += (y_hat - y[i])**2
    return toplam / (2*n)

def gradient_descent(x, y, w, b, alpha=0.0001, iter=1000):
    n = len(x)
    for _ in range(iter):
        dw = 0
        db = 0
        for i in range(n):
            y_hat = w*x[i] + b
            fark = y_hat - y[i]
            dw += fark * x[i]
            db += fark
        dw /= n
        db /= n
        w -= alpha * dw
        b -= alpha * db
    return w, b

w = random.uniform(-1,1)
b = random.uniform(-1,1)

w, b = gradient_descent(x, y, w, b)

print("w:", w)
print("b:", b)