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

from .arama.sehir_grafi import ornek_sehir, ISTASYONLAR, HASTANELER, KAVSAKLAR
from .arama.bilgili import a_yildiz
from .bulanik.mamdani import triyaj
from .kural.bilgi_tabani import KURALLAR
from .kural.cikarim_motoru import ileri_zincirleme, acikla
from .oyun.kaynak_oyunu import baslangic_durumu, uygula, bitti_mi
from .oyun.alfabeta import alfa_beta

# Hastanenin o anki durumu (Modül 3 oyununun başlangıcı).
# Boş kaynaklar: 1 yoğun bakım yatağı, 1 ameliyathane, 1 cerrahi ekip.
# Daha önce gelmiş hastaların öncelik puanları; yeni hasta acil listesine eklenecek.
BOS_KAYNAKLAR = (1, 1, 1)
ACIL_BEKLEYEN = [60, 45]        # MAX: Acil Triyaj Masası
PLANLI_BEKLEYEN = [70, 50, 35]  # MIN: Planlı Operasyon Yönetimi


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
    rota_vakaya: object = None      # AramaSonucu
    triyaj: object = None           # TriyajSonucu
    teshis: object = None           # CikarimSonucu
    aciklama: list = field(default_factory=list)
    oyun_baslangici: object = None  # Durum: boş kaynaklar ve bekleyen hastalar
    kaynak_karari: object = None    # (deger, hamle, istatistik): ilk hamle için Alfa-Beta kararı
    dagitim: list = field(default_factory=list)  # [(oyuncu, kaynak, hasta_puani), ...] oyun sonuna kadar
    rota_hastaneye: object = None   # AramaSonucu


def en_yakin(sehir, adaylar, hedef):
    """Adaylardan hedefe A* ile en kısa yolu olanı seçer."""
    en_iyi = adaylar[0]
    en_kisa = a_yildiz(sehir, en_iyi, hedef).maliyet
    for aday in adaylar[1:]:
        maliyet = a_yildiz(sehir, aday, hedef).maliyet
        if maliyet < en_kisa:
            en_iyi = aday
            en_kisa = maliyet
    return en_iyi


def rastgele_senaryo(tohum=None):
    """Rastgele bir acil durum üretir. Aynı tohum her seferinde aynı senaryoyu verir."""
    rnd = random.Random(tohum)
    sehir = ornek_sehir()

    # Vaka bir kavşakta olur. Ona en yakın istasyondan ambulans çıkar,
    # hasta vakaya en yakın hastaneye götürülür.
    vaka = rnd.choice(KAVSAKLAR)
    istasyon = en_yakin(sehir, ISTASYONLAR, vaka)
    hastane = en_yakin(sehir, HASTANELER, vaka)

    # Bulanık triyaj ölçümleri (aralıklar src/bulanik/uyelik.py ile uyumlu)
    sicaklik = round(rnd.uniform(36.0, 41.0), 1)
    olcumler = {
        "sicaklik": sicaklik,
        "nabiz": rnd.randint(50, 160),
        "agri": rnd.randint(0, 10),
    }

    # Kural tabanı olguları (isimler src/kural/bilgi_tabani.py ile aynı)
    olgular = {
        "yas": rnd.randint(18, 90),
        "tansiyon": rnd.choice(["dusuk", "normal", "yuksek"]),
        "ates": sicaklik,  # ateş, ölçülen vücut sıcaklığıyla aynı değer
        "gogus_agrisi": rnd.choice(["baski", "batici", "yok"]),
        "nefes_darligi": rnd.choice(["var", "yok"]),
        "troponin": rnd.choice(["pozitif", "negatif"]),
        "lokosit": round(rnd.uniform(4.0, 20.0), 1),
    }

    return Senaryo(istasyon, vaka, hastane, olcumler, olgular)


