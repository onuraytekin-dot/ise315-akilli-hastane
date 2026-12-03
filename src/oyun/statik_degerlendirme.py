"""Statik değerlendirme fonksiyonu.

Sorumlu: Rol 6 (α-β Budama & Analiz Sorumlusu)

Derinlik sınırına gelindiğinde, oyun henüz bitmemiş bir durumun ne kadar iyi olduğunu tahmin eder.
MAX (Acil Triyaj Masası) için iyi durumlara yüksek,
MIN (Planlı Operasyon Yönetimi) için iyi durumlara düşük değer verir.

Fikir, Tic-Tac-Toe örneğindeki e(p) ile aynıdır:
    e(p) = MAX'ın hâlâ kazanabileceği - MIN'in hâlâ kazanabileceği
Bizim oyunumuzda:
    e(durum) = (MAX puanı - MIN puanı)                 -> şimdiye kadar kesinleşen fark
             + (MAX'ın kalan kaynaklardan tahmini kazancı)
             - (MIN'in kalan kaynaklardan tahmini kazancı)
"""


def degerlendir(durum):
    """Durumun MAX açısından tahmini değeri.

    Tahmin: Kalan kaynaklar, sırası gelen taraftan başlayarak tek tek dağıtılır.
    Her taraf sırası gelince bekleyen hastalarının en yüksek puanlısını alır.
    Bekleyen hastası kalmayan taraf pas geçer.
    """
    # 1) Şu ana kadarki puan farkı (MAX - MIN), fayda fonksiyonuyla aynı hesap
    skor = durum.max_puan - durum.min_puan

    # 2) Bekleyen hastaları büyükten küçüğe sırala (sorted yeni liste döndürür, durum bozulmaz)
    acil = sorted(durum.acil_bekleyen, reverse=True)
    planli = sorted(durum.planli_bekleyen, reverse=True)

    # 3) Toplam boş kaynak sayısı ve sıranın kimde olduğu
    kalan_kaynak = sum(durum.kaynaklar)
    sira = durum.sira

    # 4) Kaynak ve bekleyen hasta oldukça dağıtıma devam et
    while kalan_kaynak > 0 and (acil or planli):
        if sira == "MAX" and acil:        # MAX'ın bekleyeni varsa en yüksek puanlıyı alır
            skor += acil.pop(0)
            kalan_kaynak -= 1
        elif sira == "MIN" and planli:    # MIN'in bekleyeni varsa en yüksek puanlıyı alır
            skor -= planli.pop(0)
            kalan_kaynak -= 1
        # bekleyeni olmayan taraf pas geçer; her durumda sıra karşı tarafa geçer
        sira = "MIN" if sira == "MAX" else "MAX"

    # 5) MAX için iyi durum -> büyük sayı, MIN için iyi durum -> küçük sayı
    return skor