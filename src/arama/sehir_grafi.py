"""Şehir ölçeğindeki ambulans ağının durum uzayı grafı G = (V, E).

Sorumlu: Rol 2 (Ajan & Durum Uzayı Modelleme Uzmanı)

Düğümler (V): ambulans istasyonları, kavşaklar ve hastaneler; her düğümün haritadaki (x, y) konumu km cinsindendir.
Kenarlar (E): iki düğüm arasındaki yollar; kenar maliyeti yol uzunluğudur (km).
Kuş uçuşu mesafe (h_SLD) iki düğümün konumları arasındaki düz çizgi uzaklığıdır.
"""


class SehirGrafi:
    def __init__(self):
        self.dugumler = {}  # {ad: (x_km, y_km)}
        self.kenarlar = {}  # {ad: {komsu_ad: maliyet_km}}

    def dugum_ekle(self, ad, x, y):
        raise NotImplementedError("Rol 2")

    def kenar_ekle(self, a, b, maliyet):
        """Yönsüz yol: a-b ve b-a aynı maliyetle eklenir."""
        raise NotImplementedError("Rol 2")

    def komsular(self, ad):
        """[(komsu, maliyet), ...] listesi; komşular alfabetik sırada (hocanın ağaçlarındaki soldan sağa sıra)."""
        raise NotImplementedError("Rol 2")

    def kus_ucusu(self, a, b):
        """İki düğüm arasındaki düz çizgi uzaklığı (km)."""
        raise NotImplementedError("Rol 2")


def ornek_sehir():
    """Demoda kullanılan sabit şehir haritasını kurar ve döndürür.

    Her yolun uzunluğu, iki ucu arasındaki kuş uçuşu mesafeden kısa olmamalıdır;
    aksi halde h_SLD kabul edilebilir olmaz.
    """
    raise NotImplementedError("Rol 2")
