
"""Kütüphane raporlarını oluşturan fonksiyonlar."""

import json
from datetime import date
from decimal import Decimal
from pathlib import Path

from kutuphane.model import Uye, Kitap, Odunc
from kutuphane.cekirdek import (
    gecikme_gunu_hesapla,
    ceza_hesapla
)


def gecikenleri_bul(
    oduncler: list[Odunc],
    bugun: date
) -> list[dict]:
    """Henüz iade edilmemiş ve gecikmiş kitapları bulur."""

    gecikenler = []

    for odunc in oduncler:
        if odunc.iade_edildi_mi():
            continue

        alis_tarihi = date.fromisoformat(odunc.alis_tarihi)

        gecikme = gecikme_gunu_hesapla(
            alis_tarihi,
            bugun
        )

        if gecikme > 0:
            ceza = ceza_hesapla(gecikme)

            gecikenler.append({
                "uye_id": odunc.uye_id,
                "kitap_id": odunc.kitap_id,
                "gecikme_gunu": gecikme,
                "ceza": ceza
            })

    return gecikenler


def uye_cezasi_hesapla(
    uye_id: str,
    oduncler: list[Odunc],
    bugun: date
) -> Decimal:
    """Bir üyenin toplam gecikme cezasını hesaplar."""

    toplam_ceza = Decimal("0.00")

    for odunc in oduncler:
        if odunc.uye_id != uye_id or odunc.iade_edildi_mi():
            continue

        alis_tarihi = date.fromisoformat(odunc.alis_tarihi)

        gecikme = gecikme_gunu_hesapla(
            alis_tarihi,
            bugun
        )

        toplam_ceza += ceza_hesapla(gecikme)

    return toplam_ceza


def metin_raporu_olustur(
    uyeler: list[Uye],
    kitaplar: list[Kitap],
    oduncler: list[Odunc],
    bugun: date
) -> str:
    """Kütüphane için metin raporu oluşturur."""

    gecikenler = gecikenleri_bul(oduncler, bugun)

    satirlar = [
        "KUTUPHANE YONETIM RAPORU",
        "=" * 35,
        f"Uye sayisi: {len(uyeler)}",
        f"Kitap sayisi: {len(kitaplar)}",
        f"Odunc kaydi: {len(oduncler)}",
        f"Geciken kitap sayisi: {len(gecikenler)}",
        "",
        "GECIKEN KITAPLAR",
        "-" * 35
    ]

    for kayit in gecikenler:
        satirlar.append(
            f"Uye: {kayit['uye_id']} | "
            f"Kitap: {kayit['kitap_id']} | "
            f"Gecikme: {kayit['gecikme_gunu']} gun | "
            f"Ceza: {kayit['ceza']:.2f} TL"
        )

    return "\n".join(satirlar)


def json_raporu_yaz(
    uyeler: list[Uye],
    kitaplar: list[Kitap],
    oduncler: list[Odunc],
    bugun: date,
    dosya: Path
) -> None:
    """Kütüphane raporunu JSON dosyasına yazar."""

    gecikenler = gecikenleri_bul(oduncler, bugun)

    rapor = {
        "tarih": bugun.isoformat(),
        "uye_sayisi": len(uyeler),
        "kitap_sayisi": len(kitaplar),
        "odunc_sayisi": len(oduncler),
        "gecikenler": [
            {
                **kayit,
                "ceza": str(kayit["ceza"])
            }
            for kayit in gecikenler
        ]
    }

    with dosya.open("w", encoding="utf-8") as dosya_objesi:
        json.dump(
            rapor,
            dosya_objesi,
            ensure_ascii=False,
            indent=4
        )
