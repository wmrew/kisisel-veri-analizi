
sabit_sehirler = ("Ankara", "İstanbul", "İzmir")
aktif_mi = True





def kullanici_bilgisi_olustur(ad_soyad, yas, gelir, sehir):

    isim_duzenli = ad_soyad.title()


    ilk_harf = isim_duzenli[0]
    son_harf = isim_duzenli[-1]


    bosluk_index = isim_duzenli.find(" ")
    kisa_isim = isim_duzenli[:bosluk_index] if bosluk_index != -1 else isim_duzenli


    yas_int = int(yas)
    gelir_float = float(gelir)

    print(f"Sisteme hoş geldin {kisa_isim}! (Adının ilk harfi: '{ilk_harf}', son harfi: '{son_harf}')")


    kullanici = {
        "ad": isim_duzenli,
        "yas": yas_int,
        "sehir": sehir,
        "gelir": gelir_float,
        "harcamalar": [],
        "ilgi_alanlari": []
    }
    return kullanici



def harcama_ekle(kullanici, yeni_harcamalar):
    # Listeye eleman ekleme (append)
    for miktar in yeni_harcamalar:
        kullanici["harcamalar"].append(float(miktar))

    # İç içe liste örneği (Kategori ve Tutar)
    ornek_kategoriler = [["Market", 1200], ["Motor Bakımı", 850], ["Oyun", 450]]
    print(f"Örnek İç İçe Liste Verisi: {ornek_kategoriler[1][0]} -> {ornek_kategoriler[1][1]} TL")


def harcama_analizi(harcamalar):
    if not harcamalar:
        return 0


    toplam = sum(harcamalar)
    ortalama = toplam / len(harcamalar)
    en_yuksek = max(harcamalar)
    en_dusuk = min(harcamalar)


    son_iki_harcama = harcamalar[-2:] if len(harcamalar) >= 2 else harcamalar

    print(f"Toplam Harcama: {toplam} TL")
    print(f"Ortalama Harcama: {ortalama:.2f} TL")
    print(f"En Yüksek Harcama: {en_yuksek} TL | En Düşük Harcama: {en_dusuk} TL")
    print(f"Son Eklenen 2 Harcama (Slicing): {son_iki_harcama}")

    return ortalama



def ilgi_alani_temizleme(kullanici, ham_liste):
    # Liste -> Set -> Liste dönüşümü ile tekrarlı verileri silme
    temiz_set = set(ham_liste)
    temiz_liste = list(temiz_set)

    kullanici["ilgi_alanlari"] = temiz_liste
    print(f"Tekrarlardan Temizlenmiş İlgi Alanları: {temiz_liste}")



def gelir_durum_analizi(gelir, ortalama_harcama, aktif):
    # Bool kontrolü
    if aktif:
        if gelir > ortalama_harcama:
            print("Sonuç: Birikim yapabilirsin 💰")
        else:
            print("Sonuç: Harcamaların çok yüksek, dikkat etmelisin! ⚠️")


print("=" * 45)
print(" 📊 KİŞİSEL VERİ ANALİZ SİSTEMİ BAŞLIYOR 📊")
print("=" * 45)


profil = kullanici_bilgisi_olustur("emre gündüz", "22", "15000.50", "İzmir")

print("\n--- İlgi Alanları Güncellemesi ---")

ilgi_alanlari_girisi = ["Siber Güvenlik", "Gömülü Sistemler", "Minecraft", "Valorant", "Siber Güvenlik", "Motosiklet",
                        "Minecraft"]
ilgi_alani_temizleme(profil, ilgi_alanlari_girisi)

print("\n--- Harcama İşlemleri ---")

harcama_ekle(profil, [500, 1200, 850, 450, 300])
ortalama_tutar = harcama_analizi(profil["harcamalar"])

print("\n--- Finansal Karar ---")

gelir_durum_analizi(profil["gelir"], ortalama_tutar, aktif_mi)

print("\n--- 🗂️ Sisteme Kaydedilen Son Kullanıcı Sözlüğü (DICT) ---")

for anahtar, deger in profil.items():
    print(f"{anahtar.upper()}: {deger}")