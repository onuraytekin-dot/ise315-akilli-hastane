# Sistem Mimarisi

Bu belge modüllerin birbirine hangi verileri aktardığını ve her modülün dışarıya hangi fonksiyonları sunduğunu tanımlar. Herkes kendi modülünü bu arayüze uyarak yazar. Böylece modüller ayrı ayrı geliştirilip sonunda sorunsuz birleştirilebilir.

## Genel Akış (Rastgele Acil Durum Senaryosu)

Canlı demoda tek bir senaryo bütün modülleri sırayla çalıştırır (`src/senaryo.py`):

```
Rastgele senaryo üretilir
  (vaka konumu, en yakın istasyon, hedef hastane, hastanın ölçümleri)
        │
        ▼
[Modül 2] Ambulans rotası: istasyon → vaka konumu
        │   AramaSonucu (yol, maliyet, genişletilen düğüm, süre, OPEN/CLOSED adımları)
        ▼
[Modül 5] Bulanık triyaj: vücut sıcaklığı, nabız, ağrı → aciliyet katsayısı (0–100)
        │
        ▼
[Modül 4] Kural tabanlı ön tanı: yaş, tansiyon, ateş, göğüs ağrısı, tahlil → risk, ön tanı, sevk kararı, açıklama
        │
        ▼
[Modül 3] Kaynak paylaşımı: yeni hasta acil kuyruğuna aciliyet katsayısıyla eklenir;
        │   Triyaj Masası (MAX) ile Planlı Operasyon (MIN) yatak, ameliyathane ve ekip için oynar
        ▼
[Modül 2] Ambulans rotası: vaka konumu → hedef hastane
        │
        ▼
Arayüz sonuçları gösterir (`src/arayuz.py`)
```

Modül 1 (PEAS ve ortam özellikleri) bir kod modülü değildir; `docs/peas.md` içinde tablo olarak yazılır ve rapora aktarılır.

## Klasör Yapısı

```
ise315-akilli-hastane/
├── README.md
├── docs/
│   ├── mimari.md                 Rol 1
│   └── peas.md                   Rol 2
└── src/
    ├── ortak/
    │   └── oncelik_kuyrugu.py    Rol 3  (UCS, Greedy ve A* için kendi min-heap'imiz)
    ├── arama/
    │   ├── sehir_grafi.py        Rol 2  (G=(V,E), koordinatlar, kuş uçuşu mesafe)
    │   ├── sonuc.py              Rol 3  (AramaSonucu ve Adim veri yapıları)
    │   ├── bilgisiz.py           Rol 3  (BFS, DFS, UCS)
    │   ├── bilgili.py            Rol 4  (Greedy, A*)
    │   └── karsilastirma.py      Rol 4  (beş algoritmanın karşılaştırma tablosu)
    ├── oyun/
    │   ├── kaynak_oyunu.py       Rol 5  (durum, hamleler, sonlanma testi, fayda)
    │   ├── minimax.py            Rol 5
    │   ├── statik_degerlendirme.py Rol 6
    │   └── alfabeta.py           Rol 6
    ├── kural/
    │   ├── bilgi_tabani.py       Rol 7  (olgular ve IF-THEN kuralları)
    │   └── cikarim_motoru.py     Rol 8  (ileri zincirleme, çakışma çözümü, açıklama)
    ├── bulanik/
    │   ├── uyelik.py             Rol 9  (üçgen üyelik fonksiyonu, dilsel değişkenler)
    │   └── mamdani.py            Rol 9  (kural tabanı, min-max çıkarım, centroid)
    ├── senaryo.py                Rol 1  (rastgele senaryo ve modüllerin birleştirilmesi)
    └── arayuz.py                 Rol 10 (Tkinter arayüzü)
```

## Modül Arayüzleri

### Ortak: Öncelik Kuyruğu (`src/ortak/oncelik_kuyrugu.py`, Rol 3)

