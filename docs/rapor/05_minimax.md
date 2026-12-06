> Taslak: Tarık okuyup kendi cümleleriyle düzenleyecek.

# Modül 3: Kritik Kaynak Dağıtımı ve Minimax

Dosyalar: `src/oyun/kaynak_oyunu.py`, `src/oyun/minimax.py`

## 5.1 Problemin Oyun Olarak Tanımı

Hastanede kriz anında boş kaynaklar sınırlıdır: yoğun bakım yatağı, ameliyathane ve cerrahi ekip. Bu kaynakları iki taraf ister:

- **MAX: Acil Triyaj Masası.** Acil hastalar için kaynak ister. Hastanın öncelik puanı, bulanık triyajın verdiği aciliyet katsayısıdır.
- **MIN: Planlı Operasyon Yönetimi.** Planlı ameliyat hastaları için kaynak ister.

Bir tarafın aldığı kaynak diğer tarafa kalmaz. Bu yüzden problem **iki oyunculu sıfır toplamlı bir oyun** olarak modellenmiştir: bir tarafın kazancı diğerinin kaybıdır.

| Oyun bileşeni | Bu projede |
|---|---|
| Başlangıç durumu | Boş kaynak sayıları, iki tarafın bekleyen hastalarının puanları, sıra MAX'ta |
| Operatörler (hamleler) | Sırası gelen taraf boş bir kaynağı bekleyen hastalarından birine verir ya da pas geçer |
| Sonlanma testi | Boş kaynak kalmadıysa ya da iki tarafın da bekleyen hastası yoksa oyun biter |
| Fayda fonksiyonu | MAX'ın topladığı puan − MIN'in topladığı puan |

Hastaya kaynak veren taraf o hastanın puanını kazanır. MAX fayda değerini büyütmeye, MIN küçültmeye çalışır.

## 5.2 Minimax

Minimax oyun ağacını derinlik öncelikli olarak gezer:

- Oyun bittiyse fayda fonksiyonu döndürülür.
- Derinlik sınırına gelindiyse **statik değerlendirme fonksiyonu** döndürülür (Samet'in bölümü).
- MAX düğümünde çocukların **en büyük** değeri, MIN düğümünde **en küçük** değeri yukarı taşınır.

Fonksiyon kendini çocuk durumlar için tekrar çağırır (özyineleme). Sonunda kökteki değer ve MAX için en iyi ilk hamle bulunur. Ayrıca ziyaret edilen düğüm ve değerlendirilen yaprak sayısı sayılır; bu sayılar Alfa-Beta ile karşılaştırmada kullanılır.

Oyun ağacı çok hızlı büyüdüğü için arama **derinlik sınırlıdır.** Her seviyede hamle sayısı (kaynak türü × bekleyen hasta + pas) kadar dal vardır.

## 5.3 Örnek

Başlangıç: 1 yoğun bakım, 1 ameliyathane, 1 cerrahi ekip boş. Acil bekleyenler: 60, 45, 70. Planlı bekleyenler: 70, 50, 35.

Minimax'ın sonucu: **değer = 60.** MAX iki kaynak alır ve en yüksek iki hastasını (70 ve 60) yerleştirir; MIN bir kaynak alır ve 70 puanlı hastasını yerleştirir: (70 + 60) − 70 = 60.

| Derinlik | Ziyaret edilen düğüm | Değerlendirilen yaprak |
|---|---|---|
| 2 | 84 | 73 |
| 3 | 364 | 280 |
| 4 | 1013 | 757 |
| 5 | 2103 | 1522 |

Derinlik arttıkça ziyaret edilen düğüm sayısı hızla artmaktadır. Bu, Alfa-Beta budamaya neden ihtiyaç duyulduğunu gösterir.
