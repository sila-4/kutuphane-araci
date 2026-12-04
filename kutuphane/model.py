
"""Kütüphane sistemindeki veri modellerini tanımlar."""


class Uye:
    """Kütüphane üyesini temsil eder."""

    def __init__(self, uye_id: str, ad: str, soyad: str) -> None:
        self.uye_id = uye_id
        self.ad = ad
        self.soyad = soyad

    def tam_ad(self) -> str:
        """Üyenin adını ve soyadını birleştirir."""
        return f"{self.ad} {self.soyad}"


class Kitap:
    """Kütüphanedeki bir kitabı temsil eder."""

    def __init__(self, kitap_id: str, ad: str, yazar: str) -> None:
        self.kitap_id = kitap_id
        self.ad = ad
        self.yazar = yazar

    def kitap_bilgisi(self) -> str:
        """Kitabın bilgilerini metin olarak döndürür."""
        return f"{self.ad} - {self.yazar}"


class Odunc:
    """Bir kitabın ödünç verilme kaydını temsil eder."""

    def __init__(
        self,
        uye_id: str,
        kitap_id: str,
        alis_tarihi: str,
        iade_tarihi: str = ""
    ) -> None:
        self.uye_id = uye_id
        self.kitap_id = kitap_id
        self.alis_tarihi = alis_tarihi
        self.iade_tarihi = iade_tarihi

    def iade_edildi_mi(self) -> bool:
        """Kitabın iade edilip edilmediğini kontrol eder."""
        return bool(self.iade_tarihi)