- `OncelikKuyrugu.ekle(oncelik, oge)`
- `OncelikKuyrugu.cikar() -> (oncelik, oge)`: en küçük öncelikli öğeyi çıkarır.
- `OncelikKuyrugu.bos_mu() -> bool`
- `OncelikKuyrugu.ogeler() -> list`: OPEN listesini göstermek için, kuyruğu bozmadan sıralı kopya.

İster "veri yapıları sıfırdan" dediği için Python'un `heapq` modülü kullanılmaz.

### Modül 2: Arama

`SehirGrafi` (Rol 2):
- `dugumler`: `{ad: (x_km, y_km)}`
- `komsular(ad) -> list[(komsu, maliyet_km)]`: komşular alfabetik sırayla döner (hocanın ağaçlarındaki soldan sağa sıra).
- `kus_ucusu(a, b) -> float`: iki düğüm arasındaki düz çizgi uzaklığı (km). h_SLD bundan hesaplanır.
- `ornek_sehir() -> SehirGrafi`: demoda kullanılan sabit şehir haritası.

Kenar maliyeti yol uzunluğudur (km). Kuş uçuşu mesafe hiçbir zaman yol uzunluğunu aşmadığı için h(n) kabul edilebilirdir ve A* en uygun rotayı bulur.

`AramaSonucu` (Rol 3, `sonuc.py`):
- `algoritma`, `yol` (düğüm listesi), `maliyet` (km), `genisletilen` (hedef dahil genişletilen düğüm sayısı), `sure_ms`, `adimlar` (her adımda genişletilen düğüm, OPEN listesi ve CLOSED listesi)

Algoritmalar (hepsi aynı imza: `fonksiyon(graf, baslangic, hedef) -> AramaSonucu`):
- `bfs`, `dfs`, `ucs` (Rol 3, `bilgisiz.py`)
- `greedy`, `a_yildiz` (Rol 4, `bilgili.py`)

Ortak kurallar (hocanın Hafta 4 ve 5 slaytlarına göre):
- Hedef testi, düğüm OPEN listesine eklenirken değil, genişletilmek üzere seçildiğinde yapılır.
- Genişletilen düğüm sayısına hedef düğüm de dahildir.
- UCS ve A*'da bir düğüme daha ucuz bir yoldan ulaşılırsa maliyet ve ata güncellenir, pahalı yol atılır.
- Greedy'de f(n) = h(n), A*'da f(n) = g(n) + h(n).

`karsilastirma.py` (Rol 4): `hepsini_calistir(graf, baslangic, hedef) -> list[AramaSonucu]`

### Modül 3: Kaynak Paylaşım Oyunu

Oyun (Rol 5, `kaynak_oyunu.py`): İki oyunculu, sıfır toplamlı.
- MAX: Acil Triyaj Masası. MIN: Planlı Operasyon Yönetimi.
- Durum: boş yoğun bakım yatağı, boş ameliyathane, boş cerrahi ekip sayıları; iki tarafın bekleyen hasta listeleri (öncelik puanlarıyla); sıranın kimde olduğu; iki tarafın o ana kadar topladığı puan.
- Hamle: sırası gelen taraf, boş bir kaynağı bekleyen hastalarından birine verir ya da pas geçer.
- Sonlanma: kaynak kalmadığında ya da iki tarafın da bekleyen hastası bittiğinde.
- Fayda: MAX'ın puanı eksi MIN'in puanı. Biri ne kazanırsa diğeri o kadar kaybeder.

Fonksiyonlar: `baslangic_durumu(...)`, `hamleler(durum)`, `uygula(durum, hamle)`, `bitti_mi(durum)`, `fayda(durum)`

Statik değerlendirme (Rol 6, `statik_degerlendirme.py`): `degerlendir(durum) -> float`. Derinlik sınırına gelindiğinde çağrılır. MAX için iyi durumlara yüksek, MIN için iyi durumlara düşük değer verir.

