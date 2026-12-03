"""Bilgisiz arama yöntemleri: BFS, DFS, UCS.

Sorumlu: Rol 3 (Bilgisiz Arama Algoritmaları Sorumlusu)

Hocanın Hafta 4 slaytlarına göre:
- BFS: OPEN listesi kuyruk (FIFO); en sığ düğüm önce genişletilir.
- DFS: OPEN listesi yığın (LIFO); çocuklar listenin başına eklenir.
- UCS: OPEN listesi öncelik kuyruğu; kökten toplam maliyeti en az olan düğüm genişletilir.
  Bir düğüme daha ucuz bir yoldan ulaşılırsa maliyet ve ata güncellenir.
- Hedef testi, düğüm genişletilmek üzere seçildiğinde yapılır.
- Genişletilen düğüm sayısına hedef düğüm de dahildir.
- İşlem süresi time.perf_counter() ile ölçülür.
"""

import time

from .sonuc import AramaSonucu, Adim
from ..ortak.oncelik_kuyrugu import OncelikKuyrugu


def _yolu_olustur(ata, hedef):
    """Ata sözlüğünden geriye giderek başlangıçtan hedefe yolu oluşturur."""
    yol = []
    mevcut = hedef
    while mevcut is not None:
        yol.append(mevcut)
        mevcut = ata[mevcut]
    yol.reverse()
    return yol


def bfs(graf, baslangic, hedef):
    """Genişlik Öncelikli Arama."""
    baslangic_zamani = time.perf_counter()

    open_listesi = [baslangic]
    closed_listesi = []
    ata = {baslangic: None}
    maliyetler = {baslangic: 0.0}
    adimlar = []

    while open_listesi:
        dugum = open_listesi.pop(0)  # kuyrukta en öndekini al
        closed_listesi.append(dugum)

        if dugum == hedef:
            adimlar.append(Adim(
                genisletilen=dugum,
                open_listesi=list(open_listesi),
                closed_listesi=list(closed_listesi),
            ))
            sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
            return AramaSonucu(
                algoritma="BFS",
                yol=_yolu_olustur(ata, hedef),
                maliyet=maliyetler[hedef],
                genisletilen=len(closed_listesi),
                sure_ms=sure_ms, # milisaniye
                adimlar=adimlar,
            )

        for komsu, kenar_maliyeti in graf.komsular(dugum):
            if komsu not in closed_listesi and komsu not in open_listesi:
                open_listesi.append(komsu)  # kuyruğun sonuna ekle
                ata[komsu] = dugum
                maliyetler[komsu] = maliyetler[dugum] + kenar_maliyeti

        adimlar.append(Adim(
            genisletilen=dugum,
            open_listesi=list(open_listesi),
            closed_listesi=list(closed_listesi),
        ))

    sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return AramaSonucu(
        algoritma="BFS",
        yol=[],
        maliyet=0.0,
        genisletilen=len(closed_listesi),
        sure_ms=sure_ms,
        adimlar=adimlar,
    )


def dfs(graf, baslangic, hedef):
    """Derinlik Öncelikli Arama. Döngüye girmemek için CLOSED listesindeki düğümler tekrar açılmaz."""
    baslangic_zamani = time.perf_counter()

    open_listesi = [baslangic]
    closed_listesi = []
    ata = {baslangic: None}
    maliyetler = {baslangic: 0.0}
    adimlar = []

    while open_listesi:
        dugum = open_listesi.pop(0)  # yığının başındakini al
        closed_listesi.append(dugum)

        if dugum == hedef:
            adimlar.append(Adim(
                genisletilen=dugum,
                open_listesi=list(open_listesi),
                closed_listesi=list(closed_listesi),
            ))
            sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
            return AramaSonucu(
                algoritma="DFS",
                yol=_yolu_olustur(ata, hedef),
                maliyet=maliyetler[hedef],
                genisletilen=len(closed_listesi),
                sure_ms=sure_ms,
                adimlar=adimlar,
            )

        yeni_cocuklar = []
        for komsu, kenar_maliyeti in graf.komsular(dugum):
            if komsu not in closed_listesi and komsu not in open_listesi:
                yeni_cocuklar.append(komsu)
                ata[komsu] = dugum
                maliyetler[komsu] = maliyetler[dugum] + kenar_maliyeti

        # Çocuklari alfabetik sırada OPEN listesinin başına ekle (yığın)
        open_listesi = yeni_cocuklar + open_listesi

        adimlar.append(Adim(
            genisletilen=dugum,
            open_listesi=list(open_listesi),
            closed_listesi=list(closed_listesi),
        ))

    sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return AramaSonucu( 
        algoritma="DFS",
        yol=[],
        maliyet=0.0,
        genisletilen=len(closed_listesi),
        sure_ms=sure_ms,
        adimlar=adimlar,
    )


def _ucs_open_listesi(open_kuyrugu, closed_listesi):
    """OPEN listesini [(maliyet, dugum), ...] olarak, eski pahalı kopyaları filtreleyerek döndürür."""
    liste = []
    eklenenler = []
    for oncelik, dugum in open_kuyrugu.ogeler():
        if dugum not in closed_listesi and dugum not in eklenenler:
            liste.append((oncelik, dugum))
            eklenenler.append(dugum)
    return liste


def ucs(graf, baslangic, hedef):
    """Eşit Maliyetli Arama."""
    baslangic_zamani = time.perf_counter()

    open_kuyrugu = OncelikKuyrugu()
    open_kuyrugu.ekle(0.0, baslangic)
    closed_listesi = []
    ata = {baslangic: None}
    maliyetler = {baslangic: 0.0}
    adimlar = []

    while not open_kuyrugu.bos_mu():
        _, dugum = open_kuyrugu.cikar()

        # düğüm daha önce daha ucuz yoldan açıldıysa eski kaydı geç
        if dugum in closed_listesi:
            continue
        closed_listesi.append(dugum)

        # hedef kontrolü kuyruktan çıkarken yapılır--> ilk ulaşılan yol en ucuz yol olmayabilir
        if dugum == hedef:
            adimlar.append(Adim(
                genisletilen=dugum,
                open_listesi=_ucs_open_listesi(open_kuyrugu, closed_listesi),
                closed_listesi=list(closed_listesi),
            ))
            sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
            return AramaSonucu(
                algoritma="UCS",
                yol=_yolu_olustur(ata, hedef),
                maliyet=maliyetler[hedef],
                genisletilen=len(closed_listesi),
                sure_ms=sure_ms,
                adimlar=adimlar,
            )

        for komsu, kenar_maliyeti in graf.komsular(dugum):
            if komsu in closed_listesi:
                continue

            yeni_maliyet = maliyetler[dugum] + kenar_maliyeti
            # ilk kez görülüyorsa veya daha ucuz yol bulunduysa güncelle
            if komsu not in maliyetler or yeni_maliyet < maliyetler[komsu]:
                maliyetler[komsu] = yeni_maliyet
                ata[komsu] = dugum
                open_kuyrugu.ekle(yeni_maliyet, komsu)

        adimlar.append(Adim(
            genisletilen=dugum,
            open_listesi=_ucs_open_listesi(open_kuyrugu, closed_listesi),
            closed_listesi=list(closed_listesi),
        ))

    sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return AramaSonucu( 
        algoritma="UCS",
        yol=[],
        maliyet=0.0,
        genisletilen=len(closed_listesi),
        sure_ms=sure_ms,
        adimlar=adimlar,
    )
