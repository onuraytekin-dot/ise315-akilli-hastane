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
    """Alfa-Beta'nın Minimax'a göre kaç değerlendirmede tasarruf sağladığı ve yüzdesi.

    İki istatistik aynı durum ve aynı derinlikle çalıştırılmış olmalıdır.
    Yaprak tasarrufu: kaç statik değerlendirme / fayda hesabından kurtulduk (görev kartındaki ölçüt).
    Düğüm tasarrufu: ağaçta kaç düğümü hiç ziyaret etmedik (isterlerdeki "kaç düğüm budandı").
    """
    # 1) İki algoritmanın sayaçlarını al
    mm_yaprak = minimax_istatistik["degerlendirilen_yaprak"]
    ab_yaprak = alfabeta_istatistik["degerlendirilen_yaprak"]
    mm_dugum = minimax_istatistik["ziyaret_edilen"]
    ab_dugum = alfabeta_istatistik["ziyaret_edilen"]

    # 2) Fark = Minimax'ın baktığı - Alfa-Beta'nın baktığı
    yaprak_farki = mm_yaprak - ab_yaprak
    dugum_farki = mm_dugum - ab_dugum

    # 3) Yüzde = fark / Minimax'ın baktığı x 100 (Minimax 0 ise sıfıra bölmeyi önle)
    yaprak_yuzde = 100 * yaprak_farki / mm_yaprak if mm_yaprak > 0 else 0.0
    dugum_yuzde = 100 * dugum_farki / mm_dugum if mm_dugum > 0 else 0.0

    # 4) Arayüzde ve raporda gösterilecek sonuçlar
    return {
        "minimax_yaprak": mm_yaprak,
        "alfabeta_yaprak": ab_yaprak,
        "tasarruf_yaprak": yaprak_farki,
        "tasarruf_yaprak_yuzde": round(yaprak_yuzde, 1),
        "minimax_dugum": mm_dugum,
        "alfabeta_dugum": ab_dugum,
        "tasarruf_dugum": dugum_farki,
        "tasarruf_dugum_yuzde": round(dugum_yuzde, 1),
        "budanan_dal": alfabeta_istatistik["budanan_dal"],
    }