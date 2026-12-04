
"""Kütüphane uygulamasının başlangıç noktası."""

import argparse
from datetime import date
from decimal import Decimal
from pathlib import Path

from kutuphane.menu import menu_calistir, verileri_yukle
from kutuphane.rapor import (
    gecikenleri_bul,
    uye_cezasi_hesapla,
    json_raporu_yaz
)


def main() -> None:
    """Komut satırı seçeneklerini yönetir."""

    parser = argparse.ArgumentParser(
        description="Kutuphane Yonetim Araci"
    )

    parser.add_argument(
        "--gecikenler",
        action="store_true",
        help="Geciken kitaplari goster"
    )

    parser.add_argument(
        "--ceza",
        metavar="UYE_ID",
        help="Bir uyenin cezasini hesapla"
    )

    parser.add_argument(
        "--json",
        metavar="DOSYA",
        help="JSON raporunu belirtilen dosyaya kaydet"
    )

    args = parser.parse_args()

    secim_sayisi = sum([
        args.gecikenler,
        args.ceza is not None,
        args.json is not None
    ])

    if secim_sayisi > 1:
        parser.error("Komut seceneklerinden yalnizca birini kullanin.")

    if secim_sayisi == 0:
        menu_calistir()
        return

    try:
        uyeler, kitaplar, oduncler = verileri_yukle()
        bugun = date.today()

        if args.gecikenler:
            gecikenler = gecikenleri_bul(oduncler, bugun)

            if not gecikenler:
                print("Geciken kitap bulunmuyor.")

            for kayit in gecikenler:
                print(
                    f"Uye: {kayit['uye_id']} | "
                    f"Kitap: {kayit['kitap_id']} | "
                    f"Gecikme: {kayit['gecikme_gunu']} gun | "
                    f"Ceza: {kayit['ceza']:.2f} TL"
                )

        elif args.ceza:
            uye_var = any(
                uye.uye_id == args.ceza for uye in uyeler
            )

            if not uye_var:
                print("Uye bulunamadi.")
                return

            ceza: Decimal = uye_cezasi_hesapla(
                args.ceza, oduncler, bugun
            )

            print(f"{args.ceza} numarali uyenin cezasi: {ceza:.2f} TL")

        elif args.json:
            json_raporu_yaz(
                uyeler,
                kitaplar,
                oduncler,
                bugun,
                Path(args.json)
            )

            print(f"JSON raporu kaydedildi: {args.json}")

    except (OSError, ValueError) as hata:
        print(f"Hata: {hata}")


if __name__ == "__main__":
    main()
