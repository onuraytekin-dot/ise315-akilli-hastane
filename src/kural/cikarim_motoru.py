"""İleri zincirleme çıkarım motoru ve açıklama mekanizması.

Sorumlu: Rol 8 (Çıkarım Motoru & Açıklama Modülü Sorumlusu)

Hocanın Hafta 7 ve Hafta 9 slaytlarına göre:
- İleri zincirleme (data-driven): Eldeki olgulardan başlanır; koşulları sağlanan kurallar ateşlenir,
  sonuçları yeni olgu olarak eklenir. Yeni olgu çıkmayana kadar devam edilir.
- Her ateşleme bir Modus Ponens adımıdır:  p → q,  p  ∴  q
- Çakışma (aynı anda birden fazla kural tetiklendiğinde) çözümü:
    1. En yüksek öncelikli kural ateşlenir.
    2. Öncelikler eşitse en spesifik kural (koşul sayısı en fazla olan) ateşlenir.
- Açıklama mekanizması: "Bu hastanın sevk/teşhis kararı neden verildi?" sorusuna
  ateşlenen kuralları adım adım anlatarak cevap verir.
"""

from dataclasses import dataclass, field

from .bilgi_tabani import Kural, yuklem


@dataclass
class AtesAdimi:
    kural: Kural
    kullanilan_olgular: dict     # koşulları sağlayan olgular
    yeni_olgu: tuple             # eklenen sonuç
    cakisan_kurallar: list       # aynı anda tetiklenen ama seçilmeyen kurallar


@dataclass
class CikarimSonucu:
    olgular: dict                                  # çıkarım sonundaki tüm olgular
    adimlar: list = field(default_factory=list)    # AtesAdimi listesi


def kosul_saglaniyor_mu(kosul, olgular):
    """('yas', '>', 50) gibi tek bir koşulu olgulara göre sınar."""
    nesne, islem, deger = kosul

    if nesne not in olgular:
        return False

    mevcut_deger = olgular[nesne]

    if islem == "=":
        return mevcut_deger == deger
    elif islem == "!=":
        return mevcut_deger != deger
    elif islem == ">":
        return mevcut_deger > deger
    elif islem == "<":
        return mevcut_deger < deger
    elif islem == ">=":
        return mevcut_deger >= deger
    elif islem == "<=":
        return mevcut_deger <= deger

    return False


def cakisma_coz(tetiklenen_kurallar):
    """Tetiklenen kurallar arasından ateşlenecek olanı seçer."""
    if not tetiklenen_kurallar:
        return None

    secilen = tetiklenen_kurallar[0]

    for kural in tetiklenen_kurallar:
        if kural.oncelik > secilen.oncelik:
            secilen = kural
        elif kural.oncelik == secilen.oncelik:
            if len(kural.kosullar) > len(secilen.kosullar):
                secilen = kural

    return secilen


def ileri_zincirleme(olgular, kurallar):
    """CikarimSonucu döndürür. Başlangıç olguları değiştirilmez; kopyası üzerinde çalışılır."""
    calisma_olgulari = olgular.copy()
    ateslenen_kurallar = []
    adimlar = []

    while True:
        tetiklenen_kurallar = []

        for kural in kurallar:
            if kural in ateslenen_kurallar:
                continue

            nesne, deger = kural.sonuc

            if nesne in calisma_olgulari:
                continue

            uygun = True

            for kosul in kural.kosullar:
                if not kosul_saglaniyor_mu(kosul, calisma_olgulari):
                    uygun = False
                    break

            if uygun:
                tetiklenen_kurallar.append(kural)

        if not tetiklenen_kurallar:
            break

        secilen = cakisma_coz(tetiklenen_kurallar)

        kullanilan_olgular = {}

        for kosul in secilen.kosullar:
            nesne = kosul[0]
            kullanilan_olgular[nesne] = calisma_olgulari[nesne]

        cakisan_kurallar = []

        for kural in tetiklenen_kurallar:
            if kural != secilen:
                cakisan_kurallar.append(kural)

        nesne, deger = secilen.sonuc
        calisma_olgulari[nesne] = deger

        ateslenen_kurallar.append(secilen)

        adimlar.append(AtesAdimi(
            kural=secilen,
            kullanilan_olgular=kullanilan_olgular,
            yeni_olgu=secilen.sonuc,
            cakisan_kurallar=cakisan_kurallar
        ))

    return CikarimSonucu(calisma_olgulari, adimlar)


def acikla(sonuc):
    """Ateşlenen kuralları adım adım anlatan cümle listesi."""
    aciklamalar = []

    for i, adim in enumerate(sonuc.adimlar, start=1):
        kullanilanlar = []

        for nesne, deger in adim.kullanilan_olgular.items():
            kullanilanlar.append(yuklem(nesne, deger))
        neden = " ve ".join(kullanilanlar)

        nesne, deger = adim.yeni_olgu
        yeni_olgu = yuklem(nesne, deger)

        cumle = f"Adım {i}: {adim.kural.ad} ateşlendi çünkü {neden}. "
        cumle += f"Yeni olgu: {yeni_olgu}." 
        if adim.cakisan_kurallar:
            cakisanlar = []

            for kural in adim.cakisan_kurallar:
                cakisanlar.append(kural.ad)

            cumle += " Çakışan kurallar: " + ", ".join(cakisanlar) + "."  
        if adim.kural.aciklama:
            cumle += " " + adim.kural.aciklama

        aciklamalar.append(cumle)

    return aciklamalar 