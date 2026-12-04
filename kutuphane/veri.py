
"""CSV dosyalarından kütüphane verilerini okur."""

import csv
from datetime import date
from pathlib import Path

from kutuphane.model import Uye, Kitap, Odunc


VERI_KLASORU = Path(__file__).parent / "data"


def _satirlari_oku(
    dosya: Path,
    gerekli_alanlar: set[str]
) -> list[dict[str, str | None]]:
    """CSV dosyasını açar ve başlıklarını kontrol eder."""

    if not dosya.is_file():
        raise FileNotFoundError(f"Dosya bulunamadı: {dosya}")

    with dosya.open("r", encoding="utf-8-sig", newline="") as dosya_objesi:
        okuyucu = csv.DictReader(dosya_objesi)

        if okuyucu.fieldnames is None:
            raise ValueError(f"CSV başlığı bulunamadı: {dosya}")

        eksik_alanlar = gerekli_alanlar - set(okuyucu.fieldnames)

        if eksik_alanlar:
            raise ValueError(
                f"CSV başlıkları hatalı. Eksik alanlar: {eksik_alanlar}"
            )

        return list(okuyucu)


def _zorunlu_deger(
    satir: dict[str, str | None],
    alan: str
) -> str:
    """Zorunlu bir CSV alanının boş olup olmadığını kontrol eder."""

    deger = satir.get(alan)

    if deger is None or not deger.strip():
        raise ValueError(f"{alan} alanı boş.")

    return deger.strip()


def uyeleri_yukle(
    dosya: Path = VERI_KLASORU / "uyeler.csv"
) -> tuple[list[Uye], int]:
    """Üyeleri CSV dosyasından yükler, bozuk satırları atlar."""

    satirlar = _satirlari_oku(
        dosya, {"uye_id", "ad", "soyad"}
    )

    uyeler = []
    atlanan = 0

    for satir in satirlar:
        try:
            uye = Uye(
                _zorunlu_deger(satir, "uye_id"),
                _zorunlu_deger(satir, "ad"),
                _zorunlu_deger(satir, "soyad")
            )
            uyeler.append(uye)

        except ValueError:
            atlanan += 1

    return uyeler, atlanan


def kitaplari_yukle(
    dosya: Path = VERI_KLASORU / "kitaplar.csv"
) -> tuple[list[Kitap], int]:
    """Kitapları CSV dosyasından yükler."""

    satirlar = _satirlari_oku(
        dosya, {"kitap_id", "ad", "yazar"}
    )

    kitaplar = []
    atlanan = 0

    for satir in satirlar:
        try:
            kitap = Kitap(
                _zorunlu_deger(satir, "kitap_id"),
                _zorunlu_deger(satir, "ad"),
                _zorunlu_deger(satir, "yazar")
            )
            kitaplar.append(kitap)

        except ValueError:
            atlanan += 1

    return kitaplar, atlanan


def oduncleri_yukle(
    dosya: Path = VERI_KLASORU / "odunc.csv"
) -> tuple[list[Odunc], int]:
    """Ödünç kayıtlarını yükler ve hatalı tarihleri atlar."""

    satirlar = _satirlari_oku(
        dosya,
        {"uye_id", "kitap_id", "alis_tarihi", "iade_tarihi"}
    )

    oduncler = []
    atlanan = 0

    for satir in satirlar:
        try:
            uye_id = _zorunlu_deger(satir, "uye_id")
            kitap_id = _zorunlu_deger(satir, "kitap_id")
            alis_tarihi = _zorunlu_deger(satir, "alis_tarihi")

            # Tarihin geçerli olup olmadığını kontrol et.
            date.fromisoformat(alis_tarihi)

            iade_tarihi = (satir.get("iade_tarihi") or "").strip()

            if iade_tarihi:
                date.fromisoformat(iade_tarihi)

            odunc = Odunc(
                uye_id,
                kitap_id,
                alis_tarihi,
                iade_tarihi
            )

            oduncler.append(odunc)

        except ValueError:
            atlanan += 1

    return oduncler, atlanan
