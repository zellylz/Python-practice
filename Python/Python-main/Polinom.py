def polinom_hesapla(a, b, c, x):
    # f(x) = ax^2 + bx + c
    return a * (x ** 2) + b * x + c

def liste_ortalaması(sayilar):
    if len(sayilar) == 0:
        return 0
    toplam = 0
    for s in sayilar:
        toplam += s
    return toplam / len(sayilar)

def standart_sapma(sayilar):
    if len(sayilar) == 0:
        return 0
    ort = liste_ortalaması(sayilar)
    fark_kare_toplam = 0
    for s in sayilar:
        fark = s - ort
        fark_kare_toplam += fark ** 2
    varyans = fark_kare_toplam / len(sayilar)
    return varyans ** 0.5

# ÖRNEK KULLANIM
print("Polinom sonucu:", polinom_hesapla(1, -3, 2, 5)) 
print("Liste ortalaması:", liste_ortalaması([10, 20, 30, 40, 50])) 
print("Standart sapma:", round(standart_sapma([2, 4, 6, 8, 10]), 2)) # 12
# 30.0
# 2.83