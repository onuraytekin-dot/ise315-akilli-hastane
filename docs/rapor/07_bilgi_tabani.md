# Modül 4: Bilgi Tabanı

Dosya: `src/kural/bilgi_tabani.py`

Kural tabanlı sistem iki parçadan oluşur: **bilgi tabanı** (olgular ve kurallar) ve **çıkarım motoru** (Deniz'in bölümü). Bu bölüm bilgi tabanını anlatır.

## 7.1 Olgular (Facts)

Olgu, hasta hakkında bilinen bir gerçektir. Olgular bir sözlükte tutulur. İsterde geçen yaş, tansiyon, ateş, göğüs ağrısı ve tahlil sonuçlarının hepsi kullanılmıştır:

| Olgu | Değer türü |
|---|---|
| `yas` | Tam sayı |
| `tansiyon` | dusuk / normal / yuksek |
| `ates` | Derece (ondalıklı) |
| `gogus_agrisi` | baski / batici / yok |
| `nefes_darligi` | var / yok |
| `troponin` (tahlil) | pozitif / negatif |
| `lokosit` (tahlil) | bin/µL (sayı) |

Raporda ve açıklamalarda olgular **yüklem mantığı** biçiminde yazılır: `tansiyon(hasta, yuksek)`. Bu, "hastanın tansiyonu yüksektir" önermesidir.

## 7.2 Kurallar

Her kural bir **IF-THEN** kuralıdır. IF kısmındaki her koşul **nesne-işlem-değer** üçlüsüdür, örneğin `('yas', '>', 50)`. Koşullar VE ile bağlıdır. THEN kısmı yeni bir olgudur.

Her kuralın bir **önceliği** vardır; aynı anda birden fazla kural çalışabildiğinde hangisinin önce çalışacağına çıkarım motoru bu önceliğe göre karar verir. Her kuralın ayrıca bir **açıklama cümlesi** vardır; açıklama mekanizması bu cümleyi kullanır.

Öncelikler kuralların katına göre verilmiştir. Sevk kuralları (K7, K8) en düşük önceliği (3) alır, çünkü hasta ancak durumu anlaşıldıktan sonra bir bölüme yönlendirilir. Risk faktörü kuralı (K1, 4) belirti kurallarından (K2, K3, 5) düşüktür, çünkü yaş ve tansiyon arka planda duran bir durumu, belirtiler ise hastada şu anda olan bir şeyi gösterir. Ön tanı kuralları (K4, K6) daha fazla bilgiyi birleştirdiği için 6 önceliğe sahiptir. K5 ise troponin gibi nesnel bir tahlile dayandığı için en yüksek önceliği (8) alır.

| Kural | IF | THEN | Öncelik |
|---|---|---|---|
| K1 | yaş > 50 VE tansiyon = yüksek | kalp_krizi_riski = var | 4 |
| K2 | göğüs ağrısı = baskı VE nefes darlığı = var | kardiyak_belirti = var | 5 |
| K3 | ateş ≥ 38.0 VE lökosit > 12 | enfeksiyon_bulgusu = var | 5 |
| K4 | kalp_krizi_riski = var VE kardiyak_belirti = var | ön tanı = kalp krizi şüphesi | 6 |
| K5 | kardiyak_belirti = var VE troponin = pozitif | ön tanı = akut koroner sendrom şüphesi | 8 |
| K6 | enfeksiyon_bulgusu = var | ön tanı = enfeksiyon | 6 |
| K7 | kardiyak_belirti = var | sevk = acil kardiyoloji | 3 |
| K8 | enfeksiyon_bulgusu = var | sevk = dahiliye | 3 |

## 7.3 Kural Tabanının Yapısı

- **Zincirleme:** K4, K5, K6, K7 ve K8'in koşullarından en az biri hastadan ölçülen bir olgu değil, başka bir kuralın ürettiği olgudur. Örneğin K2 `kardiyak_belirti` olgusunu üretir, K5 de bu olguyu kullanır. İleri zincirleme bu sayede görünür olur.
- **Çakışma:** Bölüm 8'deki örnek hastada (yaş 62, tansiyon yüksek, göğüste baskı, nefes darlığı var, troponin pozitif) ilk turda K1 ve K2 aynı anda tetiklenir; K2'nin önceliği daha yüksek olduğu için (5 > 4) önce K2 ateşlenir. İkinci turda K1, K5 ve K7 birlikte tetiklenir ve önceliği en yüksek olan K5 (8) seçilir. K4 ve K5 aynı olguyu (ön tanı) ürettiği için K5 ön tanıyı koyduktan sonra K4 artık ateşlenmez; troponin negatifse K5 hiç tetiklenmez ve ön tanıyı K4 koyar. Benzer biçimde K6 ile K8 aynı anda tetiklenebilir ve önceliği yüksek olan K6 seçilir.

## 7.4 Eşiklerin Kaynağı

- **Yaş > 50, tansiyon yüksek, göğüs ağrısı baskı şeklinde, nefes darlığı (K1, K2):** Ders notlarındaki uzman sistem örneğinden (Hafta 7) alınmıştır.
- **Ateş ≥ 38 °C ve lökosit > 12 bin/µL (K3):** Sistemik inflamatuvar yanıt sendromu (SIRS) tanısında kullanılan SIRS ölçütlerindeki sınır değerlerdir (ateş 38 °C, lökosit 12.000/µL).
- **Troponin (K5):** Kalp kası hasar gördüğünde kana karışan bir proteindir; akut koroner sendrom tanısında temel tahlil olarak kullanılır.
- **Sevk bölümleri (K7, K8):** Kalple ilgili durumlar acil kardiyolojiye, enfeksiyon durumları iç hastalıklarına (dahiliye) yönlendirilir.
