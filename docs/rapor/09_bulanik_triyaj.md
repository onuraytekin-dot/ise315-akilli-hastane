# Modül 5: Bulanık Triyaj

Dosyalar: `src/bulanik/uyelik.py`, `src/bulanik/mamdani.py`

Hastanede acil servise gelen hastaların değerlerini kesin sınırlarla ayırmak çoğu zaman doğru sonuç vermez. Örneğin vücut sıcaklığı 37.9°C olan bir hastaya "normal", 38.0°C olana ise doğrudan "ateşli" demek gerçekçi değildir. Bulanık mantık bu sorunu çözmek için kullanılır; bir ölçüm 0 ile 1 arasında derecelerle birden fazla kümeye aynı anda ait olabilir. Örneğin 38.5°C hem 0.50 derecesiyle "hafif ateş" hem de 0.125 derecesiyle "yüksek ateş" kümesine dahildir. Burada üyelik derecesi olasılık demek değildir; bir ölçümün o kümeye ne kadar uyduğunu gösterir ve üyeliklerin toplamının 1 olması gerekmez.

Projenin bu bölümünde hastanın vücut sıcaklığı, nabzı ve ağrı seviyesinden 0–100 arasında bir aciliyet katsayısı hesaplayan bulanık denetleyiciyi yazdık. Sistem üç aşamada çalışır:

**Bulanıklaştırma → Bulanık Kural Tabanı ve Çıkarım → Durulaştırma**

## 9.1 Bulanıklaştırma ve Üçgen Üyelik Fonksiyonları

Bulanıklaştırma kısmı `src/bulanik/uyelik.py` dosyasında yer alır. Her küme üçgen üyelik fonksiyonu ile tanımlanmıştır: `x1` sol uç, `xt` tepe noktası (üyeliğin 1 olduğu yer), `x2` sağ uçtur. `ucgen(x, x1, xt, x2)` fonksiyonunda ders slaytındaki formül kullanılmıştır:

μ(x) = max{ min[ (x − x1) / (xt − x1), (x2 − x) / (x2 − xt) ], 0 }

Aralığın en solundaki veya en sağındaki kümelerde tepe noktası uç noktayla çakışır (`x1 = xt` ya da `xt = x2`). Bu durumlarda sıfıra bölme hatası olmaması için ilgili kenarın değeri 1.0 kabul edilir. Böylece tanım aralığının dışına taşan uç değerlerde de (örneğin 34°C sıcaklık veya 190 nabız) sistem hata vermeden çalışır.

Giriş değişkenleri `DEGISKENLER`, çıkış değişkeni ise `CIKIS` sözlüğünde tutulur:

| Değişken | Aralık | Kümeler (x1, xt, x2) |
|---|---|---|
| Vücut sıcaklığı (°C) | 35–42 | normal (35, 35, 38), hafif_ates (37, 38, 39), yuksek_ates (38, 42, 42) |
| Nabız (atım/dk) | 40–180 | dusuk (40, 40, 65), normal (50, 75, 100), tasikardi (90, 180, 180) |
| Ağrı seviyesi (0–10) | 0–10 | hafif (0, 0, 4), orta (2, 5, 8), siddetli (6, 10, 10) |
| **Çıkış: aciliyet** | 0–100 | dusuk (0, 0, 50), orta (25, 50, 75), yuksek (50, 100, 100) |

Komşu kümelerin aralıkları üst üste binecek şekilde seçilmiştir. Bu sayede tanım aralığında hiçbir kümeye ait olmayan boş bir bölge kalmaz. `bulaniklastir(degisken, x)` fonksiyonu verilen bir ölçüm için o değişkenin bütün kümelerindeki üyelik derecelerini hesaplayıp sözlük olarak döndürür.

## 9.2 Bulanık Kural Tabanı ve Mamdani Çıkarımı

Kurallar ve çıkarım adımları `src/bulanik/mamdani.py` dosyasında bulunur. `KURALLAR` listesinde 12 tane kural tanımlanmıştır. Bir kuralda yazılmayan değişken o kuralın sonucunu etkilemez; örneğin yüksek ateş veya şiddetli ağrı tek başına yüksek aciliyet için yeterlidir.

| No | Koşullar (EĞER) | Sonuç (İSE Aciliyet) |
|---|---|---|
| 1 | sıcaklık = normal VE nabız = normal VE ağrı = hafif | düşük |
| 2 | sıcaklık = hafif_ates VE nabız = normal VE ağrı = hafif | orta |
| 3 | sıcaklık = normal VE nabız = normal VE ağrı = orta | orta |
| 4 | sıcaklık = normal VE nabız = dusuk VE ağrı = hafif | orta |
| 5 | sıcaklık = normal VE nabız = tasikardi VE ağrı = hafif | orta |
| 6 | sıcaklık = hafif_ates VE nabız = normal VE ağrı = orta | orta |
| 7 | sıcaklık = yuksek_ates | yüksek |
| 8 | ağrı = siddetli | yüksek |
| 9 | sıcaklık = hafif_ates VE nabız = tasikardi | yüksek |
| 10 | sıcaklık = hafif_ates VE nabız = dusuk | yüksek |
| 11 | nabız = tasikardi VE ağrı = orta | yüksek |
| 12 | nabız = dusuk VE ağrı = orta | yüksek |

