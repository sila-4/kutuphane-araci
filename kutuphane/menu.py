
"""Kütüphane uygulamasının etkileşimli menüsünü yönetir."""

from datetime import date
from pathlib import Path

from kutuphane.veri import (
    uyeleri_yukle,
    kitaplari_yukle,
    oduncleri_yukle
)
from kutuphane.rapor import (
    gecikenleri_bul,
    uye_cezasi_hesapla,
    metin_raporu_olustur,
    json_raporu_yaz
)


def verileri_yukle():
    """CSV dosyalarındaki bütün verileri yükler."""

    uyeler, atlanan_uye = uyeleri_yukle()
    kitaplar, atlanan_kitap = kitaplari_yukle()
    oduncler, atlanan_odunc = oduncleri_yukle()

    toplam_atlanan = atlanan_uye + atlanan_kitap + atlanan_odunc

    if toplam_atlanan > 0:
        print(f"Uyari: {toplam_atlanan} hatali satir atlandi.")

    return uyeler, kitaplar, oduncler


def menu_goster() -> None:
    """Kullanıcıya işlem menüsünü gösterir."""

    print("\n================================")
    print("     KUTUPHANE YONETIM ARACI")
    print("================================")
    print("1 - Uyeleri listele")
    print("2 - Kitaplari listele")
    print("3 - Odunc kayitlarini listele")
    print("4 - Geciken kitaplari goster")
    print("5 - Uye cezasini sorgula")
    print("6 - Metin raporu olustur")
    print("7 - JSON raporu olustur")
    print("8 - Kitap adına göre ara")
    print("0 - Cikis")
    print("================================")


def uyeleri_goster(uyeler) -> None:
    """Kütüphane üyelerini ekrana yazdırır."""

    for uye in uyeler:
        print(uye.uye_id, "-", uye.tam_ad())


def kitaplari_goster(kitaplar) -> None:
    """Kütüphanedeki kitapları ekrana yazdırır."""

    for kitap in kitaplar:
        print(kitap.kitap_id, "-", kitap.kitap_bilgisi())


def kitap_ara(kitaplar: list, aranan: str) -> None:
    """Kitap adında aranan kelimeyi içeren kitapları bulur."""

    bulunanlar = []

    for kitap in kitaplar:
        if aranan.casefold() in kitap.ad.casefold():
            bulunanlar.append(kitap)

    if not bulunanlar:
        print("Aradiginiz kitap bulunamadi.")
        return

    print("\nBulunan kitaplar:")

    for kitap in bulunanlar:
        print(
            f"{kitap.kitap_id} - "
            f"{kitap.ad} - "
            f"{kitap.yazar}"
        )

def oduncleri_goster(oduncler) -> None:
    """Ödünç kayıtlarını ekrana yazdırır."""

    for odunc in oduncler:
        durum = "Iade edildi" if odunc.iade_edildi_mi() else "Iade edilmedi"

        print(
            odunc.uye_id,
            "-",
            odunc.kitap_id,
            "-",
            odunc.alis_tarihi,
            "-",
            durum
        )


def gecikenleri_goster(oduncler) -> None:
    """Geciken kitapları ve cezalarını gösterir."""

    gecikenler = gecikenleri_bul(oduncler, date.today())

    if not gecikenler:
        print("Geciken kitap bulunmuyor.")
        return

    for kayit in gecikenler:
        print(
            f"Uye: {kayit['uye_id']} | "
            f"Kitap: {kayit['kitap_id']} | "
            f"Gecikme: {kayit['gecikme_gunu']} gun | "
            f"Ceza: {kayit['ceza']:.2f} TL"
        )


def menu_calistir() -> None:
    """Kütüphane yönetim menüsünü çalıştırır."""

    try:
        uyeler, kitaplar, oduncler = verileri_yukle()
    except (OSError, ValueError) as hata:
        print(f"Veri yukleme hatasi: {hata}")
        return

    while True:
        menu_goster()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            uyeleri_goster(uyeler)

        elif secim == "2":
            kitaplari_goster(kitaplar)

        elif secim == "3":
            oduncleri_goster(oduncler)

        elif secim == "4":
            gecikenleri_goster(oduncler)

        elif secim == "5":
            uye_id = input("Uye numarasini girin: ").strip()

            uye_var = any(uye.uye_id == uye_id for uye in uyeler)

            if not uye_var:
                print("Uye bulunamadi.")
            else:
                ceza = uye_cezasi_hesapla(
                    uye_id, oduncler, date.today()
                )
                print(f"Toplam ceza: {ceza:.2f} TL")

      
        elif secim == "6":
            rapor = metin_raporu_olustur(
                uyeler, kitaplar, oduncler, date.today()
            )

            try:
                Path("rapor.txt").write_text(
                    rapor, encoding="utf-8"
                )
                print("Metin raporu rapor.txt dosyasina kaydedildi.")
            except OSError as hata:
                print(f"Rapor kaydedilemedi: {hata}")

        elif secim == "7":
            try:
                json_raporu_yaz(
                    uyeler,
                    kitaplar,
                    oduncler,
                    date.today(),
                    Path("rapor.json")
                )
                print("JSON raporu kaydedildi.")
            except OSError as hata:
                print(f"JSON raporu kaydedilemedi: {hata}")

        elif secim == "8":
            aranan = input("Aranacak kitap adini girin: ").strip()

            if not aranan:
                print("Arama kelimesi bos olamaz.")
            else:
                kitap_ara(kitaplar, aranan)

        elif secim == "0":
            print("Programdan cikiliyor.")
            break

        else:
            print("Hatali secim! Lutfen tekrar deneyin.")
