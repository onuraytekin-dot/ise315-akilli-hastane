# Modül 3: Statik Değerlendirme ve Alfa-Beta Budama

Bu bölümde `src/oyun/statik_degerlendirme.py` ve `src/oyun/alfabeta.py` dosyalarını ele aldık.

## 6.1 Statik Değerlendirme Fonksiyonu

Oyun ağacı derinlikle çok hızlı büyüdüğü için Minimax aramayı belli bir derinlikte durduruyor. O derinlikte oyun bitmediyse durumun değerini `degerlendir(durum)` ile tahmin ediyoruz. MAX için iyi durumlar büyük, MIN için iyi durumlar küçük değer alır.

Fikri derste Tic-Tac-Toe için gördüğümüz e(p) fonksiyonundan aldık: MAX'ın potansiyelinden MIN'in potansiyeli çıkarılır.

e(durum) = (MAX puanı − MIN puanı) + (MAX'ın kalan kaynaklardan tahmini kazancı) − (MIN'in kalan kaynaklardan tahmini kazancı)

Fonksiyon dört adımda çalışıyor:

1. **Şu anki fark:** `skor = durum.max_puan - durum.min_puan`. Bu, `fayda` ile aynı hesap. Böylece oyunu biten bir dalın değeriyle derinlikte kesilen bir dalın tahmini karşılaştırılabiliyor.
2. **Sıralama:** İki tarafın bekleyen hastaları `sorted` ile puanı büyükten küçüğe diziliyor.
3. **Dağıtım:** Kalan kaynaklar (`sum(durum.kaynaklar)`) sırası gelen taraftan başlayarak tek tek dağıtılıyor. Sırası gelen, en yüksek puanlı hastasını alır. Hastası kalmayan taraf pas geçer.
4. **Durma:** Kaynak bitince ya da iki tarafın da hastası kalmayınca `while` döngüsü bitiyor ve `skor` döndürülüyor.

**Örnek:** Bir önceki bölümdeki senaryonun başlangıç durumunda 3 boş kaynak var. Acil: 60, 45, 70. Planlı: 70, 50, 35. Sıra MAX'ta. Fonksiyonu bu durumda çalıştırdığımızda dağıtım şöyle oluyor:

| Sıra | Ne olur | Puan farkı | Kalan kaynak |
|---|---|---|---|
| MAX | 70 puanlık hastayı alır | 70 | 2 |
| MIN | 70 puanlık hastayı alır | 0 | 1 |
| MAX | 60 puanlık hastayı alır | 60 | 0 |

Sonuç 60, yani Minimax'ın her derinlikte bulduğu değer. Bir önceki bölümde Minimax ilk hamlede 60 puanlık hastayı seçmişti, burada ise önce 70 puanlık hasta alınıyor. Bu bir çelişki değil: iki hamle de aynı sonuca, 60'a götürüyor ve Minimax eşit değerli hamlelerden ilk denediğini seçiyor.

Bu oyunda sırası gelen tarafın en yüksek puanlı hastasına kaynak vermesi her zaman en iyi hamlelerden biri olduğu için tahmin oyunun gerçek değerine eşit çıkıyor. Bunu rastgele 400 durumda, tahmin kullanmadan oyunu sonuna kadar açan Minimax ile karşılaştırdık ve hepsinde aynı değeri bulduk. Kurallar değişirse (örneğin bazı hastalar sadece ameliyathaneye girebilirse) tahmin bu kadar isabetli olmaz.

Pas kuralı önemli: MAX'ın tek hastası (90), MIN'in üç hastası (40, 30, 20) ve 3 kaynak varsa MAX ikinci sırasında pas geçer ve son kaynağı MIN alır. Sonuç 90 − 70 = 20 olur. Kaynakları baştan yarı yarıya bölseydik sonucu yanlış olarak 50 bulurduk.

## 6.2 Alfa-Beta Budama

`alfa_beta(durum, derinlik)` fonksiyonunu Minimax'ın üzerine kurduk. Aynı ağacı aynı hamle sırasıyla geziyor ve yapraklarda yine `fayda` ile `degerlendir` kullanıyor. Farkı, iki değer taşıması:

- **α:** MAX'ın o yol üzerinde garantilediği en yüksek değer. Başta −∞.
- **β:** MIN'in o yol üzerinde garantilediği en düşük değer. Başta +∞.

Her düğümde şu sırayla çalışıyor:

1. **Yaprak mı?** Oyun bittiyse (`bitti_mi`) `fayda`, derinlik bittiyse `degerlendir` döndürülüyor.
2. **Çocukları dene:** `hamleler(dugum)` listesindeki her hamle uygulanıyor ve fonksiyon kendini çağırıyor. Çocuğa o anki α ve β gönderiliyor.
3. **Güncelle:** MAX düğümünde `alfa = max(alfa, en_iyi_deger)`, MIN düğümünde `beta = min(beta, en_iyi_deger)`.
4. **Buda:** `if alfa >= beta:` ise kalan çocuklar budanan dal olarak sayılıyor ve `break` ile döngüden çıkılıyor.

