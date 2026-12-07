# Modül 2: Bilgisiz Arama (BFS, DFS, UCS)

Bu bölümde `src/ortak/oncelik_kuyrugu.py`, `src/arama/sonuc.py` ve `src/arama/bilgisiz.py` dosyalarını ele aldık.

Bilgisiz arama yöntemleri hedefin haritada nerede olduğunu bilmeden çalışır. Sadece başlangıç düğümünden komşulara bakarak ilerlerler; sıradaki düğümün hangisi olacağını OPEN listesinin yapısı belirler. Üç algoritmada da çalışırken OPEN ve CLOSED listelerini tuttu ve her adımı `Adim` olarak kaydetti ki arayüzde adım adım görülebilsin.

- **OPEN listesi:** Bulunmuş ama henüz açılmamış düğümleri tutar.
- **CLOSED listesi:** Daha önce açılmış düğümleri tutar. döngüye girmemek için bir düğüm tekrar açılmaz..

Ortak kurallar olarak hedef kontrolü düğüm OPEN listesine eklenirken değil, genişletilmek üzere seçildiğinde yapılır ve hedef düğüm de genişletilen düğüm sayısına dahil edilir. Çalışma süresi `time.perf_counter()` ile ölçülüp milisaniyeye çevrilir. Hedefe ulaşıldığında `_yolu_olustur()` fonksiyonu `ata` sözlüğünden geriye doğru giderek başlangıçtan hedefe rotayı çıkarır ve sonuç `AramaSonucu` biçiminde döndürülür.

## 3.1 Öncelik Kuyruğu

UCS, Greedy ve A* algoritmalarında OPEN listesi için öncelik kuyruğu gerekiyordu. Veri yapılarını sıfırdan yazmamız istendiği için `heapq` kullanmadı, liste üzerinde kendi **min-heap** sıfırdan yazıldı.

Yığını `self._dizi` listesinde tutuyoruz. `i` indeksindeki elemanın atası `(i - 1) // 2`, sol çocuğu `2i + 1`, sağ çocuğu `2i + 2` indeksinde yer alıyor. Her öğeyi `(oncelik, sira_no, oge)` şeklinde tutuyoruz. `self._sayac` ile verdiğimiz sıra numarası sayesinde önceliği aynı olan öğeler eklenme sırasıyla çıkıyor, ayrıca Python öğelerin kendisini karşılaştırmaya çalışıp hata vermiyor.

- **`ekle`:** Yeni öğeyi listenin sonuna koyuyoruz, sonra `_yukari_tasi()` ile atasından küçük olduğu sürece yukarı taşıyoruz.
- **`cikar`:** En küçük öğe hep kökte (0. indekste) oluyor. Kökü alıp listenin sonundaki öğeyi başa koyuyoruz, sonra `_asagi_tasi()` ile küçük çocuğundan büyük olduğu sürece aşağı indiriyoruz.
- **`ogeler`:** Min-heap listesi kendi içinde tamamen sıralı değil, sadece en küçüğün başta olmasını sağlıyor. OPEN listesini arayüzde düzgün göstermek için `self._dizi`'yi bozmadan sıralı bir kopyasını döndürüyoruz.

Ekleme ve çıkarma işlemleri O(log n) sürede çalışıyor.

## 3.2 Genişlik Öncelikli Arama (BFS)

BFS'de OPEN listesi **kuyruk (FIFO → ilk giren ilk çıkar)** gibi çalışır. Açılacak düğümü listenin başından (`pop(0)`) alıyoruz, yeni komşuları ise sona (`append`) ekliyoruz. Böylece önce başlangıca 1 kenar uzaklıktaki düğümler, sonra 2 kenar uzaklıktakiler açılıyor.

