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


# Düğüm türleri: senaryo ve arayüz, rastgele istasyon / hastane seçerken bu listeleri kullanır.
ISTASYONLAR = ["Istasyon A", "Istasyon B"]
HASTANELER = ["Devlet Hastanesi", "Egitim Arastirma Hastanesi", "Sehir Hastanesi"]
KAVSAKLAR = ["Cumhuriyet", "Gol Kiyisi", "Liman", "Merkez", "Sanayi", "Universite", "Yenikent"]


def ornek_sehir():
    """Demoda kullanılan sabit şehir haritasını kurar ve döndürür.

    Her yolun uzunluğu, iki ucu arasındaki kuş uçuşu mesafeden kısa olmamalıdır;
    aksi halde h_SLD kabul edilebilir olmaz.

    12 düğüm (V): 2 ambulans istasyonu, 7 kavşak, 3 hastane.
    19 yol (E): yönsüz, maliyetleri km cinsinden.
    """
    g = SehirGrafi()

    # --- Düğümler: ad, x (km), y (km) ---
    # Ambulans istasyonları
    g.dugum_ekle("Istasyon A", 3, 4)
    g.dugum_ekle("Istasyon B", 10, 9)
    # Kavşaklar
    g.dugum_ekle("Merkez", 5, 5)
    g.dugum_ekle("Cumhuriyet", 2, 7)
    g.dugum_ekle("Yenikent", 8, 8)
    g.dugum_ekle("Sanayi", 9, 3)
    g.dugum_ekle("Gol Kiyisi", 1, 2)
    g.dugum_ekle("Universite", 6, 10)
    g.dugum_ekle("Liman", 12, 6)
    # Hastaneler
    g.dugum_ekle("Devlet Hastanesi", 4, 8)
    g.dugum_ekle("Sehir Hastanesi", 7, 1)
    g.dugum_ekle("Egitim Arastirma Hastanesi", 11, 1)

    # --- Yollar: a, b, uzunluk (km) ---
    g.kenar_ekle("Istasyon A", "Merkez", 3)
    g.kenar_ekle("Istasyon A", "Gol Kiyisi", 4)
    g.kenar_ekle("Istasyon A", "Cumhuriyet", 4)
    g.kenar_ekle("Merkez", "Cumhuriyet", 5)
    g.kenar_ekle("Merkez", "Devlet Hastanesi", 4)
    g.kenar_ekle("Merkez", "Yenikent", 5)
    g.kenar_ekle("Merkez", "Sanayi", 6)
    g.kenar_ekle("Merkez", "Sehir Hastanesi", 6)
    g.kenar_ekle("Cumhuriyet", "Devlet Hastanesi", 3)
    g.kenar_ekle("Gol Kiyisi", "Sehir Hastanesi", 8)
    g.kenar_ekle("Devlet Hastanesi", "Universite", 4)
    g.kenar_ekle("Universite", "Yenikent", 4)
    g.kenar_ekle("Yenikent", "Istasyon B", 3)
    g.kenar_ekle("Istasyon B", "Liman", 4)
    g.kenar_ekle("Liman", "Sanayi", 5)
    g.kenar_ekle("Liman", "Egitim Arastirma Hastanesi", 6)
    g.kenar_ekle("Sanayi", "Sehir Hastanesi", 3)
    g.kenar_ekle("Sanayi", "Egitim Arastirma Hastanesi", 3)
    g.kenar_ekle("Sehir Hastanesi", "Egitim Arastirma Hastanesi", 5)

    return g


if __name__ == "__main__":
    # Kısa deneme: python -m src.arama.sehir_grafi
    sehir = ornek_sehir()
    print("|V| =", len(sehir.dugumler))
    print("Merkez komsulari:", sehir.komsular("Merkez"))
    print("kus_ucusu(Gol Kiyisi, Liman) =", round(sehir.kus_ucusu("Gol Kiyisi", "Liman"), 2), "km")
