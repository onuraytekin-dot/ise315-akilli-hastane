"""Öncelik kuyruğu (min-heap).

Sorumlu: Rol 3 (Bilgisiz Arama Algoritmaları Sorumlusu)

UCS, Greedy ve A* aramalarında OPEN listesi bu sınıfla tutulur.
İster "veri yapıları sıfırdan" dediği için Python'un heapq modülü kullanılmaz;
ikili yığın (binary heap) burada elle yazılır.
"""


class OncelikKuyrugu:
    """En küçük öncelikli öğeyi önce veren kuyruk."""

    def __init__(self):
        self._dizi = []  # (oncelik, sira_no, oge) üçlüleri; sira_no eşit önceliklerde ekleme sırasını korur
        self._sayac = 0

    def ekle(self, oncelik, oge):
        """Öğeyi önceliğiyle birlikte kuyruğa ekler."""
        raise NotImplementedError("Rol 3: yukarı kaydırma (sift-up) ile ekleme yazılacak")

    def cikar(self):
        """En küçük öncelikli öğeyi çıkarır ve (oncelik, oge) olarak döndürür."""
        raise NotImplementedError("Rol 3: aşağı kaydırma (sift-down) ile çıkarma yazılacak")

    def bos_mu(self):
        return len(self._dizi) == 0

    def __len__(self):
        return len(self._dizi)

    def ogeler(self):
        """OPEN listesini göstermek için kuyruğu bozmadan, önceliğe göre sıralı (oncelik, oge) listesi."""
        raise NotImplementedError("Rol 3")
