def ogrenci_bul(ogrenciler, numara):
    for ogr in ogrenciler:
        if ogr.get("numara") == numara:
            return ogr
    return None

def ogrenci_ekle(ogrenciler, numara, ad, soyad, sinif):
    if ogrenci_bul(ogrenciler, numara) is not None:
        print("Bu numaraya sahip öğrenci zaten var!")
        return False
    yeni = {
        "numara": numara,
        "ad": ad,
        "soyad": soyad,
        "sinif": sinif,
        "notlar": {},
        "devamsizlik": 0
    }
    ogrenciler.append(yeni)
    print("Öğrenci eklendi.")
    return True

def ogrenci_sil(ogrenciler, numara):
    ogr = ogrenci_bul(ogrenciler, numara)
    if ogr is None:
        print("Öğrenci bulunamadı!")
        return False
    ogrenciler.remove(ogr)
    print("Öğrenci silindi.")
    return True

def not_ekle(ogrenciler, numara, ders, not_degeri):
    ogr = ogrenci_bul(ogrenciler, numara)
    if ogr is None:
        print("Öğrenci bulunamadı!")
        return False
    if not (0 <= not_degeri <= 100):
        print("Geçersiz not! Not 0-100 arasında olmalı.")
        return False
    ogr["notlar"][ders] = not_degeri
    print("Not eklendi/güncellendi.")
    return True

def devamsizlik_ekle(ogrenciler, numara, gun_sayisi):
    ogr = ogrenci_bul(ogrenciler, numara)
    if ogr is None:
        print("Öğrenci bulunamadı!")
        return False
    if gun_sayisi < 0:
        print("Negatif devamsızlık eklenemez!")
        return False
    ogr["devamsizlik"] += gun_sayisi
    print("Devamsızlık güncellendi.")
    return True

def ogrenci_ara(ogrenciler, arama_terimi):
    terim = str(arama_terimi).strip().lower()
    bulunanlar = []
    for ogr in ogrenciler:
        numara_str = str(ogr.get("numara", ""))
        ad = str(ogr.get("ad", "")).lower()
        soyad = str(ogr.get("soyad", "")).lower()
        if terim in numara_str or terim in ad or terim in soyad:
            bulunanlar.append(ogr)
    return bulunanlar

def ortalama_hesapla(notlar_dict):
    if not notlar_dict:
        return 0.0
    toplam = sum(notlar_dict.values())
    return toplam / len(notlar_dict)

def sinif_istatistikleri(ogrenciler):
    dagilim = {}
    for ogr in ogrenciler:
        s = ogr.get("sinif")
        dagilim[s] = dagilim.get(s, 0) + 1
    return dagilim

def basari_durumu_hesapla(ogrenciler):
    basarili = 0
    basarisiz = 0
    for ogr in ogrenciler:
        ort = ortalama_hesapla(ogr.get("notlar", {}))
        if ort >= 50:
            basarili += 1
        else:
            basarisiz += 1
    return basarili, basarisiz

def ogrenci_detay_yazdir(ogr):
    ort = ortalama_hesapla(ogr.get("notlar", {}))
    durum = "Gecti" if ort >= 50 else "Kaldi"
    print("\nOGRENCI DETAYI:")
    print("-------------------")
    print("Numara:", ogr.get("numara"))
    print("Ad Soyad:", ogr.get("ad"), ogr.get("soyad"))
    print("Sinif:", ogr.get("sinif"))
    print("Notlar:")
    notlar = ogr.get("notlar", {})
    if not notlar:
        print(" - (Not girilmemis)")
    else:
        for ders, nd in notlar.items():
            print(f" - {ders}: {nd}")
    print("Ortalama:", f"{ort:.2f}")
    print("Devamsizlik:", ogr.get("devamsizlik"), "gun")
    print("Durum:", durum)

def tum_ogrencileri_listele(ogrenciler):
    if not ogrenciler:
        print("Listelenecek ogrenci yok.")
        return
    print("\nTUM OGRENCILER")
    print("-------------------")
    for ogr in ogrenciler:
        ort = ortalama_hesapla(ogr.get("notlar", {}))
        print(f"{ogr['numara']} - {ogr['ad']} {ogr['soyad']} | Sinif: {ogr['sinif']} | Ort: {ort:.2f} | Dev: {ogr['devamsizlik']} gun")

def istatistikler_ve_raporlar(ogrenciler):
    toplam_ogr = len(ogrenciler)
    dagilim = sinif_istatistikleri(ogrenciler)
    basarili, basarisiz = basari_durumu_hesapla(ogrenciler)

    if toplam_ogr > 0:
        basarili_yuzde = (basarili / toplam_ogr) * 100
        basarisiz_yuzde = (basarisiz / toplam_ogr) * 100
    else:
        basarili_yuzde = basarisiz_yuzde = 0

    if toplam_ogr > 0:
        ortalamalar = [ortalama_hesapla(o.get("notlar", {})) for o in ogrenciler]
        genel_ortalama = sum(ortalamalar) / toplam_ogr
    else:
        genel_ortalama = 0.0

    en_yuksek = max(ogrenciler, key=lambda o: ortalama_hesapla(o.get("notlar", {})))
    en_dusuk = min(ogrenciler, key=lambda o: ortalama_hesapla(o.get("notlar", {})))

    dev10 = [o for o in ogrenciler if o.get("devamsizlik", 0) > 10]

    print("\nISTATISTIKLER:")
    print("-------------------")
    print("Toplam Ogrenci:", toplam_ogr)
    print("Sinif Dagilimi:")
    for sinif, sayi in sorted(dagilim.items()):
        print(f" - {sinif}. Sinif: {sayi}")

    print("Basarili:", basarili, f"(%{basarili_yuzde:.0f})")
    print("Basarisiz:", basarisiz, f"(%{basarisiz_yuzde:.0f})")
    print("Genel Ortalama:", f"{genel_ortalama:.2f}")

    print("En Yuksek:", en_yuksek["ad"], en_yuksek["soyad"])
    print("En Dusuk:", en_dusuk["ad"], en_dusuk["soyad"])

    print("Devamsizlik >10:")
    for o in dev10:
        print(o["ad"], o["soyad"])

def ornek_veri_olustur():
    return [
        {"numara": 1001, "ad": "Ahmet", "soyad": "Yilmaz", "sinif": 9, "notlar": {"Matematik": 85}, "devamsizlik": 2},
        {"numara": 1002, "ad": "Ayse", "soyad": "Demir", "sinif": 9, "notlar": {"Matematik": 92}, "devamsizlik": 0}
    ]

def menu():
    ogrenciler = ornek_veri_olustur()
    while True:
        print("\n1- Ekle  2- Sil  3- Not  4- Devamsizlik  5- Ara  6- Liste  7- Rapor  8- Cikis")
        secim = input("Secim: ")

        if secim == "1":
            num = int(input("Numara: "))
            ad = input("Ad: ")
            soyad = input("Soyad: ")
            sinif = int(input("Sinif: "))
            ogrenci_ekle(ogrenciler, num, ad, soyad, sinif)

        elif secim == "8":
            break

if __name__ == "__main__":
    menu()