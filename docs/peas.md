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
| Tam / kısmi gözlemlenebilir | | |
| Deterministik / stokastik | | |
| Epizodik / ardışık | | |
| Statik / dinamik | | |
| Tek / çoklu ajan | | |