def calistir(senaryo, derinlik=4):
    """Beş adımı sırayla çalıştırır; SenaryoSonucu döndürür."""
    sehir = ornek_sehir()
    sonuc = SenaryoSonucu(senaryo=senaryo)

    # 1. Modül 2: ambulans istasyondan vakaya gider (A*)
    sonuc.rota_vakaya = a_yildiz(sehir, senaryo.istasyon, senaryo.vaka_konumu)

    # 2. Modül 5: bulanık triyaj ile aciliyet katsayısı (0–100)
    o = senaryo.olcumler
    sonuc.triyaj = triyaj(o["sicaklik"], o["nabiz"], o["agri"])

    # 3. Modül 4: ileri zincirleme ile ön tanı, sevk ve açıklama
    sonuc.teshis = ileri_zincirleme(senaryo.olgular, KURALLAR)
    sonuc.aciklama = acikla(sonuc.teshis)

    # 4. Modül 3: yeni hasta, aciliyet katsayısı kadar puanla acil listesinin sonuna eklenir.
    #    Alfa-Beta, Minimax ile aynı kararı daha az düğüme bakarak verir.
    acil = ACIL_BEKLEYEN + [round(sonuc.triyaj.aciliyet)]
    sonuc.oyun_baslangici = baslangic_durumu(*BOS_KAYNAKLAR, acil, PLANLI_BEKLEYEN)
    sonuc.kaynak_karari = alfa_beta(sonuc.oyun_baslangici, derinlik)
    sonuc.dagitim = dagitim_plani(sonuc.oyun_baslangici, derinlik)

    # 5. Modül 2: ambulans vakadan hastaneye gider (A*)
    sonuc.rota_hastaneye = a_yildiz(sehir, senaryo.vaka_konumu, senaryo.hastane)

    return sonuc


def dagitim_plani(durum, derinlik=4):
    """Oyunu sonuna kadar oynatır: her sırada Alfa-Beta'nın seçtiği hamle uygulanır.

    [(oyuncu, kaynak, hasta_puani), ...] döndürür; pas geçilen hamleler listeye yazılmaz.
    """
    plan = []
    while not bitti_mi(durum):
        _, hamle, _ = alfa_beta(durum, derinlik)
        if not hamle.pas_mi:
            bekleyen = durum.acil_bekleyen if durum.sira == "MAX" else durum.planli_bekleyen
            plan.append((durum.sira, hamle.kaynak, bekleyen[hamle.hasta_no]))
        durum = uygula(durum, hamle)
    return plan


def yeni_hasta_kaynak_aldi_mi(sonuc):
    """Dağıtım planında Triyaj Masası yeni hastaya bir kaynak veriyor mu?"""
    yeni_hasta_puani = sonuc.oyun_baslangici.acil_bekleyen[-1]
    for oyuncu, _, puan in sonuc.dagitim:
        if oyuncu == "MAX" and puan == yeni_hasta_puani:
            return True
    return False


# Deneme: python -m src.senaryo
if __name__ == "__main__":
    s = calistir(rastgele_senaryo())
    print("Vaka:", s.senaryo.vaka_konumu, "| İstasyon:", s.senaryo.istasyon, "| Hastane:", s.senaryo.hastane)
    print("1. Rota (vakaya):", " > ".join(s.rota_vakaya.yol), f"({s.rota_vakaya.maliyet} km)")
    print("2. Ölçümler:", s.senaryo.olcumler, f"-> aciliyet = {s.triyaj.aciliyet:.1f}")
    print("3. Olgular:", s.senaryo.olgular)
    for cumle in s.aciklama:
        print("   ", cumle)
    deger, hamle, istatistik = s.kaynak_karari
    print("4. Acil bekleyen:", s.oyun_baslangici.acil_bekleyen, "| Planlı bekleyen:", s.oyun_baslangici.planli_bekleyen)
    print("   İlk hamle:", hamle, "| değer:", deger, "| ziyaret edilen düğüm:", istatistik["ziyaret_edilen"])
    for oyuncu, kaynak, puan in s.dagitim:
        print(f"   {oyuncu}: {kaynak} -> puanı {puan} olan hasta")
    print("   Yeni hasta kaynak aldı mı:", yeni_hasta_kaynak_aldi_mi(s))
    print("5. Rota (hastaneye):", " > ".join(s.rota_hastaneye.yol), f"({s.rota_hastaneye.maliyet} km)")