Budanan dallar sonucu değiştiremez, çünkü üstteki oyuncunun başka bir yolda en az bu kadar iyi bir garantisi var ve bu düğümü seçmeyecek. Bu yüzden Alfa-Beta, Minimax ile aynı değeri buluyor. Hamleleri aynı sırada denediği ve eşitlikte ilk hamleyi seçtiği için aynı hamleyi de buluyor. Fonksiyon Minimax'ın saydığı düğüm ve yaprak sayılarına ek olarak budanan dal sayısını da döndürüyor.

**Örnek:** 1 yoğun bakım yatağı, acil hastalar 50 ve 20, planlı hasta 40, derinlik 2.

| Adım | Nerede | Ne olur | α | β |
|---|---|---|---|---|
| 1 | Kök (MAX) | Başlangıç | −∞ | +∞ |
| 2 | 1. hamle | Yatak 50'ye verildi, oyun bitti, değer 50 | 50 | +∞ |
| 3 | 2. hamle | Yatak 20'ye verildi, değer 20, daha iyi değil | 50 | +∞ |
| 4 | 3. hamle (MIN) | MAX pas geçti, sıra MIN'de | 50 | +∞ |
| 5 | MIN'in 1. hamlesi | MIN yatağı 40'a verdi, değer −40 | 50 | −40 |
| 6 | MIN düğümü | 50 ≥ −40, MIN'in pas hamlesi budandı | 50 | −40 |
| 7 | Kök | MIN dalından −40 geldi, 50'den kötü. Sonuç 50: yatağı 50 puanlık hastaya ver | 50 | +∞ |

Minimax 6. adımda durmaz ve MIN'in pas hamlesine de bakar. Bu yüzden bu örnekte Minimax 4 yaprağa, Alfa-Beta 3 yaprağa baktı.

## 6.3 Tasarruf

`tasarruf` fonksiyonu iki algoritmanın sayaçlarını karşılaştırıyor. Tasarruf yüzdesi, hem düğüm hem yaprak için (Minimax'ın sayısı − Alfa-Beta'nın sayısı) / Minimax'ın sayısı × 100 ile bulunuyor. İki algoritma aynı durum ve aynı derinlikle çalıştırıldı. Tabloda MM Minimax'ı, αβ Alfa-Beta'yı gösteriyor.

Bir önceki bölümdeki senaryo (1 yoğun bakım, 1 ameliyathane, 1 ekip; acil 60, 45, 70; planlı 70, 50, 35):

| Derinlik | Değer (MM / αβ) | Düğüm (MM / αβ) | Yaprak (MM / αβ) | Budanan dal | Düğüm tasarrufu | Yaprak tasarrufu |
|---|---|---|---|---|---|---|
| 2 | 60 / 60 | 84 / 27 | 73 / 16 | 57 | %67.9 | %78.1 |
| 3 | 60 / 60 | 364 / 71 | 280 / 44 | 67 | %80.5 | %84.3 |
| 4 | 60 / 60 | 1013 / 95 | 757 / 50 | 101 | %90.6 | %93.4 |
| 5 | 60 / 60 | 2103 / 101 | 1522 / 53 | 103 | %95.2 | %96.5 |

Bu örnekte derinlik arttıkça tasarruf da artıyor. Daha büyük bir senaryoda (2 yoğun bakım, 1 ameliyathane, 1 ekip; acil 90, 60, 45, 20; planlı 75, 50, 35) derinlik 5'te Minimax 11700 düğüme, Alfa-Beta 393 düğüme baktı (%96.6 tasarruf). Derinlik 1'de budama olmuyor, çünkü kökün çocukları doğrudan yaprak ve kökte β = +∞ olduğu için α ≥ β sağlanmıyor.

## 6.4 Hamle Sırasının Etkisi

Derste en iyi hamleler önce denenirse daha çok budama olduğunu gördük. Bunu aynı senaryoda sadece bekleme listelerinin sırasını değiştirerek denedik (derinlik 4, Minimax her durumda 757 yaprak):

| Bekleme listesindeki sıra | αβ yaprak | Yaprak tasarrufu |
|---|---|---|
| En yüksek puanlılar önde (acil 70, 60, 45 / planlı 70, 50, 35) | 43 | %94.3 |
| Senaryodaki sıra (acil 60, 45, 70 / planlı 70, 50, 35) | 50 | %93.4 |
| En düşük puanlılar önde (acil 45, 60, 70 / planlı 35, 50, 70) | 112 | %85.2 |

Üçünde de sonuç 60 çıktı. Sıra sadece hızı etkiliyor. Ana fonksiyonda hamleleri yeniden sıralamadık, çünkü Minimax ile aynı ağaç üzerinde karşılaştırma yapmak istedik.

## 6.5 Test

- Rastgele ürettiğimiz 1500 durumda (0–4 arası derinlik, sıra MAX'ta ya da MIN'de) Alfa-Beta, Minimax ile aynı değeri ve aynı hamleyi buldu. Hiçbir durumda Minimax'tan fazla düğüme bakmadı.
- Oyun bitmişse ya da derinlik 0 ise fonksiyon değeri döndürüyor ve hamle olarak `None` veriyor. Negatif derinlikte hata veriyor. Bu davranışlar Minimax ile aynı.