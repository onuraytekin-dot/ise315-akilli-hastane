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
        self._dizi.append((oncelik, self._sayac, oge))
        self._sayac += 1
        self._yukari_tasi(len(self._dizi) - 1)

    def cikar(self):
        """En küçük öncelikli öğeyi çıkarır ve (oncelik, oge) olarak döndürür."""
        if self.bos_mu():
            raise IndexError("Öncelik kuyruğu boş.")

        oncelik, _, oge = self._dizi[0]
        son = self._dizi.pop()

        if self._dizi:
            self._dizi[0] = son
            self._asagi_tasi(0)

        return (oncelik, oge)

    def _yukari_tasi(self, indeks):
        """Eklenen öğeyi atasından küçük olduğu sürece yukarı taşır (sift-up)."""
        while indeks > 0:
            ata = (indeks - 1) // 2
            if self._dizi[indeks] < self._dizi[ata]:
                self._dizi[indeks], self._dizi[ata] = self._dizi[ata], self._dizi[indeks]
                indeks = ata
            else:
                break

    def _asagi_tasi(self, indeks):
        """Köke alınan öğeyi küçük çocuğundan büyük olduğu sürece aşağı taşır (sift-down)."""
        uzunluk = len(self._dizi)
        while True:
            sol = 2 * indeks + 1
            sag = 2 * indeks + 2
            en_kucuk = indeks

            if sol < uzunluk and self._dizi[sol] < self._dizi[en_kucuk]:
                en_kucuk = sol
            if sag < uzunluk and self._dizi[sag] < self._dizi[en_kucuk]:
                en_kucuk = sag

            if en_kucuk != indeks:
                self._dizi[indeks], self._dizi[en_kucuk] = self._dizi[en_kucuk], self._dizi[indeks]
                indeks = en_kucuk
            else:
                break

    def bos_mu(self):
        return len(self._dizi) == 0

    def __len__(self):
        return len(self._dizi)

    def ogeler(self):
        """OPEN listesini göstermek için kuyruğu bozmadan, önceliğe göre sıralı (oncelik, oge) listesi."""
        sirali = sorted(self._dizi)
        return [(oncelik, oge) for oncelik, _, oge in sirali]
