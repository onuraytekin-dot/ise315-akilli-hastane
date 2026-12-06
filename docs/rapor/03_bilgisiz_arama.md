> Taslak: Burhan okuyup kendi cümleleriyle düzenleyecek.

# Modül 2: Bilgisiz Arama (BFS, DFS, UCS)

Dosyalar: `src/ortak/oncelik_kuyrugu.py`, `src/arama/bilgisiz.py`

Bilgisiz arama yöntemleri hedefin nerede olduğu hakkında hiçbir bilgi kullanmaz. Hangi düğümün önce açılacağına yalnızca OPEN listesinin yapısı karar verir. Üç yöntemin de çalışırken OPEN ve CLOSED listeleri tutulur ve her adımda kaydedilir; arayüzde adım adım gösterilir.

- **OPEN listesi:** Bulunmuş ama henüz açılmamış (genişletilmemiş) düğümler.
- **CLOSED listesi:** Açılmış düğümler. Bir düğüm tekrar açılmaz.

## 3.1 Öncelik Kuyruğu

UCS, Greedy ve A* için OPEN listesi öncelik kuyruğudur. İsterler veri yapılarının sıfırdan yazılmasını istediği için Python'un hazır `heapq` modülü kullanılmamış, **ikili yığın (binary heap)** sıfırdan yazılmıştır.

- Yığın bir liste üzerinde tutulur. `i` indeksindeki düğümün atası `(i − 1) // 2`, çocukları `2i + 1` ve `2i + 2` indekslerindedir.
- **Ekleme (`ekle`):** Öğe listenin sonuna konur, atasından küçük olduğu sürece atasıyla yer değiştirerek yukarı taşınır.
- **Çıkarma (`cikar`):** En küçük öğe köktedir (indeks 0). Kök alınır, son öğe köke konur ve küçük çocuğundan büyük olduğu sürece aşağı taşınır.
- Öncelikleri eşit öğeler eklenme sırasıyla çıkar; bunun için her öğeye bir sıra numarası verilir.

Ekleme ve çıkarma O(log n) sürede çalışır.

## 3.2 Genişlik Öncelikli Arama (BFS)

OPEN listesi **kuyruktur (ilk giren ilk çıkar, FIFO).** Önce başlangıca 1 adım uzaklıktaki düğümler, sonra 2 adım uzaklıktakiler açılır. BFS **en az kenarlı** yolu bulur; ama yolların km'si farklı olduğu için bu yol en kısa yol olmayabilir.

## 3.3 Derinlik Öncelikli Arama (DFS)

OPEN listesi **yığındır (son giren ilk çıkar, LIFO).** Arama bir dalda gidebildiği kadar derine iner, çıkmaza girince geri döner. Az bellek kullanır ama bulduğu yol çoğu zaman uzundur; DFS optimal değildir.

## 3.4 Eşit Maliyetli Arama (UCS)

OPEN listesi **öncelik kuyruğudur;** öncelik, başlangıçtan o düğüme kadar olan toplam yol maliyetidir, g(n). Her adımda en ucuz düğüm açılır.

- **Hedef testi düğüm kuyruktan çıkarken yapılır,** kuyruğa girerken değil. Kuyruğa ilk giren yol en ucuz yol olmayabilir; düğüm kuyruktan çıktığında ise ona giden en ucuz yol kesinleşmiştir.
- Bir düğüme daha ucuz bir yol bulunursa maliyeti güncellenir ve kuyruğa yeniden eklenir. Pahalı olan eski kayıt kuyruktan çıktığında, düğüm zaten CLOSED'da olduğu için atlanır.

UCS her zaman en kısa (en az km) yolu bulur.

## 3.5 Sonuçlar

Göl Kıyısı → İstasyon B araması (kodun gerçek çıktısı):

| Yöntem | Bulunan yol | Maliyet (km) | Genişletilen düğüm |
|---|---|---|---|
| BFS | Göl Kıyısı → İstasyon A → Merkez → Yenikent → İstasyon B | 15 | 12 |
| DFS | Göl Kıyısı → İstasyon A → Cumhuriyet → Devlet Hst. → Üniversite → Yenikent → İstasyon B | 22 | 7 |
| UCS | Göl Kıyısı → İstasyon A → Merkez → Yenikent → İstasyon B | 15 | 11 |

İstasyon A → Eğitim Araştırma Hastanesi aramasında BFS en az kenarlı yolu (17 km) bulurken UCS en kısa yolu (12 km) bulmuştur. Bu örnek BFS'nin neden km bakımından optimal olmadığını gösterir.
