def kitap_ekle(kitap_adi, yazar, yil, sayfa_sayisi):
    return {"ad": kitap_adi, "yazar": yazar, "yil": yil, "sayfa": sayfa_sayisi}

def kitap_ara(kutuphane, anahtar_kelime):
    anahtar = anahtar_kelime.lower().strip()
    sonuc = []
    for kitap in kutuphane:
        ad = kitap["ad"].lower()
        yazar = kitap["yazar"].lower()
        if anahtar in ad or anahtar in yazar:
            sonuc.append(kitap)
    return sonuc

def istaBsBk_hesapla(kutuphane):
    toplam_kitap = len(kutuphane)
    if toplam_kitap == 0:
        return {
            "toplam_kitap": 0,
            "ortalama_sayfa": 0,
            "en_yeni_kitap": "",
            "en_uzun_kitap": ""
        }

    toplam_sayfa = 0
    for kitap in kutuphane:
        toplam_sayfa += kitap["sayfa"]

    ortalama_sayfa = toplam_sayfa // toplam_kitap  # tam sayı isteniyor
    en_yeni = max(kutuphane, key=lambda k: k["yil"])
    en_uzun = max(kutuphane, key=lambda k: k["sayfa"])

    return {
        "toplam_kitap": toplam_kitap,
        "ortalama_sayfa": ortalama_sayfa,
        "en_yeni_kitap": en_yeni["ad"],
        "en_uzun_kitap": en_uzun["ad"]
    }

def kitap_filtrele(kutuphane, min_yil, max_sayfa):
    sonuc = []
    for kitap in kutuphane:
        if kitap["yil"] >= min_yil and kitap["sayfa"] < max_sayfa:
            sonuc.append(kitap)
    return sonuc

# =========================
# MAIN PROGRAM
# =========================

kutuphane_listesi = []

kutuphane_listesi.append(kitap_ekle("Suç ve Ceza", "Dostoyevski", 1866, 671))
kutuphane_listesi.append(kitap_ekle("1984", "George Orwell", 1949, 328))
kutuphane_listesi.append(kitap_ekle("Simyacı", "Paulo Coelho", 1988, 208))
kutuphane_listesi.append(kitap_ekle("Sefiller", "Victor Hugo", 1862, 1463))

print("Kütüphane Yönetim Sistemine Hoş Geldiniz!\n")

aranan = input("Aramak istediğiniz kitap veya yazar: ")

sonuclar = kitap_ara(kutuphane_listesi, aranan)

print("\nArama Sonuçları:")

if len(sonuclar) == 0:
    print("Sonuç bulunamadı")
else:
    for k in sonuclar:
        print(f"- {k['ad']} - {k['yazar']} ({k['yil']}) - {k['sayfa']} sayfa")

istaBsBk = istaBsBk_hesapla(kutuphane_listesi)

print("\nKütüphane İstatistikleri:")
print("-------------------------")
print("Toplam Kitap Sayısı:", istaBsBk["toplam_kitap"])
print("Ortalama Sayfa Sayısı:", istaBsBk["ortalama_sayfa"])
print("En Yeni Kitap:", istaBsBk["en_yeni_kitap"])
print("En Uzun Kitap:", istaBsBk["en_uzun_kitap"])

print("\n1950 Sonrası ve 500 Sayfa Alt Kitaplar:")
print("-----------------------------------------")

filtrelenen = kitap_filtrele(kutuphane_listesi, 1950, 500)

if len(filtrelenen) == 0:
    print("Sonuç bulunamadı")
else:
    for k in filtrelenen:
        print(f"- {k['ad']} - {k['yazar']} ({k['yil']}) - {k['sayfa']} sayfa")