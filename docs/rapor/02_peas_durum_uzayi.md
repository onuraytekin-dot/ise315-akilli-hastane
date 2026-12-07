# Modül 1: Ajan Mimarisi ve PEAS Tasarımı

## 1.1 Ajan

**Akıllı Hastane ve Otonom Acil Müdahale Ajanı:** Acil çağrı geldiğinde ambulansa rota bulan, hastayı triyaj eden, ön tanı koyan ve hastane kaynaklarını paylaştıran ajandır.

**Ajan türü:** Hedef tabanlı ve fayda tabanlı ajan. Hedefi bellidir: ambulansı vakaya, sonra hastayı hastaneye ulaştırmak. Birden çok seçenek olduğunda (hangi rota, hangi hastaya hangi kaynak) en yüksek faydayı sağlayanı seçer: en kısa yolu, en acil hastayı.

## 1.2 PEAS Tablosu

| Bileşen | Açıklama |
|---|---|
| Başarım Ölçütü (Performance) | Vakaya ve hastaneye en kısa yoldan (en az km) ulaşmak; hastayı doğru triyaj etmek (aciliyet katsayısı); doğru ön tanı ve sevk kararı vermek; yoğun bakım, ameliyathane ve ekip gibi sınırlı kaynakları en acil hastalara vermek; kararı kısa işlem süresinde vermek |
| Ortam (Environment) | Şehir yol ağı (istasyonlar, kavşaklar, hastaneler ve aralarındaki yollar); ambulanslar; hastalar ve ölçümleri; hastanelerin boş yatak, ameliyathane ve ekip durumu; aynı kaynakları isteyen planlı operasyon hastaları |
| Tepkivericiler (Actuators) | Ambulansı bir düğümden komşu düğüme yönlendirmek; hedef hastaneyi seçmek; hastaya aciliyet katsayısı ve ön tanı atamak; boş kaynağı bir hastaya atamak; kararı ve açıklamasını ekrana yazmak |
| Algılayıcılar (Sensors) | Konum bilgisi (ambulansın ve vakanın haritadaki yeri); hasta ölçümleri (vücut sıcaklığı, nabız, ağrı seviyesi, yaş, tansiyon, göğüs ağrısı, tahlil sonuçları); hastanelerin kaynak durumu (boş yatak, ameliyathane, ekip sayısı) |

## 1.3 Ortam Özellikleri

| Özellik | Seçim | Gerekçe |
|---|---|---|
| Tam / kısmi gözlemlenebilir | Kısmi gözlemlenebilir | Ajan trafiği, yoldaki aksaklıkları ve hastanın iç durumunu tam bilemez; yalnızca algılayıcılarının ölçtüğü değerleri görür. |
| Deterministik / stokastik | Stokastik | Aynı eylem farklı sonuç verebilir: hastanın durumu yolda kötüleşebilir, yeni vakalar ve trafik önceden bilinemez. |
| Epizodik / ardışık | Ardışık | Bir hastaya verilen kaynak sonraki hastalar için kullanılamaz; bugünkü karar sonraki kararları etkiler. |
| Statik / dinamik | Dinamik | Ajan karar verirken ortam değişmeye devam eder: yeni çağrılar gelir, yataklar dolar, hastanın durumu değişir. |
| Tek / çoklu ajan | Çoklu ajan | Acil Triyaj Masası ile Planlı Operasyon aynı kaynaklar için rekabet eder; bu durum Minimax ile modellenir. |
| Ayrık / sürekli | Ayrık | Gerçekte konum ve zaman süreklidir, ama şehir sonlu bir graf olarak modellendiği için ajan sayılı sayıda durum arasında hareket eder. |
| Bilinen / bilinmeyen | Bilinen | Yol haritası ve her yolun uzunluğu ajan tarafından bilinir; bir eylemin sonucu (komşu düğüme geçmek) önceden bellidir. |

# Modül 2: Durum Uzayı

## 2.1 Şehir Grafı G = (V, E)

Şehirdeki ambulans ağı bir graf olarak modellenmiştir (`src/arama/sehir_grafi.py`).

- **V (düğümler):** 12 konum. 2 ambulans istasyonu (İstasyon A, İstasyon B), 7 kavşak (Cumhuriyet, Göl Kıyısı, Liman, Merkez, Sanayi, Üniversite, Yenikent) ve 3 hastane (Devlet Hastanesi, Şehir Hastanesi, Eğitim Araştırma Hastanesi). Her düğümün haritadaki (x, y) konumu km cinsindendir.
- **E (kenarlar):** 19 yönsüz yol. Kenar maliyeti yolun uzunluğudur (km).