CLOSED veya OPEN içinde zaten olan komşuları tekrar eklemiyoruz. BFS seviye seviye gittiği için **en az kenarlı** yolu buluyor. Kenar maliyetleri eşit olsaydı en kısa yolu garantilerdi ama haritada yolların km uzunlukları farklı olduğu için her zaman en kısa yolu vermeyebilir.

## 3.3 Derinlik Öncelikli Arama (DFS)

DFS'de OPEN listesi **yığın (LIFO → son giren ilk çıkar)** gibi çalışır. Açılan düğümün henüz CLOSED ve OPEN'da olmayan komşularını alfabetik sırada toplayıp OPEN listesinin en başına ekliyoruz, sıradaki düğümü yine baştan (`pop(0)`) alıyoruz.

Bu yüzden algoritma bir koldan gidebildiği kadar derine iniyor, çıkmaza girince geri dönüp diğer kollara bakıyor. Bazen hedefe daha az düğüm açarak ulaşabiliyor ama bulduğu ilk yolu döndürdüğü için **optimal değil**, çoğu zaman daha uzun bir rota buluyor.

## 3.4 Eşit Maliyetli Arama (UCS)

UCS'de OPEN listesi olarak yazdığımız **öncelik kuyruğunu** kullanıyoruz. Öncelik değeri, başlangıçtan o düğüme kadar olan toplam yol maliyetidir (`g(n)`). Her adımda toplam maliyeti en az olan düğüm seçiliyor.

- **Hedef testi düğüm kuyruktan çıkarken yapılıyor:** Hedefe ilk ulaştığımız yol en ucuz yol olmayabilir, kuyrukta daha ucuz bir düğüm üzerinden hedefe giden başka bir yol bekliyor olabilir. Hedef düğüm kuyruktan çıktığında ise kalan tüm yollar daha pahalı olacağı için en kısa yol kesinleşmiş olur.
- **Daha ucuz yol bulunursa:** Bir düğüme daha az maliyetle ulaştığımızda `maliyetler` ve `ata` sözlüğünü güncelleyip kuyruğa yeni maliyetle tekrar ekliyoruz. Eski pahalı kayıt ileride kuyruktan çıkarsa düğüm zaten CLOSED'da olduğu için atlıyoruz. `_ucs_open_listesi()` ile de OPEN tablosunu kaydederken bu eski kayıtları eliyoruz.

Yol uzunlukları negatif olmadığı için UCS her zaman **en kısa (en az km)** yolu bulur.

## 3.5 Sonuçlar

Şehir haritasında **Göl Kıyısı → İstasyon B** aramasının çıktıları:

| Yöntem | Bulunan yol | Maliyet (km) | Genişletilen düğüm |
|---|---|---|---|
| BFS | Göl Kıyısı → İstasyon A → Merkez → Yenikent → İstasyon B | 15 | 12 |
| DFS | Göl Kıyısı → İstasyon A → Cumhuriyet → Devlet Hst. → Üniversite → Yenikent → İstasyon B | 22 | 7 |
| UCS | Göl Kıyısı → İstasyon A → Merkez → Yenikent → İstasyon B | 15 | 11 |

Bu örnekte DFS sadece 7 düğüm açıp hedefi buldu ama 22 km'lik uzun bir yol çıkardı. BFS ve UCS aynı 15 km'lik yolu buldu, UCS bunu 1 düğüm daha az açarak yaptı. Bunun sebebi UCS maliyeti 15 km'den büyük olan hiçbir düğümü açmadan önce İstasyon B'yi kuyruktan çıkarır ve aramayı bitirir BFS yol maliyetine bakmadığı için maliyeti 15 den fazla olan düğümü de genişletti.

Başka bir deneme olan **İstasyon A → Eğitim Araştırma Hastanesi** aramasında ise BFS en az kenarlı yolu 17 km olarak bulurken, UCS toplam maliyete baktığı için 12 km'lik daha kısa yolu buldu. Yani yol uzunlukları farklıyken BFS en kısa yolu garanti etmiyor, bunun için UCS gerekiyor.
