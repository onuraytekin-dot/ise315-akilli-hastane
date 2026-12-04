"""Kural tabanlı tıbbi karar destek sisteminin bilgi tabanı.

Sorumlu: Rol 7 (Mantıksal Bilgi Tabanı Mühendisi)

Hocanın Hafta 7 slaytlarına göre bilgi tabanı IF-THEN kurallarından oluşur.
Her koşul nesne-işlem-değer üçlüsüdür, örneğin:
    IF  'yaş' > 50  AND  'tansiyon' = 'yüksek'  THEN  kalp krizi riski
Olgular (facts) bir sözlükte tutulur: {"yas": 55, "tansiyon": "yuksek", "ates": 38.6, ...}.
Çıkarım motorunun ürettiği yeni olgular da aynı sözlüğe eklenir.
Raporda ve açıklamalarda olgular yüklem biçiminde gösterilir: tansiyon(hasta, yüksek).

Kullanılacak olgular (ister): yaş, tansiyon, ateş, göğüs ağrısı, tahlil sonuçları.
olgu sözlüğü (senaryo ve arayüz bu isimleri kullanmalı):
yas : tam sayı 
tansiyon : "dusuk"/ "normal"/ "yuksek"
ates : derece cinsinden ondalıklı sayı
gogus_agrisi : "baski"/"batici"/"yok"
nefes_darligi : "var"/"yok"
troponin : "pozitif"/"negatif"
lokosit : bin/µL, sayı
Kuralların çıkardığı olgular:
kalp_krizi_riski : "var"  (K1)
kardiyak_belirti : "var"  (K2)
enfeksiyon_bulgusu : "var"  (K3)
on_tani : "kalp_krizi_suphesi" / "akut_koroner_sendrom_suphesi" / "enfeksiyon"  (K4, K5, K6)
sevk : "acil_kardiyoloji" / "dahiliye"  (K7, K8)
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Kural:
    ad: str
    kosullar: tuple           # (("yas", ">", 50), ("tansiyon", "=", "yuksek"), ...)
    sonuc: tuple              # yeni olgu, örneğin ("kalp_krizi_riski", True)
    oncelik: int = 0          # çakışmada büyük olan önce ateşlenir
    aciklama: str = ""        # açıklama mekanizmasında kullanılan cümle


KURALLAR = [
    # Rol 7: Kurallar buraya yazılacak. Hocanın Hafta 7 örneği başlangıç olarak alınabilir:
    #   Kural 1: yaş > 50 ve tansiyon yüksek  ->  kalp krizi riski
    #   Kural 2: göğüs ağrısı baskı tipinde ve nefes darlığı var  ->  risk artar, acil müdahale
    Kural(
        ad="K1",
        kosullar=(("yas", ">", 50), ("tansiyon", "=", "yuksek")),
        sonuc=("kalp_krizi_riski", "var"),
        oncelik=4,
        aciklama="50 yaş üstü ve tansiyonu yüksek hastada kalp krizi riski vardır.",
    ),
    Kural(
        ad="K2",
        kosullar=(("gogus_agrisi", "=", "baski"), ("nefes_darligi", "=", "var")),
        sonuc=("kardiyak_belirti", "var"),
        oncelik=5,
        aciklama="Göğüs ağrısı baskı tipinde ve nefes darlığı olan hastada kardiyak belirti vardır.",
    ),
    Kural(
        ad="K3",
        kosullar=(("ates", ">=", 38.0), ("lokosit", ">", 12)),
        sonuc=("enfeksiyon_bulgusu", "var"),
        oncelik=5,
        aciklama="Ateşi 38.0 ve üzeri olan ve lokosit 12'den fazla olan hastada enfeksiyon bulgusu vardır.",
    ),
    Kural(
        ad="K4",
        kosullar=(("kalp_krizi_riski", "=", "var"),("kardiyak_belirti", "=", "var")),
        sonuc=("on_tani", "kalp_krizi_suphesi"),
        oncelik=6,
        aciklama="Kalp krizi riski olan ve kardiyak belirti olan hastada kalp krizi şüphesi vardır.",
    ),
    Kural(
        ad="K5",   
        kosullar=(("kardiyak_belirti", "=", "var"),("troponin", "=", "pozitif")),
        sonuc=("on_tani", "akut_koroner_sendrom_suphesi"),
        oncelik=8,
        aciklama="Kardiyak belirti olan ve troponin pozitif olan hastada akut koroner sendrom şüphesi vardır.",
    ),
    Kural(
        ad="K6",    
        kosullar=(("enfeksiyon_bulgusu", "=", "var"),),
        sonuc=("on_tani", "enfeksiyon"),
        oncelik=6,
        aciklama="Enfeksiyon bulgusu olan hastada ön tanı enfeksiyondur.",
    ), 
    Kural(
        ad="K7",
        kosullar=(("kardiyak_belirti", "=", "var"),),
        sonuc=("sevk", "acil_kardiyoloji"),
        oncelik=3,
        aciklama="Kardiyak belirti olan hasta acil kardiyolojiye sevk edilmelidir.",
    ),
    Kural(
        ad="K8",    
        kosullar=(("enfeksiyon_bulgusu", "=", "var"),),
        sonuc=("sevk", "dahiliye"),
        oncelik=3,
        aciklama="Enfeksiyon bulgusu olan hasta dahiliyeye sevk edilmelidir.",
    ),
]

def yuklem(nesne, deger):
    """Olguyu yüklem biçiminde yazar: tansiyon(hasta, yüksek)."""
    return f"{nesne}(hasta, {deger})"
