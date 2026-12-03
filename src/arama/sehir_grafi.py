"""Şehir ölçeğindeki ambulans ağının durum uzayı grafı G = (V, E).

Sorumlu: Rol 2 (Ajan & Durum Uzayı Modelleme Uzmanı)

Düğümler (V): ambulans istasyonları, kavşaklar ve hastaneler; her düğümün haritadaki (x, y) konumu km cinsindendir.
Kenarlar (E): iki düğüm arasındaki yollar; kenar maliyeti yol uzunluğudur (km).
Kuş uçuşu mesafe (h_SLD) iki düğümün konumları arasındaki düz çizgi uzaklığıdır.
"""

import math


class SehirGrafi:
    def __init__(self):
        self.dugumler = {}  # {ad: (x_km, y_km)}
        self.kenarlar = {}  # {ad: {komsu_ad: maliyet_km}}

    def dugum_ekle(self, ad, x, y):
        """V kümesine (x, y) konumlu yeni bir düğüm ekler."""
        self.dugumler[ad] = (x, y)
        if ad not in self.kenarlar:
            self.kenarlar[ad] = {}  # henüz yolu olmayan düğümün komşu sözlüğü boş başlar

    def kenar_ekle(self, a, b, maliyet):
        """Yönsüz yol: a-b ve b-a aynı maliyetle eklenir."""
        if a not in self.dugumler or b not in self.dugumler:
            raise KeyError(f"Önce düğümleri ekleyin: {a}, {b}")
        # Yol, iki nokta arasındaki düz çizgiden kısa olamaz.
        # Bu kural bozulursa h_SLD gerçek maliyeti aşabilir ve kabul edilebilir olmaz.
        if maliyet < self.kus_ucusu(a, b):
            raise ValueError(f"{a}-{b} yolu ({maliyet} km) kuş uçuşu mesafeden kısa olamaz")
        self.kenarlar[a][b] = maliyet
        self.kenarlar[b][a] = maliyet

    def komsular(self, ad):
        """[(komsu, maliyet), ...] listesi; komşular alfabetik sırada (hocanın ağaçlarındaki soldan sağa sıra)."""
        return sorted(self.kenarlar[ad].items())

    def kus_ucusu(self, a, b):
        """İki düğüm arasındaki düz çizgi uzaklığı (km)."""
        x1, y1 = self.dugumler[a]
        x2, y2 = self.dugumler[b]
        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def ornek_sehir():
    """Demoda kullanılan sabit şehir haritasını kurar ve döndürür.

    Her yolun uzunluğu, iki ucu arasındaki kuş uçuşu mesafeden kısa olmamalıdır;
    aksi halde h_SLD kabul edilebilir olmaz.
    """
    raise NotImplementedError("Rol 2")
