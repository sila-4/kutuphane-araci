
"""Gecikme ve ceza hesaplama fonksiyonlarının testleri."""

from datetime import date, timedelta
from decimal import Decimal

import pytest

from kutuphane.cekirdek import (
    gecikme_gunu_hesapla,
    ceza_hesapla
)


@pytest.mark.parametrize(
    "gecen_gun, beklenen",
    [
        (5, 0),
        (14, 0),
        (15, 1),
        (20, 6),
        (30, 16)
    ]
)
def test_gecikme_hesapla(gecen_gun, beklenen):
    """Farklı gün sayılarında gecikmeyi kontrol eder."""

    alis_tarihi = date(2026, 1, 1)
    bugun = alis_tarihi + timedelta(days=gecen_gun)

    sonuc = gecikme_gunu_hesapla(
        alis_tarihi,
        bugun
    )

    assert sonuc == beklenen


@pytest.mark.parametrize(
    "gecikme, beklenen",
    [
        (0, Decimal("0.00")),
        (1, Decimal("2.50")),
        (4, Decimal("10.00")),
        (8, Decimal("20.00")),
        (10, Decimal("25.00"))
    ]
)
def test_ceza_hesapla(gecikme, beklenen):
    """Farklı gecikme günlerinde ceza tutarını kontrol eder."""

    sonuc = ceza_hesapla(gecikme)

    assert sonuc == beklenen
    assert isinstance(sonuc, Decimal)


def test_negatif_gecikme_hatasi():
    """Negatif gecikme girildiğinde ValueError oluşmasını kontrol eder."""

    with pytest.raises(ValueError):
        ceza_hesapla(-1)
