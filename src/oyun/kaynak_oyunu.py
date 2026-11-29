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

from dataclasses import dataclass, field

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
    raise NotImplementedError("Rol 5")


def hamleler(durum):
    """Sırası gelen oyuncunun yapabileceği hamleler (operatörler)."""
    raise NotImplementedError("Rol 5")


def uygula(durum, hamle):
    """Hamle uygulandıktan sonraki yeni durum; sıra diğer oyuncuya geçer."""
    raise NotImplementedError("Rol 5")


def bitti_mi(durum):
    """Sonlanma testi."""
    raise NotImplementedError("Rol 5")


def fayda(durum):
    """MAX'ın puanı eksi MIN'in puanı."""
    raise NotImplementedError("Rol 5")
