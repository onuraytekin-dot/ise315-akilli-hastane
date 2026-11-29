"""Arama algoritmalarının ortak sonuç biçimi.

Sorumlu: Rol 3 (Bilgisiz Arama Algoritmaları Sorumlusu)

Beş algoritma da aynı biçimde sonuç döndürür; böylece karşılaştırma tablosu ve arayüz hepsini aynı şekilde gösterebilir.
"""

from dataclasses import dataclass, field


@dataclass
class Adim:
    """Hocanın OPEN/CLOSED tablosundaki bir satır."""
    genisletilen: str          # bu adımda genişletilen düğüm
    open_listesi: list         # adım sonundaki OPEN listesi (UCS/Greedy/A* için öncelikleriyle)
    closed_listesi: list       # adım sonundaki CLOSED listesi


@dataclass
class AramaSonucu:
    algoritma: str
    yol: list = field(default_factory=list)   # başlangıçtan hedefe düğümler; çözüm yoksa boş
    maliyet: float = 0.0                       # toplam yol maliyeti (km)
    genisletilen: int = 0                      # hedef dahil genişletilen düğüm sayısı
    sure_ms: float = 0.0                       # harcanan işlem süresi (milisaniye)
    adimlar: list = field(default_factory=list)  # Adim listesi
