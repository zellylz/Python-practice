import math
x = 0.3
print("=" * 60, "TAYLOR SERİSİ İLE cos(0.3) HESAPLAMA", "=" * 60)
toplam = 0.0
# Terim 1: 1
terim1 = 1.0
toplam += terim1
print(f"Terim 1: {terim1:.10f}, Toplam: {toplam:.10f}")
# Terim 2: -x^2 / 2!
terim2 = -(x**2) / 2
toplam += terim2
print(f"Terim 2: {terim2:.10f}, Toplam: {toplam:.10f}")
# Terim 3: +x^4 / 4!
# 4! = 24
terim3 = (x**4) / 24
toplam += terim3
print(f"Terim 3: {terim3:.10f}, Toplam: {toplam:.10f}")
# Terim 4: -x^6 / 6!
# 6! = 720
terim4 = -(x**6) / 720
toplam += terim4
print(f"Terim 4: {terim4:.10f}, Toplam: {toplam:.10f}")
print("=" * 60)
print(f"Taylor Serisi Sonucu: {toplam:.10f}")
gercek = math.cos(x)
print(f"Gerçek Değer (cos(0.3)): {gercek:.10f}")
mutlak_hata = abs(toplam - gercek)
print(f"Mutlak Hata: {mutlak_hata:.7e}")