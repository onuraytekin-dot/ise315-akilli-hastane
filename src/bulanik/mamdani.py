"""Mamdani tipi bulanık çıkarım ve centroid ile durulaştırma.

Sorumlu: Rol 9 (Bulanık Denetim & Matematiksel Modelleme)

Hocanın Hafta 11 blok şeması: Bulanıklaştırma → Bulanık Kural Tabanı ve Çıkarım → Durulaştırma.
Mamdani min-max ve centroid slaytlarda ayrıntılı anlatılmadığı için standart tanımları kullanılır:
1. Kural gücü: kuralın IF kısmındaki üyelik derecelerinin en küçüğü (VE için min).
2. Kesme: kuralın çıkış kümesi kural gücü seviyesinde kesilir: min(güç, μ_çıkış(z)).
3. Birleştirme: kesilmiş kümelerin her z noktasındaki en büyüğü alınır (max).
4. Centroid: z* = Σ μ(z)·z / Σ μ(z); çıkış aralığı ADIM aralıklarla taranır.
"""

from dataclasses import dataclass, field

from .uyelik import ucgen, bulaniklastir, DEGISKENLER, CIKIS

ADIM = 0.1  # centroid için örnekleme adımı (durulaştırma hassasiyeti)

# Rol 9: Kurallar buraya yazılacak. Biçim: ({"sicaklik": "yuksek_ates", "nabiz": "tasikardi"}, "yuksek")
KURALLAR = []


@dataclass
class TriyajSonucu:
    aciliyet: float                                     # 0–100
    uyelikler: dict = field(default_factory=dict)       # {değişken: {küme: μ}}
    kural_gucleri: list = field(default_factory=list)   # [(kural, güç), ...]


def kural_gucleri(uyelikler):
    """Her kuralın gücü (min)."""
    raise NotImplementedError("Rol 9")


def birlesik_uyelik(z, gucler):
    """z noktasında kesilmiş çıkış kümelerinin birleşimi (max)."""
    raise NotImplementedError("Rol 9")


def centroid(gucler):
    """Ağırlık merkezi ile durulaştırma."""
    raise NotImplementedError("Rol 9")


def triyaj(sicaklik, nabiz, agri):
    """Üç ölçümden aciliyet katsayısını hesaplar; TriyajSonucu döndürür."""
    raise NotImplementedError("Rol 9")
