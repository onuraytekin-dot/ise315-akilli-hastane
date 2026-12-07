# Modül 2: Bilgili Arama (Greedy, A*) ve Karşılaştırma

Dosyalar: `src/arama/bilgili.py`, `src/arama/karsilastirma.py`

Bilgili arama yöntemleri, her düğüm için hedefe ne kadar uzak olduğunun bir tahminini kullanır. Bu tahmine **sezgisel fonksiyon h(n)** denir.

## 4.1 Sezgisel Fonksiyon: Kuş Uçuşu Mesafe (h_SLD)

h(n), n düğümünden hedefe olan düz çizgi uzaklığıdır:

h(n) = √((x_hedef − x_n)² + (y_hedef − y_n)²)

Hiçbir yol kuş uçuşu mesafeden kısa olamayacağı için h(n) gerçek kalan maliyeti asla aşmaz. Yani h **kabul edilebilirdir (admissible).**

## 4.2 Açgözlü En İyi Öncelikli Arama (Greedy)

Öncelik: **f(n) = h(n).** Her adımda hedefe kuş uçuşu en yakın görünen düğüm açılır. Şimdiye kadar ne kadar yol gidildiğine bakılmaz. Bu yüzden Greedy hızlıdır, az düğüm açar ama **en kısa yolu garanti etmez.**

## 4.3 A* Algoritması

Öncelik: **f(n) = g(n) + h(n)**

- g(n): Başlangıçtan n'ye kadar gidilen gerçek yol (km)
- h(n): n'den hedefe tahmini kalan yol (kuş uçuşu)
- f(n): n üzerinden geçen yolun tahmini toplam uzunluğu

h kabul edilebilir olduğu için **A* en kısa yolu bulur.** h aramayı hedefe yönelttiği için A* genellikle UCS'den daha az düğüm açar.

**Yol silme:** A* bir düğüme daha ucuz bir yoldan ulaşırsa düğümün g değerini ve atasını günceller, düğümü kuyruğa yeniden ekler. Daha pahalı olan yol atılır.

Greedy ve A* aynı kodla çalışır; tek fark önceliğe g(n)'nin eklenip eklenmemesidir. İkisi de ortak öncelik kuyruğunu (`src/ortak/oncelik_kuyrugu.py`) kullanır ve hedef testini düğüm kuyruktan çıkarken yapar.

Göl Kıyısı → İstasyon B için A*'ın adımları (f değerleri km):

| Adım | Açılan düğüm | OPEN listesi (f, düğüm) |
|---|---|---|
| 1 | Göl Kıyısı | (12.6, İstasyon A), (16.5, Şehir Hst.) |
| 2 | İstasyon A | (13.4, Merkez), (16.2, Cumhuriyet), (16.5, Şehir Hst.) |
| 3 | Merkez | (14.2, Yenikent), (16.2, Cumhuriyet), (16.5, Şehir Hst.), (17.1, Devlet Hst.), (19.1, Sanayi) |
| 4 | Yenikent | (15.0, İstasyon B), (16.2, Cumhuriyet), ... |
| 5 | İstasyon B | Hedef açıldı, arama biter |

## 4.4 Beş Yöntemin Karşılaştırması

İster her yöntem için toplam yol maliyeti, işlem süresi ve genişletilen düğüm sayısının karşılaştırmalı olarak raporlanmasını istemektedir. `karsilastirma.py` beş algoritmayı aynı başlangıç ve hedefte çalıştırıp bu tabloyu üretir.

**Göl Kıyısı → İstasyon B:**

| Yöntem | Maliyet (km) | Genişletilen düğüm | Süre (ms) | En kısa yol mu? |
|---|---|---|---|---|
| BFS | 15 | 12 | 0.030 | Evet (bu örnekte) |
| DFS | 22 | 7 | 0.012 | Hayır |
| UCS | 15 | 11 | 0.057 | Evet |
| Greedy | 20 | 5 | 0.028 | Hayır |
| A* | 15 | 5 | 0.025 | Evet |

**İstasyon A → Eğitim Araştırma Hastanesi:**

| Yöntem | Maliyet (km) | Genişletilen düğüm | Süre (ms) | En kısa yol mu? |
|---|---|---|---|---|
| BFS | 17 | 10 | 0.016 | Hayır |
| DFS | 28 | 8 | 0.010 | Hayır |
| UCS | 12 | 11 | 0.078 | Evet |
| Greedy | 12 | 4 | 0.021 | Evet (bu örnekte) |
| A* | 12 | 4 | 0.160 | Evet |

Süreler milisaniyenin kesirleri düzeyindedir ve bilgisayara göre değişir; karşılaştırmada asıl belirleyici ölçüt genişletilen düğüm sayısıdır.

## 4.5 Yorum

- **A*** her iki örnekte de en kısa yolu buldu ve en az düğüm açan yöntemlerden biri oldu. Haritadaki bütün başlangıç-hedef çiftlerinde (132 çift) denendiğinde A* her seferinde UCS ile aynı (en kısa) maliyeti buldu.
- **Greedy** az düğüm açtı ama ilk örnekte 15 km yerine 20 km'lik yol buldu. Şehir Hastanesi hedefe daha yakın göründüğü için o yöne saptı ve oraya giden 8 km'lik yolu hesaba katmadı. Bütün çiftlerde denendiğinde 11 çiftte en kısa yolu kaçırdı.
- **UCS** her zaman en kısa yolu buldu ama hedefin yönünü bilmediği için iki örnekte de A*'dan daha fazla düğüm açtı (11'e karşı 5 ve 4). 132 çiftin 119'unda A* UCS'den daha az, 13'ünde eşit sayıda düğüm açtı.
- **BFS** en az kenarlı yolu bulduğu için ikinci örnekte en kısa yolu kaçırdı.
- **DFS** en uzun yolları buldu.
