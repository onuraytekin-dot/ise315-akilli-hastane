> Taslak: Ensar okuyup kendi cümleleriyle düzenleyecek. Her sekmenin ekran görüntüsünü alıp `docs/rapor/ekran/` klasörüne koy ve aşağıda belirtilen yerlere ekle.

# Arayüz (GUI)

Dosya: `src/arayuz.py`

Arayüz Python'un standart kütüphanesindeki **Tkinter** ile yazılmıştır; ek kütüphane gerekmez. Grafikler (şehir haritası, rota, üyelik fonksiyonları) `tkinter.Canvas` üzerine çizilir. Çalıştırmak için:

```
python -m src.arayuz
```

Arayüz beş sekmeden oluşur.

## 10.1 Arama Sekmesi

- Başlangıç ve hedef düğümü açılır listelerden seçilir.
- "Karşılaştır" düğmesi beş algoritmayı (BFS, DFS, UCS, Greedy, A*) çalıştırır.
- Tabloda her algoritmanın bulduğu yol maliyeti, genişletilen düğüm sayısı ve işlem süresi gösterilir.
- Alttaki listeden bir algoritma seçildiğinde bulduğu rota haritada turuncu çizgiyle çizilir ve adım adım OPEN ve CLOSED listeleri gösterilir.
- Haritada istasyonlar mavi, hastaneler kırmızı, kavşaklar gri gösterilir.

*(Ekran görüntüsü: Arama sekmesi)*

## 10.2 Kaynak Oyunu Sekmesi

- Boş kaynak sayıları (yoğun bakım, ameliyathane, cerrahi ekip), acil ve planlı bekleyen hastaların puanları ve arama derinliği girilir.
- "Hesapla" düğmesi Minimax'ı ve Alfa-Beta'yı aynı durumda çalıştırır.
- En iyi hamle, iki algoritmanın bulduğu değer, ziyaret edilen düğüm sayıları, budanan dal sayısı ve tasarruf yüzdesi gösterilir.

*(Ekran görüntüsü: Kaynak Oyunu sekmesi)*

## 10.3 Kural Tabanı Sekmesi

- Hastanın yaşı, tansiyonu, ateşi, göğüs ağrısı, nefes darlığı, troponin ve lökosit değerleri girilir.
- "Teşhis Et" düğmesi ileri zincirlemeyi çalıştırır.
- Girilen olgular, çıkarılan yeni olgular ve "Neden bu karar verildi?" başlığı altında adım adım açıklama gösterilir.

*(Ekran görüntüsü: Kural Tabanı sekmesi)*

## 10.4 Bulanık Triyaj Sekmesi

- Sıcaklık, nabız ve ağrı değerleri girilir.
- "Hesapla" düğmesi triyajı çalıştırır ve aciliyet katsayısını gösterir.
- Her değişkenin üçgen üyelik fonksiyonları grafik olarak çizilir; girilen değer kesikli çizgiyle işaretlenir.
- Ateşlenen kuralların güçleri listelenir.

*(Ekran görüntüsü: Bulanık Triyaj sekmesi)*

## 10.5 Senaryo Sekmesi

- "Rastgele Senaryo" düğmesi yeni bir acil durum üretir ve beş adımı sırayla çalıştırır.
- Vakaya giden rota, aciliyet katsayısı, ön tanı ve açıklaması, kaynak dağıtımı ve hastaneye giden rota gösterilir.

*(Ekran görüntüsü: Senaryo sekmesi)*
