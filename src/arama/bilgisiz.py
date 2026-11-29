"""Bilgisiz arama yöntemleri: BFS, DFS, UCS.

Sorumlu: Rol 3 (Bilgisiz Arama Algoritmaları Sorumlusu)

Hocanın Hafta 4 slaytlarına göre:
- BFS: OPEN listesi kuyruk (FIFO); en sığ düğüm önce genişletilir.
- DFS: OPEN listesi yığın (LIFO); çocuklar listenin başına eklenir.
- UCS: OPEN listesi öncelik kuyruğu; kökten toplam maliyeti en az olan düğüm genişletilir.
  Bir düğüme daha ucuz bir yoldan ulaşılırsa maliyet ve ata güncellenir.
- Hedef testi, düğüm genişletilmek üzere seçildiğinde yapılır.
- Genişletilen düğüm sayısına hedef düğüm de dahildir.
- İşlem süresi time.perf_counter() ile ölçülür.
"""

import time

from .sonuc import AramaSonucu, Adim
from ..ortak.oncelik_kuyrugu import OncelikKuyrugu


def bfs(graf, baslangic, hedef):
    """Genişlik Öncelikli Arama."""
    raise NotImplementedError("Rol 3")


def dfs(graf, baslangic, hedef):
    """Derinlik Öncelikli Arama. Döngüye girmemek için CLOSED listesindeki düğümler tekrar açılmaz."""
    raise NotImplementedError("Rol 3")


def ucs(graf, baslangic, hedef):
    """Eşit Maliyetli Arama."""
    raise NotImplementedError("Rol 3")
