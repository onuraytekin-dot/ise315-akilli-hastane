"""Bilgili (sezgisel) arama yöntemleri: Greedy Best-First, A*.

Sorumlu: Rol 4 (Bilgili Arama Algoritmaları Sorumlusu)

Hocanın Hafta 5 slaytlarına göre:
- Sezgisel fonksiyon h(n): n düğümünden hedefe kuş uçuşu mesafe (h_SLD); h(hedef) = 0.
- Greedy: f(n) = h(n).
- A*: f(n) = g(n) + h(n); g(n) başlangıçtan n'ye gerçek maliyet.
- h_SLD gerçek kalan maliyeti hiçbir zaman aşmadığı (underestimate) için A* optimaldir.
- Yol silme: aynı düğüme daha pahalı bir yoldan ulaşılırsa o yol atılır.
"""

import time

from .sonuc import AramaSonucu, Adim
from ..ortak.oncelik_kuyrugu import OncelikKuyrugu


def h_sld(graf, dugum, hedef):
    """Sezgisel fonksiyon: kuş uçuşu mesafe."""
    return graf.kus_ucusu(dugum, hedef)


def _yolu_olustur(ata, hedef):
    """Ata sözlüğünden geriye giderek başlangıçtan hedefe yolu oluşturur."""
    yol = []
    mevcut = hedef
    while mevcut is not None:
        yol.append(mevcut)
        mevcut = ata[mevcut]
    yol.reverse()
    return yol


def _open_goster(kuyruk, closed_listesi):
    """OPEN listesini [(oncelik, dugum), ...] olarak, küçük öncelikten büyüğe döndürür.

    A* bir düğüme daha ucuz yol bulunca düğümü kuyruğa yeniden ekler; eski (pahalı)
    kayıt kuyrukta kalır. Burada her düğümün yalnızca en küçük öncelikli kaydı alınır.
    """
    liste = []
    eklenenler = []
    for oncelik, dugum in kuyruk.ogeler():
        if dugum not in closed_listesi and dugum not in eklenenler:
            liste.append((oncelik, dugum))
            eklenenler.append(dugum)
    return liste


def _en_iyi_oncelikli_arama(graf, baslangic, hedef, algoritma, g_kullan):
    """Greedy ve A* için ortak arama. OPEN listesinden en küçük f(n) değerli düğüm genişletilir.

    g_kullan False ise f(n) = h(n) (Greedy), True ise f(n) = g(n) + h(n) (A*).
    """
    baslangic_zamani = time.perf_counter()

    open_kuyrugu = OncelikKuyrugu()
    open_kuyrugu.ekle(h_sld(graf, baslangic, hedef), baslangic)  # g(baslangic) = 0
    closed_listesi = []
    ata = {baslangic: None}
    g = {baslangic: 0.0}  # başlangıçtan düğüme bilinen yol maliyeti
    adimlar = []
    yol = []
    maliyet = 0.0

    while not open_kuyrugu.bos_mu():
        _, dugum = open_kuyrugu.cikar()

        # Düğümün eski, pahalı kaydı: düğüm daha ucuz yoldan zaten genişletildi.
        if dugum in closed_listesi:
            continue
        closed_listesi.append(dugum)

        # Hedef testi, düğüm genişletilmek üzere seçildiğinde yapılır.
        if dugum == hedef:
            yol = _yolu_olustur(ata, hedef)
            maliyet = g[hedef]
        else:
            for komsu, kenar_maliyeti in graf.komsular(dugum):
                if komsu in closed_listesi:
                    continue

                yeni_g = g[dugum] + kenar_maliyeti
                ilk_kez = komsu not in g
                # Yol silme (A*): daha ucuz yol bulunduysa pahalı olanın yerini alır.
                daha_ucuz = g_kullan and not ilk_kez and yeni_g < g[komsu]

                if ilk_kez or daha_ucuz:
                    g[komsu] = yeni_g
                    ata[komsu] = dugum
                    oncelik = h_sld(graf, komsu, hedef)
                    if g_kullan:
                        oncelik += yeni_g
                    open_kuyrugu.ekle(oncelik, komsu)

        adimlar.append(Adim(
            genisletilen=dugum,
            open_listesi=_open_goster(open_kuyrugu, closed_listesi),
            closed_listesi=list(closed_listesi),
        ))

        if dugum == hedef:
            break

    sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return AramaSonucu(
        algoritma=algoritma,
        yol=yol,
        maliyet=maliyet,
        genisletilen=len(closed_listesi),
        sure_ms=sure_ms,
        adimlar=adimlar,
    )


def greedy(graf, baslangic, hedef):
    """Açgözlü En İyi Öncelikli Arama."""
    return _en_iyi_oncelikli_arama(graf, baslangic, hedef, "Greedy", g_kullan=False)


def a_yildiz(graf, baslangic, hedef):
    """A* Algoritması."""
    return _en_iyi_oncelikli_arama(graf, baslangic, hedef, "A*", g_kullan=True)
