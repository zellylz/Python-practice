# 1. Kullanıcıdan ad alma
ad = input("Adınızı giriniz: ")
# 2. Kullanıcıdan yaş alma (int dönüşümü)
yas = int(input("Yaşınızı giriniz: "))
# 3. Üç ürün fiyatını alma (float dönüşümü)
fiyat1 = float(input("1. ürünün fiyatını giriniz: "))
fiyat2 = float(input("2. ürünün fiyatını giriniz: "))
fiyat3 = float(input("3. ürünün fiyatını giriniz: "))
# 4. Toplam tutarı hesaplama
toplam = fiyat1 + fiyat2 + fiyat3
# 5. Yaşa göre indirim
indirim_orani = 0
if yas < 18:
 indirim_orani = 0.10
elif yas > 65:
 indirim_orani = 0.15
# İndirimli tutar
toplam = toplam - (toplam * indirim_orani)
# 6. Toplam 500 TL'den fazlaysa ek %5 indirim
if toplam > 500:
 toplam = toplam - (toplam * 0.05)
# 7. KDV (%18) ekleme
kdv = toplam * 0.18
son_tutar = toplam + kdv
# 8. Sonuçları yazdırma
print("\n--- Alışveriş Özeti ---")
print("Müşteri adı:", ad)
print("Yaş:", yas)
print("KDV dahil ödenecek tutar:", round(son_tutar, 2), "TL")
print("İyi alışverişler", ad + "!")