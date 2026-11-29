"""Rastgele acil durum senaryosu: modüllerin birleştirilmesi.

Sorumlu: Rol 1 (Proje Koordinatörü & Sistem Mimarı)

İster (sunum akışı): "Rastgele bir acil durum senaryosunda rota bulma, hasta triyajı ve kaynak paylaşımı testi."
Akış (docs/mimari.md):
  1. Modül 2: istasyon → vaka konumu rotası
  2. Modül 5: bulanık triyaj → aciliyet katsayısı
  3. Modül 4: kural tabanlı ön tanı ve açıklama
  4. Modül 3: yeni hasta acil kuyruğuna eklenir; kaynak paylaşım kararı
  5. Modül 2: vaka konumu → hastane rotası
"""

import random
from dataclasses import dataclass, field


@dataclass
class Senaryo:
    istasyon: str
    vaka_konumu: str
    hastane: str
    olcumler: dict      # {"sicaklik": .., "nabiz": .., "agri": ..} bulanık triyaj için
    olgular: dict       # {"yas": .., "tansiyon": .., "ates": .., "gogus_agrisi": .., ...} kural tabanı için


@dataclass
class SenaryoSonucu:
    senaryo: Senaryo
    rota_vakaya: object = None     # AramaSonucu
    triyaj: object = None          # TriyajSonucu
    teshis: object = None          # CikarimSonucu
    aciklama: list = field(default_factory=list)
    kaynak_karari: object = None   # (deger, hamle, istatistik)
    rota_hastaneye: object = None  # AramaSonucu


def rastgele_senaryo(tohum=None):
    raise NotImplementedError("Rol 1")


def calistir(senaryo, derinlik=4):
    """Beş adımı sırayla çalıştırır; SenaryoSonucu döndürür."""
    raise NotImplementedError("Rol 1")
