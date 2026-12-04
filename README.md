
# Kütüphane Yönetim Aracı

## Proje Hakkında

Bu proje Python kullanılarak geliştirilmiş bir kütüphane yönetim uygulamasıdır.

Üye, kitap ve ödünç kayıtlarını CSV dosyalarından okur. Geciken kitapları bulur, gecikme gününü hesaplar ve TL cinsinden ceza oluşturur.

## Kullanılan Teknolojiler

- Python
- CSV
- JSON
- Decimal
- Argparse
- Pytest
- Git ve GitHub

## Proje Yapısı

kutuphane/
- model.py
- cekirdek.py
- veri.py
- rapor.py
- menu.py
- __main__.py
- data/

tests/
- test_cekirdek.py

## Kurulum

Projeyi bilgisayarınıza indirin.

Pytest kurulumu:

    py -m pip install pytest

## Çalıştırma

Menülü kullanım:

    py -m kutuphane

Geciken kitapları gösterme:

    py -m kutuphane --gecikenler

Üye cezasını sorgulama:

    py -m kutuphane --ceza U01

JSON raporu oluşturma:

    py -m kutuphane --json rapor.json

Testleri çalıştırma:

    py -m pytest -q

## Ceza Hesaplama Kuralı

Gecikme günü:

    max(0, (bugun - alis_tarihi) - 14)

Günlük ceza:

    2.50 TL

Ceza hesaplamasında Decimal kullanılır.

## Serbest Ek Özellik

Kitap adına göre arama özelliği eklenmiştir.

## Yapay Zekâ Kullanımı

Projenin geliştirilmesinde yapay zekâdan kod yapısı, hata çözümü, test yazımı ve açıklamalar konusunda yardım alınmıştır.

Yapay zekânın önerileri doğrudan kabul edilmemiş, kodlar çalıştırılarak kontrol edilmiştir. Özellikle CSV okuma hatalarında dosya içeriği ve başlıklar kontrol edilerek sorun giderilmiştir.

## Testler

Pytest kullanılarak gecikme ve ceza hesaplamaları test edilmiştir.

Parametrize ve raises kullanılmıştır.
