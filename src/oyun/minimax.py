"""Minimax algoritması.

Sorumlu: Rol 5 (Rekabetçi Arama & Minimax Sorumlusu)

Hocanın Hafta 6 slaytlarına göre Minimax derinlik öncelikli, derinlik sınırlı bir aramadır:
- Oyun bittiyse fayda fonksiyonu, derinlik sınırına gelindiyse statik değerlendirme fonksiyonu kullanılır.
- MAX düğümünde çocukların en büyüğü, MIN düğümünde en küçüğü yukarı taşınır.
"""

from .kaynak_oyunu import hamleler, uygula, bitti_mi, fayda
from .statik_degerlendirme import degerlendir


def minimax(durum, derinlik):
    """(deger, en_iyi_hamle, istatistik) döndürür.

    istatistik: {"ziyaret_edilen": int, "degerlendirilen_yaprak": int}
    """
    if not isinstance(derinlik, int) or derinlik < 0:
        raise ValueError("Derinlik negatif olmayan bir tam sayı olmalı.")
    istatistik = {"ziyaret_edilen": 0, "degerlendirilen_yaprak": 0}

    def ara(dugum, kalan_derinlik):
        istatistik["ziyaret_edilen"] += 1
        if bitti_mi(dugum):
            istatistik["degerlendirilen_yaprak"] += 1
            return fayda(dugum), None
        if kalan_derinlik == 0:
            istatistik["degerlendirilen_yaprak"] += 1
            return degerlendir(dugum), None

        max_sirasi = dugum.sira == "MAX"
        en_iyi_deger = float("-inf") if max_sirasi else float("inf")
        en_iyi_hamle = None
        for hamle in hamleler(dugum):
            cocuk_degeri, _ = ara(uygula(dugum, hamle), kalan_derinlik - 1)
            daha_iyi = cocuk_degeri > en_iyi_deger if max_sirasi else cocuk_degeri < en_iyi_deger
            if en_iyi_hamle is None or daha_iyi:
                en_iyi_deger = cocuk_degeri
                en_iyi_hamle = hamle
        return en_iyi_deger, en_iyi_hamle

    deger, hamle = ara(durum, derinlik)
    return deger, hamle, istatistik
