"""Alfa-Beta budama.

Sorumlu: Rol 6 (α-β Budama & Analiz Sorumlusu)

Hocanın Hafta 6 slaytlarına göre:
- α: MAX'ın şimdiye kadar bulduğu en iyi (en yüksek) değer
- β: MIN'in şimdiye kadar bulduğu en iyi (en düşük) değer
- α ≥ β olduğunda kalan dallar budanır.
Minimax ile aynı oyun ağacı ve aynı derinlik kullanılır; böylece budanan düğüm sayısı ve tasarruf karşılaştırılabilir.
"""

from .kaynak_oyunu import hamleler, uygula, bitti_mi, fayda
from .statik_degerlendirme import degerlendir


def alfa_beta(durum, derinlik):
    """(deger, en_iyi_hamle, istatistik) döndürür.

    istatistik: {"ziyaret_edilen": int, "degerlendirilen_yaprak": int, "budanan_dal": int}
    budanan_dal: α ≥ β olduğu için hiç incelenmeyen çocuk (dal) sayısı.
    Oyun bittiyse ya da derinlik 0 ise en_iyi_hamle None döner (Minimax'taki gibi).
    """
    if not isinstance(derinlik, int) or derinlik < 0:
        raise ValueError("Derinlik negatif olmayan bir tam sayı olmalı.")
    istatistik = {"ziyaret_edilen": 0, "degerlendirilen_yaprak": 0, "budanan_dal": 0}

    def ara(dugum, kalan_derinlik, alfa, beta):
        # 1) Her düğüme girişte sayacı artır (Minimax ile aynı sayma)
        istatistik["ziyaret_edilen"] += 1

        # 2) Yaprak: oyun bittiyse fayda, derinlik bittiyse statik değerlendirme
        if bitti_mi(dugum):
            istatistik["degerlendirilen_yaprak"] += 1
            return fayda(dugum), None
        if kalan_derinlik == 0:
            istatistik["degerlendirilen_yaprak"] += 1
            return degerlendir(dugum), None

        # 3) Sıra kimde? MAX en büyüğü, MIN en küçüğü arar
        max_sirasi = dugum.sira == "MAX"
        en_iyi_deger = float("-inf") if max_sirasi else float("inf")
        en_iyi_hamle = None
        secenekler = hamleler(dugum)      # Minimax ile aynı sırada gezilir

        # 4) Çocukları soldan sağa sırayla incele
        for kacinci, hamle in enumerate(secenekler):
            cocuk_degeri, _ = ara(uygula(dugum, hamle), kalan_derinlik - 1, alfa, beta)
            daha_iyi = cocuk_degeri > en_iyi_deger if max_sirasi else cocuk_degeri < en_iyi_deger
            if en_iyi_hamle is None or daha_iyi:
                en_iyi_deger = cocuk_degeri
                en_iyi_hamle = hamle

            # 5) MAX düğümünde α, MIN düğümünde β güncellenir
            if max_sirasi:
                alfa = max(alfa, en_iyi_deger)
            else:
                beta = min(beta, en_iyi_deger)

            # 6) Budama: α ≥ β ise bu düğümün kalan çocuklarına bakmaya gerek yok
            if alfa >= beta:
                istatistik["budanan_dal"] += len(secenekler) - kacinci - 1
                break

        return en_iyi_deger, en_iyi_hamle

    # Kökte α = -∞ (MAX henüz hiçbir şey garantilemedi), β = +∞ (MIN de)
    deger, hamle = ara(durum, derinlik, float("-inf"), float("inf"))
    return deger, hamle, istatistik


def tasarruf(minimax_istatistik, alfabeta_istatistik):
    """Alfa-Beta'nın Minimax'a göre kaç değerlendirmede tasarruf sağladığı ve yüzdesi."""
    raise NotImplementedError("Rol 6")