Arama (aynı oyun ağacı üzerinde):
- `minimax(durum, derinlik) -> (deger, hamle, istatistik)` (Rol 5)
- `alfa_beta(durum, derinlik) -> (deger, hamle, istatistik)` (Rol 6)
- `istatistik`: ziyaret edilen düğüm sayısı ve değerlendirilen yaprak sayısı. Alfa-Beta ayrıca budanan dal sayısını döndürür. Tasarruf = Minimax'ın değerlendirdiği yaprak sayısı eksi Alfa-Beta'nınki.

### Modül 4: Kural Tabanlı Çıkarım

Bilgi tabanı (Rol 7, `bilgi_tabani.py`):
- Olgular bir sözlükte tutulur: `{"yas": 55, "tansiyon": "yuksek", "ates": 38.6, "gogus_agrisi": "baski", ...}`. Çıkarılan yeni olgular da aynı sözlüğe eklenir.
- `Kural`: `ad`, `kosullar` (hocanın Hafta 7 gösterimindeki gibi nesne-işlem-değer üçlüleri, örneğin `("yas", ">", 50)`), `sonuc` (yeni olgu), `oncelik`, `aciklama`.
- Kurallar kodun içine gömülmez; `KURALLAR` listesinde tutulur.

Çıkarım motoru (Rol 8, `cikarim_motoru.py`):
- `ileri_zincirleme(olgular, kurallar) -> CikarimSonucu`: Koşulları sağlanan kuralları bulur, çakışma varsa birini seçer, Modus Ponens ile sonucunu olgulara ekler; yeni olgu çıkmayana kadar devam eder.
- Çakışma çözümü: önce en yüksek öncelikli kural; öncelik eşitse en spesifik (koşul sayısı en fazla) kural.
- `acikla(sonuc) -> list[str]`: Hangi kuralın hangi olgularla ateşlendiğini adım adım anlatan cümleler.

### Modül 5: Bulanık Triyaj

Üyelik fonksiyonları (Rol 9, `uyelik.py`):
- `ucgen(x, x1, xt, x2)`: Hocanın formülü μ(x) = max{min[(x−x1)/(xt−x1), (x2−x)/(x2−xt)], 0}
- Giriş değişkenleri: vücut sıcaklığı (Normal, Hafif Ateş, Yüksek Ateş), nabız (Düşük, Normal, Taşikardi), ağrı seviyesi 0–10 (Hafif, Orta, Şiddetli)
- Çıkış değişkeni: aciliyet katsayısı 0–100 (Düşük, Orta, Yüksek)
- `bulaniklastir(degisken, x) -> {kume: uyelik}`

Mamdani çıkarımı (Rol 9, `mamdani.py`):
- Kural gücü: koşulların üyelik derecelerinin en küçüğü (min).
- Kesme: kuralın çıkış kümesi kural gücünden kesilir (min).
- Birleştirme: kesilmiş kümelerin her noktadaki en büyüğü (max).
- Centroid: z* = Σ μ(z)·z / Σ μ(z), çıkış aralığı 0,1 adımla taranır.
- `triyaj(sicaklik, nabiz, agri) -> TriyajSonucu` (aciliyet katsayısı, giriş üyelik dereceleri, kural güçleri)

## Arayüz (Rol 10)

Tkinter ile, ek kütüphane gerektirmeden. Sekmeler:
1. Arama: başlangıç ve hedef seçimi, algoritma seçimi, graf üzerinde rota, OPEN/CLOSED adımları, karşılaştırma tablosu
2. Kaynak Oyunu: kaynak sayıları ve derinlik girişi, Minimax ve Alfa-Beta sonuçları, budama tasarrufu
3. Kural Tabanı: hasta olguları girişi, ön tanı ve adım adım açıklama
4. Bulanık Triyaj: sıcaklık, nabız, ağrı girişi; üyelik fonksiyonu grafikleri; aciliyet katsayısı
5. Senaryo: "Rastgele Senaryo" düğmesi ve bütün akışın sonucu
