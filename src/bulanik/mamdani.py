"""Mamdani tipi bulanık çıkarım ve centroid ile durulaştırma.

Sorumlu: Rol 9 (Bulanık Denetim & Matematiksel Modelleme)

Hafta 11 blok şeması: Bulanıklaştırma → Bulanık Kural Tabanı ve Çıkarım → Durulaştırma.
Mamdani min-max ve centroid slaytlarda ayrıntılı anlatılmadığı için standart tanımları kullanılır:
1. Kural gücü: kuralın IF kısmındaki üyelik derecelerinin en küçüğü (VE için min).
2. Kesme: kuralın çıkış kümesi kural gücü seviyesinde kesilir: min(güç, μ_çıkış(z)).
3. Birleştirme: kesilmiş kümelerin her z noktasındaki en büyüğü alınır (max).
4. Centroid: z* = Σ μ(z)·z / Σ μ(z); çıkış aralığı ADIM aralıklarla taranır.
"""

from dataclasses import dataclass, field

from .uyelik import ucgen, bulaniklastir, DEGISKENLER, CIKIS

ADIM = 0.1  # centroid için örnekleme adımı (durulaştırma hassasiyeti)

# Kurallar. Biçim: ({"sicaklik": "yuksek_ates", "nabiz": "tasikardi"}, "yuksek")
# Bir kuralda yazılmayan değişken o kuralı etkilemez.
# Sıcaklık, nabız ve ağrının bütün kombinasyonları en az bir kurala uyuyor.
KURALLAR = [
    # 1) Her şey normal ise aciliyet düşük
    ({"sicaklik": "normal", "nabiz": "normal", "agri": "hafif"}, "dusuk"),

    # 2-6) Tek bir bulgu bozuksa aciliyet orta
    ({"sicaklik": "hafif_ates", "nabiz": "normal", "agri": "hafif"}, "orta"),
    ({"sicaklik": "normal", "nabiz": "normal", "agri": "orta"}, "orta"),
    ({"sicaklik": "normal", "nabiz": "dusuk", "agri": "hafif"}, "orta"),
    ({"sicaklik": "normal", "nabiz": "tasikardi", "agri": "hafif"}, "orta"),
    ({"sicaklik": "hafif_ates", "nabiz": "normal", "agri": "orta"}, "orta"),

    # 7-8) Tek başına ağır bulgu varsa aciliyet yüksek
    ({"sicaklik": "yuksek_ates"}, "yuksek"),
    ({"agri": "siddetli"}, "yuksek"),

    # 9-12) Birden fazla bulgu bozuksa aciliyet yüksek
    ({"sicaklik": "hafif_ates", "nabiz": "tasikardi"}, "yuksek"),
    ({"sicaklik": "hafif_ates", "nabiz": "dusuk"}, "yuksek"),
    ({"nabiz": "tasikardi", "agri": "orta"}, "yuksek"),
    ({"nabiz": "dusuk", "agri": "orta"}, "yuksek"),
]


@dataclass
class TriyajSonucu:
    aciliyet: float                                     # 0–100
    uyelikler: dict = field(default_factory=dict)       # {değişken: {küme: μ}}
    kural_gucleri: list = field(default_factory=list)   # [(kural, güç), ...]


def kural_gucleri(uyelikler):
    """Her kuralın gücü (min)."""
    gucler = []
    for kural in KURALLAR:
        kosullar = kural[0]
        # VE bağlacı: koşulların üyelik derecelerinin en küçüğü
        guc = 1.0
        for degisken in kosullar:
            kume = kosullar[degisken]
            guc = min(guc, uyelikler[degisken][kume])
        gucler.append((kural, guc))
    return gucler


def birlesik_uyelik(z, gucler):
    """z noktasında kesilmiş çıkış kümelerinin birleşimi (max)."""
    en_buyuk = 0.0
    for kural, guc in gucler:
        if guc == 0:
            continue  # ateşlenmeyen kural sonuca katkı yapmaz
        cikis_kumesi = kural[1]
        x1, xt, x2 = CIKIS["kumeler"][cikis_kumesi]
        # Kesme (min): çıkış kümesi kural gücünün üstüne çıkamaz
        kesilmis = min(guc, ucgen(z, x1, xt, x2))
        # Birleştirme (max): bütün kesilmiş kümelerin en büyüğü
        en_buyuk = max(en_buyuk, kesilmis)
    return en_buyuk


def centroid(gucler):
    """Ağırlık merkezi ile durulaştırma."""
    alt, ust = CIKIS["aralik"]
    adim_sayisi = round((ust - alt) / ADIM)  # 0–100 için 1000 adım

    pay = 0.0    # Σ μ(z)·z
    payda = 0.0  # Σ μ(z)
    for i in range(adim_sayisi + 1):
        z = alt + i * ADIM
        mu = birlesik_uyelik(z, gucler)
        pay = pay + mu * z
        payda = payda + mu

    if payda == 0:
        return 0.0  # hiçbir kural ateşlenmediyse (normalde olmaz)
    return pay / payda


def triyaj(sicaklik, nabiz, agri):
    """Üç ölçümden aciliyet katsayısını hesaplar; TriyajSonucu döndürür."""
    # 1. Bulanıklaştırma
    uyelikler = {
        "sicaklik": bulaniklastir("sicaklik", sicaklik),
        "nabiz": bulaniklastir("nabiz", nabiz),
        "agri": bulaniklastir("agri", agri),
    }
    # 2. Çıkarım (kural güçleri)
    gucler = kural_gucleri(uyelikler)
    # 3. Durulaştırma
    aciliyet = centroid(gucler)
    return TriyajSonucu(aciliyet=aciliyet, uyelikler=uyelikler, kural_gucleri=gucler)


# Deneme: python -m src.bulanik.mamdani
if __name__ == "__main__":
    ornekler = [
        (36.6, 75, 1),    # sağlıklı
        (38.0, 80, 3),    # hafif ateş
        (37.2, 120, 5),   # taşikardi + orta ağrı
        (40.0, 130, 9),   # ağır hasta
    ]
    for s, n, a in ornekler:
        sonuc = triyaj(s, n, a)
        print(f"sicaklik={s} nabiz={n} agri={a} -> aciliyet = {sonuc.aciliyet:.2f}")
