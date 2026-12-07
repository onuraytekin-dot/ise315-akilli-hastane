# Modül 4: Çıkarım Motoru ve Açıklama Mekanizması

Dosya: `src/kural/cikarim_motoru.py`

## 8.1 İleri Zincirleme (Forward Chaining)

Projenin bu bölümünde hastaya ait bilgilerden yola çıkarak yeni sonuçlar elde etmek için ileri zincirleme yöntemini kullandık. İleri zincirleme veri güdümlü bir yöntemdir. Yani elimizde bulunan olgularla başlar ve bilgi tabanındaki kuralları kontrol ederek yeni olgular üretir.

Çıkarım motorunun çalışma sırası şu şekildedir:

1. **Eşleştirme:** `kosul_saglaniyor_mu()` fonksiyonu ile kuralların koşulları kontrol edilir. Bir kuralın çalışabilmesi için bütün koşullarının sağlanması gerekir.
2. **Çakışma çözümü:** Aynı anda birden fazla kuralın koşulları sağlanıyorsa `cakisma_coz()` fonksiyonu ile hangi kuralın önce çalışacağı belirlenir.
3. **Ateşleme:** Seçilen kuralın sonucu yeni bir olgu olarak eklenir. Bu sırada kullanılan olgular, eklenen yeni olgu ve çakışan kurallar kaydedilir.
4. **Sonlandırma:** Çalıştırılabilecek başka kural kalmadığında döngü sona erer.

Başlangıçta verilen hasta bilgilerinin değişmemesi için olgu sözlüğünün bir kopyası alınır ve işlemler bu kopya üzerinde yapılır. Ayrıca motor belirli bir kural sayısına bağlı değildir. Bu nedenle bilgi tabanına yeni kurallar eklendiğinde çıkarım motorunu değiştirmek gerekmez.

Her kuralın ateşlenmesi Modus Ponens mantığına dayanır.

p → q (kural), p (olgu) ⊢ q (yeni olgu)

Örneğin hastada kardiyak belirti varsa ve troponin sonucu pozitifse K5 kuralının koşulları sağlanır. Bunun sonucunda akut koroner sendrom şüphesi yeni bir olgu olarak eklenir.

## 8.2 Çakışma Çözümü

Bazı durumlarda hastanın bilgileri birden fazla kuralın koşullarını aynı anda sağlayabilir. Böyle durumlarda hangi kuralın önce çalışacağını belirlemek için çakışma çözümü kullanılır.

Kural seçiminde şu sıralama uygulanır:

1. Öncelik değeri daha yüksek olan kural seçilir.
2. Öncelik değerleri eşitse koşul sayısı daha fazla olan kural seçilir.
3. Her iki değer de eşitse listedeki ilk kural seçilir.

Örneğin K1 ve K2 aynı anda tetiklendiğinde K1'in öncelik değeri 4, K2'nin ise 5 olduğu için önce K2 çalıştırılır.

Seçilmeyen kurallar tamamen elenmez. Bir sonraki döngüde koşulları hâlâ sağlanıyorsa ve sonuç alanları daha önce eklenmemişse tekrar değerlendirilir.

## 8.3 Açıklama Mekanizması

Çıkarım motorunun sadece bir sonuç vermesi değil, bu sonuca nasıl ulaştığını da göstermesi amaçlanmıştır. Bunun için `acikla()` fonksiyonu kullanılır.

Bu fonksiyon, ileri zincirleme sırasında kaydedilen adımları sırayla okuyarak açıklama cümleleri oluşturur. Her adımda hangi kuralın çalıştığı, hangi olguların kullanıldığı, hangi yeni olgunun eklendiği ve varsa çakışan kurallar gösterilir.

Olguların gösteriminde bilgi tabanındaki `yuklem()` fonksiyonundan yararlanılır. Böylece bilgiler `tansiyon(hasta, yuksek)` biçiminde yazılır. Ayrıca bilgi tabanında bulunan hazır kural açıklamaları da ilgili adımlara eklenir.

Fonksiyon bütün açıklamaları bir liste olarak döndürür.

### Örnek Hasta 1

Yaş: 62, tansiyon: yüksek, ateş: 36.8, göğüs ağrısı: baskı, nefes darlığı: var, troponin: pozitif, lökosit: 8.

Çıkarım adımlarının özeti:

- **Adım 1:** K2 ateşlenir ve kardiyak_belirti(hasta, var) olgusu eklenir. Çakışan kural K1'dir.
- **Adım 2:** K5 ateşlenir ve on_tani(hasta, akut_koroner_sendrom_suphesi) olgusu eklenir. Çakışan kurallar K1 ve K7'dir.
- **Adım 3:** K1 ateşlenir ve kalp_krizi_riski(hasta, var) olgusu eklenir. Çakışan kural K7'dir.
- **Adım 4:** K7 ateşlenir ve sevk(hasta, acil_kardiyoloji) olgusu eklenir.

Kuralların ateşlenme sırası: K2 → K5 → K1 → K7

Hastanın troponin sonucu negatif olsaydı K5 kuralı çalışmayacaktı. Bunun yerine K4 kuralı ateşlenecek ve ön tanı kalp krizi şüphesi olacaktı.

### Örnek Hasta 2

Yaş: 30, ateş: 39.0, lökosit: 15, diğer bulgular normal.

Çıkarım adımlarının özeti:

- **Adım 1:** K3 ateşlenir ve enfeksiyon_bulgusu(hasta, var) olgusu eklenir.
- **Adım 2:** K6 ateşlenir ve on_tani(hasta, enfeksiyon) olgusu eklenir. Çakışan kural K8'dir.
- **Adım 3:** K8 ateşlenir ve sevk(hasta, dahiliye) olgusu eklenir.

Kuralların ateşlenme sırası: K3 → K6 → K8

### Test ve Değerlendirme

Çıkarım motoru bilgi tabanındaki sekiz kuralla test edilmiştir. Kardiyak belirti ve enfeksiyon senaryolarında beklenen çıkarım sıraları elde edilmiştir.

Bunların dışında yaşı 25 ve tansiyonu normal olan bir hasta bilgisiyle de test yapılmıştır. Hiçbir kuralın koşulu sağlanmadığı için yeni olgu eklenmemiş ve açıklama fonksiyonu boş liste döndürmüştür.

Yapılan temel testlerde çıkarım motorunun, çakışma çözümünün ve açıklama mekanizmasının beklenen şekilde çalıştığı görülmüştür. Kullanılan tıbbi kurallar eğitim amaçlıdır.