| Düğüm | Tür | (x, y) km |
|---|---|---|
| İstasyon A | Ambulans istasyonu | (3, 4) |
| İstasyon B | Ambulans istasyonu | (10, 9) |
| Merkez | Kavşak | (5, 5) |
| Cumhuriyet | Kavşak | (2, 7) |
| Yenikent | Kavşak | (8, 8) |
| Sanayi | Kavşak | (9, 3) |
| Göl Kıyısı | Kavşak | (1, 2) |
| Üniversite | Kavşak | (6, 10) |
| Liman | Kavşak | (12, 6) |
| Devlet Hastanesi | Hastane | (4, 8) |
| Şehir Hastanesi | Hastane | (7, 1) |
| Eğitim Araştırma Hastanesi | Hastane | (11, 1) |

| Yol (a) | Yol (b) | Uzunluk (km) | Kuş uçuşu (km) |
|---|---|---|---|
| İstasyon A | Merkez | 3 | 2,24 |
| İstasyon A | Göl Kıyısı | 4 | 2,83 |
| İstasyon A | Cumhuriyet | 4 | 3,16 |
| İstasyon B | Yenikent | 3 | 2,24 |
| İstasyon B | Liman | 4 | 3,61 |
| Merkez | Cumhuriyet | 5 | 3,61 |
| Merkez | Devlet Hastanesi | 4 | 3,16 |
| Merkez | Yenikent | 5 | 4,24 |
| Merkez | Sanayi | 6 | 4,47 |
| Merkez | Şehir Hastanesi | 6 | 4,47 |
| Cumhuriyet | Devlet Hastanesi | 3 | 2,24 |
| Yenikent | Üniversite | 4 | 2,83 |
| Sanayi | Liman | 5 | 4,24 |
| Sanayi | Şehir Hastanesi | 3 | 2,83 |
| Sanayi | Eğitim Araştırma Hastanesi | 3 | 2,83 |
| Göl Kıyısı | Şehir Hastanesi | 8 | 6,08 |
| Üniversite | Devlet Hastanesi | 4 | 2,83 |
| Liman | Eğitim Araştırma Hastanesi | 6 | 5,10 |
| Şehir Hastanesi | Eğitim Araştırma Hastanesi | 5 | 4,00 |

Tablodaki her yolun uzunluğu, iki ucu arasındaki kuş uçuşu mesafeden büyüktür.

| Arama problemi bileşeni | Bu projede |
|---|---|
| Durum | Ambulansın bulunduğu düğüm |
| Başlangıç durumu | Ambulans istasyonu (ya da vaka konumu) |
| Eylemler | Komşu bir düğüme gitmek: `komsular(ad)` |
| Hedef testi | Ambulans vaka konumuna ya da hedef hastaneye ulaştı mı? |
| Yol maliyeti | Geçilen yolların km toplamı |
| Sezgisel h(n) | Düğümden hedefe kuş uçuşu mesafe: `kus_ucusu(a, b)` |

## 2.2 Kuş uçuşu mesafe neden kabul edilebilir?

İki düğüm arasındaki kuş uçuşu mesafe √((x₂−x₁)² + (y₂−y₁)²) formülüyle hesaplanır. `kenar_ekle` fonksiyonu, kuş uçuşu mesafeden kısa bir yol eklenmesine izin vermez. Bu yüzden h_SLD gerçek kalan yolu hiçbir zaman aşmaz; yani kabul edilebilirdir ve A* her zaman en kısa rotayı bulur.

Kuş uçuşu mesafe üçgen eşitsizliğini de sağlar, yani h_SLD tutarlıdır (consistent). Bu sayede A* bir düğümü CLOSED listesine aldıktan sonra ona daha ucuz bir yoldan ulaşmaz ve o düğümü yeniden açması gerekmez. Haritadaki 12 × 12 = 144 başlangıç–hedef çiftinin hepsinde A*'ın bulduğu yol maliyeti UCS'nin bulduğuyla aynı çıkmıştır.

Komşular alfabetik sırayla döndürülür. Böylece algoritmalar, hocanın arama ağaçlarındaki gibi düğümleri soldan sağa aynı sırayla açar ve sonuçlar her çalıştırmada aynı çıkar.
