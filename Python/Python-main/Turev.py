# Fonksiyon tanımı
def f(x):
 return x**3
# Gerçek türev değeri
gercek_turev = 3.0
x0 = 1.0
# Adım uzunlukları
h_degerleri = [0.2, 0.1]
for h in h_degerleri:
 print("\nh =", h)
# İleri fark
ileri = (f(x0 + h) - f(x0)) / h
ileri_hata = abs(ileri - gercek_turev)
print(f"İleri Fark: {ileri:.6f}, Hata: {ileri_hata:.6f}")
# Geri fark
geri = (f(x0) - f(x0 - h)) / h
geri_hata = abs(geri - gercek_turev)
print(f"Geri Fark: {geri:.6f}, Hata: {geri_hata:.6f}")
# Merkezi fark
merkezi = (f(x0 + h) - f(x0 - h)) / (2 * h)
merkezi_hata = abs(merkezi - gercek_turev)
print(f"Merkezi Fark: {merkezi:.6f}, Hata: {merkezi_hata:.6f}")
#EKRAN ÇIKTISI
h = 0.2
#İleri Fark: 3.640000, Hata: 0.640000
#Geri Fark: 2.440000, Hata: 0.560000
#Merkezi Fark: 3.040000, Hata: 0.040000
h = 0.1
#İleri Fark: 3.310000, Hata: 0.310000
#Geri Fark: 2.710000, Hata: 0.290000
#Merkezi Fark: 3.010000, Hata: 0.010000