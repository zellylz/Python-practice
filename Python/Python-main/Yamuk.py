
# Fonksiyon tanımı
def f(x, y):
 return x * y * (1 + x)
# Sınırlar
a, b = 1, 2 
c, d = 1, 3 # x sınırları
# y sınırları
# Bölme sayıları
n = 3 # x için
m = 2 # y için
dx = (b - a) / n 
dy = (d - c) / m # 1/3
# 1
# x ve y noktaları
x_degerleri = [a + i * dx for i in range(n + 1)]
y_degerleri = [c + j * dy for j in range(m + 1)]
toplam_agirlikli = 0
# Çift döngü ile ağırlıklı toplam
for i, x in enumerate(x_degerleri):
 for j, y in enumerate(y_degerleri):
# Köşe noktalar
  if (i == 0 or i == n) and (j == 0 or j == m):
   agirlik = 1
# Kenar noktalar
  elif (i == 0 or i == n) or (j == 0 or j == m):
   agirlik = 2
# İç noktalar
else:
 agirlik = 4
deger = f(x, y)
toplam_agirlikli += agirlik * deger
# Yamuk formülü
I = (dx * dy / 4) * toplam_agirlikli
print("Toplam ağırlıklı değer:", toplam_agirlikli)
print("Sonuç: I ≈", round(I, 6))