"""Beş arama algoritmasının karşılaştırılması.

Sorumlu: Rol 4 (Bilgili Arama Algoritmaları Sorumlusu)

İster: Her yöntem için bulunan toplam yol maliyeti, harcanan işlem süresi ve
genişletilen düğüm sayısı karşılaştırmalı olarak raporlanmalıdır.
"""

from .bilgisiz import bfs, dfs, ucs
from .bilgili import greedy, a_yildiz

ALGORITMALAR = [("BFS", bfs), ("DFS", dfs), ("UCS", ucs), ("Greedy", greedy), ("A*", a_yildiz)]


def hepsini_calistir(graf, baslangic, hedef):
    """Beş algoritmayı aynı başlangıç ve hedefle çalıştırır; AramaSonucu listesi döndürür."""
    raise NotImplementedError("Rol 4")


def tablo_satirlari(sonuclar):
    """Rapor ve arayüz için [(algoritma, yol, maliyet, genişletilen, süre_ms), ...] satırları."""
    raise NotImplementedError("Rol 4")
