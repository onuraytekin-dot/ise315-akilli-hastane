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
    raise NotImplementedError("Rol 5")
