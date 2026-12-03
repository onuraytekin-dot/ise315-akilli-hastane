"""Kritik kaynak dağıtımı: iki oyunculu sıfır toplamlı oyun.

Sorumlu: Rol 5 (Rekabetçi Arama & Minimax Sorumlusu)

Hocanın Hafta 6 slaytlarındaki iki oyunculu oyun tanımına göre:
- Başlangıç durumu: kaynak sayıları, bekleyen hastalar, sıranın kimde olduğu
- Operatörler: uygulanabilir hamleler
- Sonlanma testi: oyun bitti mi?
- Fayda fonksiyonu: MAX'ın puanı eksi MIN'in puanı (sıfır toplam)

Oyuncular:
- MAX: Acil Triyaj Masası (acil hastalar, öncelik puanı = aciliyet katsayısı)
- MIN: Planlı Operasyon Yönetimi (planlı hastalar, öncelik puanı = planlama önceliği)

Bir hamlede sırası gelen taraf, boş bir kaynağı (yoğun bakım yatağı, ameliyathane, cerrahi ekip)
bekleyen hastalarından birine verir ya da pas geçer. Hastaya kaynak veren taraf o hastanın öncelik puanını kazanır.
"""

from dataclasses import dataclass, replace

KAYNAK_TURLERI = ("yogun_bakim", "ameliyathane", "cerrahi_ekip")


@dataclass(frozen=True)
class Hamle:
    kaynak: str = ""        # KAYNAK_TURLERI'nden biri; pas için boş
    hasta_no: int = -1      # bekleyen listesindeki sıra; pas için -1

    @property
    def pas_mi(self):
        return self.hasta_no < 0


@dataclass(frozen=True)
class Durum:
    kaynaklar: tuple                 # (boş yoğun bakım, boş ameliyathane, boş cerrahi ekip)
    acil_bekleyen: tuple             # MAX'ın bekleyen hastalarının öncelik puanları
    planli_bekleyen: tuple           # MIN'in bekleyen hastalarının öncelik puanları
    sira: str = "MAX"                # "MAX" veya "MIN"
    max_puan: float = 0.0
    min_puan: float = 0.0


def baslangic_durumu(yogun_bakim, ameliyathane, cerrahi_ekip, acil_bekleyen, planli_bekleyen):
    kaynaklar = (yogun_bakim, ameliyathane, cerrahi_ekip)
    if any(not isinstance(adet, int) or adet < 0 for adet in kaynaklar):
        raise ValueError("Kaynak adetleri negatif olmayan tam sayılar olmalı.")
    return Durum(kaynaklar, tuple(acil_bekleyen), tuple(planli_bekleyen))


def hamleler(durum):
    """Sırası gelen oyuncunun yapabileceği hamleler (operatörler)."""
    if bitti_mi(durum):
        return []
    bekleyen = durum.acil_bekleyen if durum.sira == "MAX" else durum.planli_bekleyen
    secenekler = []
    for kaynak, adet in zip(KAYNAK_TURLERI, durum.kaynaklar):
        if adet > 0:
            for hasta_no in range(len(bekleyen)):
                secenekler.append(Hamle(kaynak, hasta_no))
    secenekler.append(Hamle())
    return secenekler


def uygula(durum, hamle):
    """Hamle uygulandıktan sonraki yeni durum; sıra diğer oyuncuya geçer."""
    if bitti_mi(durum):
        raise ValueError("Oyun bittikten sonra hamle yapılamaz.")
    max_sirasi = durum.sira == "MAX"
    sonraki_sira = "MIN" if max_sirasi else "MAX"
    if hamle == Hamle():
        return replace(durum, sira=sonraki_sira)

    kaynak_no = KAYNAK_TURLERI.index(hamle.kaynak)
    kaynaklar = list(durum.kaynaklar)
    if kaynaklar[kaynak_no] == 0:
        raise ValueError("Seçilen kaynak tükenmiş.")
    bekleyen = list(durum.acil_bekleyen if max_sirasi else durum.planli_bekleyen)
    if not 0 <= hamle.hasta_no < len(bekleyen):
        raise ValueError("Seçilen hasta bekleme listesinde yok.")
    puan = bekleyen.pop(hamle.hasta_no)
    kaynaklar[kaynak_no] -= 1
    if max_sirasi:
        return replace(durum, kaynaklar=tuple(kaynaklar), sira=sonraki_sira,
                       acil_bekleyen=tuple(bekleyen), max_puan=durum.max_puan + puan)
    return replace(durum, kaynaklar=tuple(kaynaklar), sira=sonraki_sira,
                   planli_bekleyen=tuple(bekleyen), min_puan=durum.min_puan + puan)


def bitti_mi(durum):
    """Sonlanma testi."""
    return not any(durum.kaynaklar) or (not durum.acil_bekleyen and not durum.planli_bekleyen)


def fayda(durum):
    """MAX'ın puanı eksi MIN'in puanı."""
    return durum.max_puan - durum.min_puan
