> Taslak: Şebnem okuyup kendi cümleleriyle düzenleyecek.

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

- **Zincirleme:** K4, K5, K6, K7 ve K8'in koşulları hastadan ölçülen olgular değil, başka kuralların ürettiği olgulardır. Örneğin K2 `kardiyak_belirti` olgusunu üretir, K5 de bu olguyu kullanır. İleri zincirleme bu sayede görünür olur.
- **Çakışma:** K4 ve K5 aynı olguyu (ön tanı) üretir ve aynı anda tetiklenebilir. Troponin pozitifse daha yüksek öncelikli K5 seçilir ve ön tanı "akut koroner sendrom şüphesi" olur; troponin negatifse yalnızca K4 tetiklenir. Benzer biçimde K6 ile K8 aynı anda tetiklenebilir.
