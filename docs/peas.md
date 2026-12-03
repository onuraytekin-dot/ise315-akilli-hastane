# Modül 1: Ajan Mimarisi ve PEAS Tasarımı

Sorumlu: Rol 2 (Ajan & Durum Uzayı Modelleme Uzmanı)

Bu belge hocanın Hafta 2 slaytlarındaki PEAS ve ortam türleri anlatımına göre doldurulacaktır.

## Ajan

**Akıllı Hastane ve Otonom Acil Müdahale Ajanı:** Acil çağrı geldiğinde ambulansa rota bulan, hastayı triyaj eden, ön tanı koyan ve hastane kaynaklarını paylaştıran ajandır.

## PEAS Tablosu

Sistemin tamamı için tek tablo.

| Bileşen | Açıklama |
|---|---|
| Başarım Ölçütü (Performance) | Vakaya ve hastaneye en kısa yoldan (en az km) ulaşmak; hastayı doğru triyaj etmek (aciliyet katsayısı); doğru ön tanı ve sevk kararı vermek; yoğun bakım, ameliyathane ve ekip gibi sınırlı kaynakları en acil hastalara vermek; kararı kısa işlem süresinde vermek |
| Ortam (Environment) | Şehir yol ağı (istasyonlar, kavşaklar, hastaneler ve aralarındaki yollar); ambulanslar; hastalar ve ölçümleri; hastanelerin boş yatak, ameliyathane ve ekip durumu; aynı kaynakları isteyen planlı operasyon hastaları |
| Tepkivericiler (Actuators) | Ambulansı bir düğümden komşu düğüme yönlendirmek; hedef hastaneyi seçmek; hastaya aciliyet katsayısı ve ön tanı atamak; boş kaynağı bir hastaya atamak; kararı ve açıklamasını ekrana yazmak |
| Algılayıcılar (Sensors) | Konum bilgisi (ambulansın ve vakanın haritadaki yeri); hasta ölçümleri (vücut sıcaklığı, nabız, ağrı seviyesi, yaş, tansiyon, göğüs ağrısı, tahlil sonuçları); hastanelerin kaynak durumu (boş yatak, ameliyathane, ekip sayısı) |

## Ortam Özellikleri

Her özellik için seçim ve gerekçesi yazılacaktır.

| Özellik | Seçim | Gerekçe |
|---|---|---|
| Tam / kısmi gözlemlenebilir | Kısmi gözlemlenebilir | Ajan trafiği, yoldaki aksaklıkları ve hastanın iç durumunu tam bilemez; yalnızca algılayıcılarının ölçtüğü değerleri görür. |
| Deterministik / stokastik | Stokastik | Aynı eylem farklı sonuç verebilir: hastanın durumu yolda kötüleşebilir, yeni vakalar ve trafik önceden bilinemez. |
| Epizodik / ardışık | Ardışık | Bir hastaya verilen kaynak sonraki hastalar için kullanılamaz; bugünkü karar sonraki kararları etkiler. |
| Statik / dinamik | Dinamik | Ajan karar verirken ortam değişmeye devam eder: yeni çağrılar gelir, yataklar dolar, hastanın durumu değişir. |
| Tek / çoklu ajan | Çoklu ajan | Acil Triyaj Masası ile Planlı Operasyon aynı kaynaklar için rekabet eder; bu durum Minimax ile modellenir. |

## Durum Uzayı: Şehir Grafı G = (V, E)

Kod: `src/arama/sehir_grafi.py`

- **V (düğümler):** Ambulansın bulunabileceği 12 konum. 2 ambulans istasyonu (Istasyon A, Istasyon B), 7 kavşak (Cumhuriyet, Gol Kiyisi, Liman, Merkez, Sanayi, Universite, Yenikent) ve 3 hastane (Devlet Hastanesi, Sehir Hastanesi, Egitim Arastirma Hastanesi). Her düğümün haritadaki (x, y) konumu km cinsindendir.
- **E (kenarlar):** İki düğüm arasındaki 19 yönsüz yol. Kenar maliyeti yolun uzunluğudur (km).

| Arama problemi bileşeni | Bu projede |
|---|---|
| Durum | Ambulansın bulunduğu düğüm |
| Başlangıç durumu | Ambulans istasyonu (ya da vaka konumu) |
| Eylemler | Komşu bir düğüme gitmek: `komsular(ad)` |
| Hedef testi | Ambulans vaka konumuna ya da hedef hastaneye ulaştı mı? |
| Yol maliyeti | Geçilen yolların km toplamı |
| Sezgisel h(n) | Düğümden hedefe kuş uçuşu mesafe: `kus_ucusu(a, b)` |

Her yolun uzunluğu iki ucu arasındaki kuş uçuşu mesafeden kısa değildir (`kenar_ekle` bunu kontrol eder). Bu yüzden h_SLD gerçek kalan maliyeti hiçbir zaman aşmaz, yani kabul edilebilirdir ve A* en kısa rotayı bulur.
