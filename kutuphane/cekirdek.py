
"""Kütüphanenin gecikme ve ceza hesaplama işlemleri."""

from datetime import date
from decimal import Decimal


GUN_LIMITI = 14
GUNLUK_CEZA = Decimal("2.50")


def gecikme_gunu_hesapla(
    alis_tarihi: date,
    bugun: date,
    gun_limiti: int = GUN_LIMITI
) -> int:
    """Ödünç alınan kitabın kaç gün geciktiğini hesaplar."""

    gecen_gun = (bugun - alis_tarihi).days

    gecikme = max(0, gecen_gun - gun_limiti)

    return gecikme



def ceza_hesapla(gecikme_gunu: int) -> Decimal:
    """Gecikme gününe göre TL cinsinden ceza hesaplar."""

    if gecikme_gunu < 0:
        raise ValueError("Gecikme günü negatif olamaz.")

    ceza = Decimal(gecikme_gunu) * GUNLUK_CEZA

    return ceza.quantize(Decimal("0.01"))