3 sıcaklık × 3 nabız × 3 ağrı olmak üzere toplam 27 farklı durumun tamamı bu 12 kuraldan en az birini tetiklemektedir. Dolayısıyla hiçbir hasta için kural dışı kalma durumu oluşmaz.

Çıkarım için standart **Mamdani min-max** yöntemi kullanılmıştır:

1. **Kural gücü (`kural_gucleri` – min):** Kurallardaki koşullar VE ile bağlı olduğu için her kuralın gücü, koşullarındaki üyelik derecelerinin en küçüğü alınarak bulunur.
2. **Kesme (`birlesik_uyelik` – min):** Ateşlenen her kuralın çıkış üçgeni, o kuralın gücü seviyesinden kesilir: `min(güç, μ_çıkış(z))`. Gücü 0 olan kurallar sonuca katkı yapmaz.
3. **Birleştirme (`birlesik_uyelik` – max):** Kesilen çıkış kümeleri, her `z` noktası için en büyük değer alınarak tek bir birleşik üyelik fonksiyonuna dönüştürülür.

## 9.3 Durulaştırma: Ağırlık Merkezi (Centroid)

Çıkarım sonunda elde edilen birleşik bulanık kümenin tek bir sayıya çevrilmesi gerekir. `centroid(gucler)` fonksiyonu bunun için ağırlık merkezi yöntemini uygular:

z* = Σ μ(z) · z / Σ μ(z)

Çıkış aralığı (0–100), `ADIM = 0.1` aralıklarla toplam 1001 noktada taranır. Her `z` noktasında `birlesik_uyelik(z, gucler)` çağrılır, pay ve payda biriktirilir. Paydanın 0 olması ihtimaline karşı (hiçbir kural ateşlenmezse) güvenli çıkış olarak `0.0` döndürülür.

Son aşamada `triyaj(sicaklik, nabiz, agri)` fonksiyonu sırasıyla bulanıklaştırma, kural güçleri ve centroid adımlarını çalıştırır; sonucu `TriyajSonucu(aciliyet, uyelikler, kural_gucleri)` yapısında döndürür. Böylece hem arayüz hem de senaryo modülü aciliyet katsayısına ve ara değerlere doğrudan erişebilir.

*(Not: Üçgen üyelik formülü ve blok şema ders slaytlarından alınmıştır. Mamdani min-max çıkarımı ve centroid durulaştırma ders slaytlarında ayrıntılı yer almadığı için ders kitaplarındaki standart yöntemler uygulanmıştır.)*

## 9.4 Adım Adım Örnek Hesap

Örnek hasta: **sıcaklık = 38.5°C, nabız = 120, ağrı = 7**

**1. Bulanıklaştırma:**
- Sıcaklık: `hafif_ates = 0.50`, `yuksek_ates = 0.125` (normal = 0)
- Nabız: `tasikardi = 0.333` (düşük = 0, normal = 0)
- Ağrı: `orta = 0.333`, `siddetli = 0.25` (hafif = 0)

**2. Ateşlenen kurallar (min):**

| Kural | Hesaplama | Güç |
|---|---|---|
| Kural 7: sıcaklık = yuksek_ates → yüksek | 0.125 | 0.125 |
| Kural 8: ağrı = siddetli → yüksek | 0.25 | 0.250 |
| Kural 9: sıcaklık = hafif_ates VE nabız = tasikardi → yüksek | min(0.50, 0.333) | 0.333 |
| Kural 11: nabız = tasikardi VE ağrı = orta → yüksek | min(0.333, 0.333) | 0.333 |

**3. Birleştirme ve durulaştırma:**
Ateşlenen dört kural da "yüksek" çıkış kümesine gider. `max` ile birleştirildiğinde en yüksek kural gücü olan **0.333** geçerli olur ve "yüksek" üçgeni 0.333 seviyesinden kesilir. Bu kesilmiş alanın ağırlık merkezi hesaplandığında sonuç **aciliyet = 78.91** çıkar.

## 9.5 Test ve Değerlendirme

Modül farklı hasta profilleriyle test edilmiştir:

| Sıcaklık (°C) | Nabız (atım/dk) | Ağrı (0–10) | Aciliyet Katsayısı | Yorum |
|---|---|---|---|---|
| 36.6 | 75 | 1 | 19.73 | Düşük aciliyet (tüm bulgular normal) |
| 37.8 | 95 | 4 | 55.10 | Orta aciliyet (sınırda bulgular) |
| 38.5 | 120 | 7 | 78.91 | Yüksek aciliyet (birden fazla bozuk bulgu) |
| 40.5 | 150 | 9 | 82.53 | Yüksek aciliyet (ağır tablo) |

Bulgular ağırlaştıkça aciliyet katsayısı düzenli şekilde artmaktadır. Ayrıca centroid yöntemi bir alanın ağırlık merkezini aldığı için çıktı hiçbir zaman tam 0 veya tam 100 değerine ulaşmaz; tanımlanan üçgenlerle sonuçlar yaklaşık **16.6 ile 83.4** aralığında değişir. Bu, ağırlık merkezi durulaştırmasının bilinen doğal bir özelliğidir. Aralık dışı değerlerle yapılan ek testlerde de sıfıra bölme veya beklenmedik bir hata oluşmadığı doğrulanmıştır.
