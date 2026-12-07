# Modül 3: Kritik Kaynak Dağıtımı ve Minimax

Bu bölümde `src/oyun/kaynak_oyunu.py` ve `src/oyun/minimax.py` dosyalarını ele aldık.

## 5.1 Problemin Oyun Olarak Tanımı

Bir hastanede boş yoğun bakım yatağı, ameliyathane ve cerrahi ekip sayısı sınırlı. Acil hastalarla planlı ameliyat bekleyen hastalar aynı kaynaklara ihtiyaç duyduğunda, bir tarafa yapılan atama diğer tarafın seçeneklerini azaltıyor. Bu durumu iki oyunculu bir oyun olarak modelledik.

- **MAX (Acil Triyaj Masası)** acil hastalar için kaynak alır. Bu hastaların öncelik puanı, bulanık triyajın hesapladığı aciliyet katsayısıdır.
- **MIN (Planlı Operasyon Yönetimi)** planlı ameliyat bekleyen hastalar için kaynak alır. Bu hastaların puanı, planlama önceliğini gösterir.

| Oyun bileşeni | Bu projede |
|---|---|
| Başlangıç durumu | Boş kaynak adetleri ve iki tarafın bekleyen hasta puanları tutulur. Puanlar sıfırdan başlar ve ilk hamleyi MAX yapar. |
| Operatörler (hamleler) | Sırası gelen taraf kendi listesindeki bir hastaya boş kaynak verir veya pas geçer. Her iki durumda da sıra diğer tarafa geçer. |
| Sonlanma testi | Bütün kaynaklar kullanıldığında veya iki tarafın da bekleyen hastası kalmadığında oyun biter. |
| Fayda fonksiyonu | Oyunun sonundaki değer, MAX'ın topladığı puandan MIN'in topladığı puan çıkarılarak bulunur. |

`uygula` bir atama yapıldığında ilgili kaynak adedini bir azaltır, hastayı bekleme listesinden çıkarır ve puanını hamleyi yapan tarafa ekler. Modelde her hasta bir kaynak kullanır ve her boş kaynak türü seçilebilir. Oyunu sıfır toplamlı yapan şey, iki tarafın aynı puan farkına karşıt yönden bakmasıdır. Örneğin MAX için sonuç +20 ise MIN açısından −20'dir. Bu yüzden MAX farkı büyütmeye, MIN küçültmeye çalışır.

## 5.2 Minimax

Minimax ile her hamleyi, karşı tarafın verebileceği cevapları da hesaba katarak değerlendirdik. Algoritma, geçerli hamlelerden birini uygular ve oluşan durum için derinliği bir azaltarak kendini tekrar çağırır. Her hamle yeni bir durum oluşturduğu için bir seçenekte yapılan atama, aynı noktadan denenen diğer seçenekleri etkilemez.

Arama derinlik öncelikli ilerler. Bir dalda önce oyunun bitip bitmediğine bakılır. Oyun bittiyse `fayda` ile kesin puan farkı hesaplanır. Oyun sürüyorsa ve derinlik sınırına gelindiyse `degerlendir` o durum için bir tahmin verir. Dalın sonunda bulunan değerler yukarı taşınırken MAX kendi sırasındaki seçeneklerin en büyük değerini, MIN ise en küçük değerini seçer. Aynı değeri veren birden fazla hamle varsa ilk incelenen hamle seçilir.

Her boş kaynak türü, sıradaki tarafın her hastasıyla eşleştirildiği için seçenek sayısı hızla artar. İki tarafın da art arda pas geçmesi oyunu uzatabilir. Bu yüzden aramayı bir derinlikle sınırladık. Kök dahil incelenen her durumu ziyaret edilen düğüm sayısına ekledik. Fayda veya statik değerlendirme ile değer verilen durumları da yaprak olarak saydık. Minimax, oyun değeri ve seçilen hamleyle birlikte bu iki sayacı da döndürür. Sayaçları Alfa-Beta karşılaştırmasında kullandık.

## 5.3 Örnek

Örnek senaryoda bir yoğun bakım yatağı, bir ameliyathane ve bir cerrahi ekip boştu. Acil hasta listesinde sırasıyla 60, 45 ve 70, planlı hasta listesinde ise 70, 50 ve 35 puanlık hastalar vardı.

Minimax, denediğimiz dört derinlikte de **60** değerini verdi. Derinlik 3'te MAX'ın 60 veya 70 puanlık hastasına yoğun bakım yatağını vermesi aynı oyun değerine ulaştı. Kod, listede önce denediği 60 puanlık hastayı seçti. Sonraki hamlelerde MIN 70 puanlık planlı hastasına, MAX da 70 puanlık acil hastasına kaynak verdi. Böylece üç kaynak da kullanıldı ve oyun `(60 + 70) − 70 = 60` puan farkıyla bitti.

| Derinlik | Ziyaret edilen düğüm | Değerlendirilen yaprak |
|---|---|---|
| 2 | 84 | 73 |
| 3 | 364 | 280 |
| 4 | 1013 | 757 |
| 5 | 2103 | 1522 |

Derinliği 2'den 5'e çıkardığımızda sonuç 60 olarak kaldı. İncelenen düğüm sayısı ise 84'ten 2103'e çıktı. Sonraki bölümde Alfa-Beta budamanın aynı örnekte kaç düğümü ve yaprağı incelemeden aynı değeri bulabildiğini karşılaştırdık.
