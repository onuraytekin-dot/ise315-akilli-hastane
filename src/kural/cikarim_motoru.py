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
    raise NotImplementedError("Rol 8")


def cakisma_coz(tetiklenen_kurallar):
    """Tetiklenen kurallar arasından ateşlenecek olanı seçer."""
    raise NotImplementedError("Rol 8")


def ileri_zincirleme(olgular, kurallar):
    """CikarimSonucu döndürür. Başlangıç olguları değiştirilmez; kopyası üzerinde çalışılır."""
    raise NotImplementedError("Rol 8")


def acikla(sonuc):
    """Ateşlenen kuralları adım adım anlatan cümle listesi."""
    raise NotImplementedError("Rol 8")
