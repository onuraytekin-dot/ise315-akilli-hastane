> Taslak: Mustafa okuyup kendi cümleleriyle düzenleyecek.

# Modül 5: Bulanık Triyaj

Dosyalar: `src/bulanik/uyelik.py`, `src/bulanik/mamdani.py`

Tıbbi ölçümlerin kesin sınırları yoktur. 37.9°C'yi "normal", 38.0°C'yi "ateşli" saymak gerçekçi değildir. Bulanık mantıkta bir değer birden fazla kümeye farklı derecelerde (0 ile 1 arası) ait olabilir. Örneğin 38.5°C hem %50 "hafif ateş" hem de %12.5 "yüksek ateş" kümesindedir.

Bulanık denetleyici üç adımdan oluşur:
**Bulanıklaştırma → Bulanık kural tabanı ve çıkarım → Durulaştırma**

## 9.1 Bulanıklaştırma: Üçgen Üyelik Fonksiyonu

Her küme bir üçgenle tanımlanır: x1 (sol uç), xt (tepe), x2 (sağ uç). Kullanılan formül:

μ(x) = max{ min[ (x − x1) / (xt − x1), (x2 − x) / (x2 − xt) ], 0 }

Aralığın ucundaki kümelerde tepe noktası uçtadır (örneğin x1 = xt). Bu durumda sıfıra bölmemek için o kenar 1 kabul edilir.

| Değişken | Aralık | Kümeler (x1, xt, x2) |
|---|---|---|
| Vücut sıcaklığı (°C) | 35–42 | normal (35, 35, 38), hafif ateş (37, 38, 39), yüksek ateş (38, 42, 42) |
| Nabız (atım/dk) | 40–180 | düşük (40, 40, 65), normal (50, 75, 100), taşikardi (90, 180, 180) |
| Ağrı (0–10) | 0–10 | hafif (0, 0, 4), orta (2, 5, 8), şiddetli (6, 10, 10) |
| **Çıkış: aciliyet** | 0–100 | düşük (0, 0, 50), orta (25, 50, 75), yüksek (50, 100, 100) |

Komşu kümeler üst üste biner; böylece aralıkta hiçbir kümeye ait olmayan boşluk kalmaz.

## 9.2 Bulanık Kural Tabanı ve Mamdani Çıkarımı

12 kural vardır. Örnekler:

- EĞER sıcaklık normal VE nabız normal VE ağrı hafif İSE aciliyet düşük
- EĞER sıcaklık hafif ateş VE nabız normal VE ağrı hafif İSE aciliyet orta
- EĞER sıcaklık yüksek ateş İSE aciliyet yüksek
- EĞER nabız taşikardi VE ağrı orta İSE aciliyet yüksek

Mamdani tipi **min-max** çıkarım:

1. **Kural gücü (min):** Koşullar VE ile bağlı olduğu için kuralın gücü, koşullarındaki üyelik derecelerinin en küçüğüdür.
2. **Kesme (min):** Kuralın çıkış kümesi, kural gücü seviyesinde kesilir: min(güç, μ_çıkış(z)).
3. **Birleştirme (max):** Kesilmiş bütün çıkış kümeleri, her z noktasında en büyüğü alınarak tek bir şekilde birleştirilir.

## 9.3 Durulaştırma: Ağırlık Merkezi (Centroid)

Birleşik şeklin ağırlık merkezi aciliyet katsayısıdır:

z* = Σ μ(z) · z / Σ μ(z)

Çıkış aralığı 0'dan 100'e **0.1 adımla** (1001 nokta) taranır. Adım küçüldükçe sonuç gerçek integrale yaklaşır.

Mamdani çıkarımı ve centroid hocanın slaytlarında ayrıntılı anlatılmadığı için literatürdeki standart tanımları kullanılmıştır. Üçgen üyelik formülü ve blok şema hocanın slaytlarındaki gibidir.

## 9.4 Örnek Hesap

Hasta: sıcaklık 38.5°C, nabız 120, ağrı 7.

**Bulanıklaştırma:**
- Sıcaklık: hafif ateş 0.50, yüksek ateş 0.125
- Nabız: taşikardi 0.333
- Ağrı: orta 0.333, şiddetli 0.25

**Ateşlenen kurallar (min):**

| Kural | Güç |
|---|---|
| sıcaklık yüksek ateş → yüksek | 0.125 |
| ağrı şiddetli → yüksek | 0.25 |
| sıcaklık hafif ateş VE nabız taşikardi → yüksek | min(0.50, 0.333) = 0.333 |
| nabız taşikardi VE ağrı orta → yüksek | min(0.333, 0.333) = 0.333 |

Dört kuralın hepsi "yüksek" çıkış kümesine gider. Birleştirmede (max) "yüksek" kümesi 0.333 seviyesinde kesilmiş olur. Centroid: **aciliyet = 78.9.**

## 9.5 Farklı Hastalar

| Sıcaklık | Nabız | Ağrı | Aciliyet |
|---|---|---|---|
| 36.6 | 75 | 1 | 19.7 |
| 37.8 | 95 | 4 | 55.1 |
| 38.5 | 120 | 7 | 78.9 |
| 40.5 | 150 | 9 | 82.5 |

Bulgular ağırlaştıkça aciliyet katsayısı artmaktadır.
