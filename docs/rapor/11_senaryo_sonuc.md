> Taslak: Onur okuyup kendi cümleleriyle düzenleyecek.

# Rastgele Acil Durum Senaryosu ve Sonuç

Dosya: `src/senaryo.py`

## 11.1 Senaryonun Üretilmesi

`rastgele_senaryo` fonksiyonu:

1. Vaka konumu olarak rastgele bir kavşak seçer.
2. Her ambulans istasyonundan vakaya A* ile yol bulur ve en kısa olanı seçer (en yakın ambulans çıkar).
3. Aynı şekilde vakaya en yakın hastaneyi seçer.
4. Hastanın ölçümlerini gerçekçi aralıklarda rastgele üretir: sıcaklık 36–41°C, nabız 50–160, ağrı 0–10, yaş 18–90, tansiyon, göğüs ağrısı, nefes darlığı, troponin ve lökosit. Ateş olgusu, ölçülen vücut sıcaklığıyla aynı değeri alır.

Aynı tohum (seed) verildiğinde aynı senaryo üretilir; böylece bir sonuç tekrar gösterilebilir.

## 11.2 Beş Adım

`calistir` fonksiyonu modülleri sırayla çağırır:

| Adım | Modül | Ne yapılır |
|---|---|---|
| 1 | Arama | A* ile istasyon → vaka rotası |
| 2 | Bulanık triyaj | Sıcaklık, nabız, ağrı → aciliyet katsayısı |
| 3 | Kural tabanı | İleri zincirleme ile ön tanı, sevk ve açıklama |
| 4 | Kaynak oyunu | Yeni hasta, aciliyet katsayısı kadar puanla acil listesine eklenir; Alfa-Beta ile kaynak dağıtımı |
| 5 | Arama | A* ile vaka → hastane rotası |

Rotalarda A* kullanılmıştır, çünkü karşılaştırmada hem en kısa yolu bulan hem de en az düğüm açan yöntem odur. Kaynak kararında Alfa-Beta kullanılmıştır, çünkü Minimax ile aynı kararı çok daha az düğüme bakarak verir.

Kaynak oyununun başlangıcında hastanede 1 yoğun bakım yatağı, 1 ameliyathane ve 1 cerrahi ekip boştur. Acil listesinde puanı 60 ve 45 olan iki hasta, planlı listesinde puanı 70, 50 ve 35 olan üç hasta beklemektedir. Oyun sonuna kadar oynatılır; her sırada Alfa-Beta'nın seçtiği hamle uygulanır ve kaynakların kime verildiği listelenir.

## 11.3 Örnek Çalıştırma

Tohum 2 ile üretilen senaryo (`calistir(rastgele_senaryo(2))`):

> Vaka: Yenikent | İstasyon: İstasyon B | Hastane: Devlet Hastanesi
>
> 1. Rota (vakaya): İstasyon B → Yenikent (3 km)
> 2. Ölçümler: sıcaklık 40.7, nabız 57, ağrı 1 → aciliyet = 82.0
> 3. Olgular: yaş 28, tansiyon normal, ateş 40.7, göğüs ağrısı baskı, nefes darlığı yok, troponin negatif, lökosit 13.7
>    - Adım 1: K3 ateşlendi çünkü ates(hasta, 40.7) ve lokosit(hasta, 13.7). Yeni olgu: enfeksiyon_bulgusu(hasta, var).
>    - Adım 2: K6 ateşlendi çünkü enfeksiyon_bulgusu(hasta, var). Yeni olgu: on_tani(hasta, enfeksiyon). Çakışan kurallar: K8.
>    - Adım 3: K8 ateşlendi çünkü enfeksiyon_bulgusu(hasta, var). Yeni olgu: sevk(hasta, dahiliye).
> 4. Acil bekleyen: 60, 45, **82 (yeni hasta)** | Planlı bekleyen: 70, 50, 35
>    - MAX: yoğun bakım → puanı 60 olan hasta
>    - MIN: ameliyathane → puanı 70 olan hasta
>    - MAX: cerrahi ekip → puanı 82 olan hasta
>    - Yeni hasta kaynak aldı: **Evet**
> 5. Rota (hastaneye): Yenikent → Üniversite → Devlet Hastanesi (8 km)

Üç kaynağın ikisini MAX, birini MIN alır. MAX'ın en yüksek iki hastası (82 ve 60) hangi sırayla yerleştirilirse yerleştirilsin sonuç aynıdır: (82 + 60) − 70 = 72. Minimax eşit değerli hamlelerden ilk bulduğunu seçtiği için önce 60 puanlı hastaya kaynak verilmiştir.

200 farklı rastgele senaryo hatasız çalışmış, bir senaryonun beş adımı ortalama 2 milisaniyede tamamlanmıştır. Aciliyet katsayısı 45'in üzerinde çıkan her yeni hasta kaynak almıştır; daha düşük aciliyetli hastalarda kaynaklar listedeki daha acil hastalara verilmiştir. Bu, triyaj sonucunun kaynak paylaşımını doğrudan etkilediğini göstermektedir.

## 11.4 Sonuç

Bu projede dersin beş ana konusu tek bir sistemde birleştirilmiştir:

- **Ajan tasarımı:** Sistem PEAS ile tanımlanmış, ortamı kısmi gözlemlenebilir, stokastik, ardışık, dinamik ve çoklu ajanlı olarak belirlenmiştir.
- **Arama:** Beş algoritma aynı şehir haritasında karşılaştırılmıştır. A* her durumda en kısa yolu bulmuş ve UCS'den daha az düğüm açmıştır; Greedy hızlı ama bazen yanlış sonuç vermiştir.
- **Rekabetçi arama:** Kaynak paylaşımı sıfır toplamlı bir oyun olarak modellenmiştir. Alfa-Beta, Minimax ile aynı kararı verirken derinlik 5'te düğümlerin %95'inden fazlasını budamıştır.
- **Kural tabanlı çıkarım:** İleri zincirleme, çakışma çözümü ve açıklama mekanizmasıyla ön tanı ve sevk kararı verilmiş, her karar adım adım gerekçelendirilmiştir.
- **Bulanık mantık:** Kesin sınırı olmayan ölçümlerden Mamdani çıkarımı ve centroid ile aciliyet katsayısı hesaplanmıştır.

Modüller, triyajın aciliyet katsayısının kaynak oyununda öncelik puanı olarak kullanılmasıyla birbirine bağlanmıştır.
