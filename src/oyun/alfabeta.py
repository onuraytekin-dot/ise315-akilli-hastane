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
    """
    raise NotImplementedError("Rol 6")


def tasarruf(minimax_istatistik, alfabeta_istatistik):
    """Alfa-Beta'nın Minimax'a göre kaç değerlendirmede tasarruf sağladığı ve yüzdesi."""
    raise NotImplementedError("Rol 6")
