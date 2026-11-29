# Görev Kartları

Herkes kendi kartını okusun. Her kartta hangi dosyayı açacağın, ne yapacağın ve nasıl yapacağın yazıyor.

**Herkes için en önemli kural:** Konunuzu hocanın derste anlattığı şekilde yapın. Hocanın kullandığı terimleri, tabloları ve yöntemleri kullanın. Hoca savunmada kendi anlattığı biçimi görmek isteyecek.

---

## Kim Ne Zaman Başlıyor

| Tarih | Kim | Not |
|---|---|---|
| **Bu hafta (30 Kasım – 6 Aralık)** | Ebrar, Burhan, Mirza, Tarık, Samet, Şebnem, Deniz | Hemen başlayın. Mirza, Burhan'ın öncelik kuyruğunu kullanacak; Samet, Tarık'ın oyununu kullanacak. Birbirinizle konuşun. |
| **Bu hafta, hafif** | Ensar | Sadece ekranın düzenini kur (sekmeler, giriş kutuları, düğmeler). Modüller hazır olmadığı için düğmeleri sonra bağlayacaksın. |
| **Gelecek hafta (7 – 13 Aralık)** | Mustafa | Mamdani ve centroid hocanın slaytlarında yok; standart yöntemle yapılacak. Hoca derste anlatırsa ona göre güncelle. |
| **Gelecek hafta (7 – 13 Aralık)** | Ensar, Onur | Ensar düğmeleri modüllere bağlar; Onur modülleri birleştirir ve rastgele senaryoyu yazar. |
| **14 – 15 Aralık** | Herkes | Sunum ve soru-cevap provası |
| **16 Aralık** | | **Teslim** |

---

## Nasıl Çalışılır (herkes için)

**Bir kere yapılır:**
1. Git'e kendini tanıt (e-posta GitHub hesabındakiyle aynı olmalı):
   ```
   git config --global user.name "Adın Soyadın"
   git config --global user.email "githubdaki@epostan.com"
   ```
2. Projeyi bilgisayarına indir:
   ```
   cd Desktop
   git clone https://github.com/onuraytekin-dot/ise315-akilli-hastane.git
   ```

**Her çalıştığında:**
1. Önce en güncel hâli al:
   ```
   cd Desktop\ise315-akilli-hastane
   git pull
   ```
2. Kendi dosyanı aç (VS Code ya da IDLE) ve çalış. **Sadece kendi dosyana dokun.**
3. İşini gönder:
   ```
   git add .
   git commit -m "ne yaptığını kısaca yaz"
   git push
   ```
4. `git push` "rejected" hatası verirse, biri senden önce göndermiştir. Önce `git pull`, sonra tekrar `git push` yap.

**Programı çalıştırmak için** (proje klasöründeyken): `python -m src.arayuz`

Az da olsa her çalıştığında gönder. Hoca commit geçmişine bakıyor.

---

## 1. Onur: Proje Koordinatörü & Sistem Mimarı

**Dosyalar:** `src/senaryo.py`, `docs/mimari.md`

**Ne yapacaksın:**
- Rastgele bir acil durum senaryosu üreteceksin: vaka konumu, en yakın istasyon, hastane ve hastanın ölçümleri.
- Beş modülü bu senaryoda sırayla çalıştıracaksın.

**Nasıl:**
1. `rastgele_senaryo()`: Şehir haritasından rastgele bir vaka konumu, istasyon ve hastane seç. Hastanın sıcaklık, nabız, ağrı, yaş, tansiyon gibi değerlerini rastgele ama gerçekçi aralıklarda üret.
2. `calistir()`: Sırayla şunları çağır: istasyondan vakaya A* rotası → bulanık triyaj → kural tabanlı ön tanı → kaynak paylaşım oyunu → vakadan hastaneye rota. Hepsinin sonucunu `SenaryoSonucu` içinde döndür.
3. Diğerlerinin modülleri bittikçe senaryoyu dene.

**Ayrıca:** Davetleri gönder, kimin nerede kaldığını takip et, raporu bir araya getir.

---

## 2. Ebrar: Ajan & Durum Uzayı Modelleme

**Dosyalar:** `docs/peas.md`, `src/arama/sehir_grafi.py`

**Ne yapacaksın:**
- Sistemin PEAS tablosunu ve ortam özelliklerini yazacaksın.
- Ambulansların dolaştığı şehir haritasını tanımlayacaksın.

**Nasıl:**
1. `docs/peas.md` içindeki tabloyu doldur. Başarım ölçütü (ör. vakaya hızlı ulaşma, doğru triyaj), ortam (şehir, yollar, hastaneler, hastalar), tepkivericiler (ambulans yönlendirme, kaynak atama, ekrana karar yazma), algılayıcılar (konum bilgisi, hasta ölçümleri, kaynak durumu).
2. Beş ortam özelliğinin her biri için bir seçim yap ve nedenini bir cümleyle yaz (ör. "Kısmi gözlemlenebilir, çünkü...").
3. `sehir_grafi.py` içinde:
   - `dugum_ekle`: düğümü `(x, y)` konumuyla `dugumler` sözlüğüne ekle.
   - `kenar_ekle`: yolu iki yönlü olarak `kenarlar` sözlüğüne ekle.
   - `komsular`: bir düğümün komşularını alfabetik sırada döndür.
   - `kus_ucusu`: iki nokta arasındaki düz çizgi uzaklığı, `√((x2−x1)² + (y2−y1)²)`.
   - `ornek_sehir`: 10–12 düğümlü bir harita kur (birkaç istasyon, kavşak ve hastane). **Her yolun uzunluğu iki ucu arasındaki kuş uçuşu mesafeden kısa olmasın.**

**Savunmada hazır ol:** Ortam neden kısmi gözlemlenebilir / stokastik / dinamik? G=(V,E)'de V ve E nedir?

---

## 3. Burhan: Bilgisiz Arama

**Dosyalar:** `src/ortak/oncelik_kuyrugu.py`, `src/arama/bilgisiz.py` (`src/arama/sonuc.py` hazır)

**Ne yapacaksın:**
- Öncelik kuyruğunu (min-heap) sıfırdan yazacaksın.
- BFS, DFS ve UCS algoritmalarını yazacaksın.

**Nasıl:**
1. Öncelik kuyruğu: Liste üzerinde ikili yığın. `ekle` öğeyi sona koyup yukarı taşır, `cikar` en küçüğü alıp son öğeyi başa koyar ve aşağı taşır. `heapq` kullanma.
2. BFS: OPEN listesi kuyruk (ilk giren ilk çıkar). DFS: OPEN listesi yığın (son giren ilk çıkar). UCS: OPEN listesi öncelik kuyruğu, öncelik = başlangıçtan o düğüme toplam maliyet.
3. Her adımda genişletilen düğümü, OPEN ve CLOSED listelerini `Adim` olarak kaydet.
4. Hedef testini düğüm genişletilmek üzere seçildiğinde yap. Genişletilen düğüm sayısına hedefi de kat.
5. UCS'de bir düğüme daha ucuz bir yoldan ulaşırsan maliyetini ve atasını güncelle.
6. Süreyi `time.perf_counter()` ile ölç; sonucu `AramaSonucu` olarak döndür.

**Savunmada hazır ol:** BFS neden optimal, DFS neden değil? UCS'de hedef neden kuyruğa girerken değil de çıkarken kontrol ediliyor? Heap'te ekleme ve çıkarma nasıl çalışıyor?

---

## 4. Mirza: Bilgili Arama

**Dosyalar:** `src/arama/bilgili.py`, `src/arama/karsilastirma.py`

**Ne yapacaksın:**
- Greedy Best-First ve A* algoritmalarını yazacaksın.
- Beş algoritmanın sonuçlarını karşılaştıran tabloyu hazırlayacaksın.

**Nasıl:**
1. `h_sld`: `graf.kus_ucusu(dugum, hedef)` değerini döndür.
2. Greedy: Burhan'ın UCS'sine çok benzer; tek fark öncelik olarak `h(n)` kullanılması.
3. A*: Öncelik `f(n) = g(n) + h(n)`. Aynı düğüme daha pahalı bir yoldan gelirsen o yolu at.
4. Burhan'ın öncelik kuyruğunu ve `AramaSonucu` biçimini kullan; adımları ve süreyi aynı şekilde kaydet.
5. `hepsini_calistir`: Beş algoritmayı aynı başlangıç ve hedefle çalıştır. `tablo_satirlari`: Her biri için algoritma, yol, maliyet, genişletilen düğüm sayısı, süre.

**Savunmada hazır ol:** Greedy neden her zaman en kısa yolu bulmaz? A* neden bulur (h kabul edilebilir olduğu için)? f, g ve h ne anlama geliyor?

---

## 5. Tarık: Rekabetçi Arama & Minimax

**Dosyalar:** `src/oyun/kaynak_oyunu.py`, `src/oyun/minimax.py`

**Ne yapacaksın:**
- Hastane kaynakları için iki oyunculu oyunun kurallarını yazacaksın.
- Minimax algoritmasını yazacaksın.

**Nasıl:**
1. Oyun: MAX = Acil Triyaj Masası, MIN = Planlı Operasyon. Sırası gelen taraf boş bir kaynağı (yoğun bakım, ameliyathane, ekip) bekleyen hastalarından birine verir ya da pas geçer. Hastaya kaynak veren, o hastanın puanını kazanır.
   - `hamleler`: Sırası gelen tarafın yapabileceği bütün hamleler (her kaynak × her bekleyen hasta, bir de pas).
   - `uygula`: Hamleden sonraki yeni durum (kaynak azalır, hasta listeden çıkar, puan eklenir, sıra değişir).
   - `bitti_mi`: Kaynak kalmadıysa ya da iki tarafın da bekleyeni yoksa oyun biter.
   - `fayda`: MAX'ın puanı eksi MIN'in puanı.
2. Minimax: Oyun bittiyse `fayda`, derinlik bittiyse Samet'in `degerlendir` fonksiyonu. MAX'ta çocukların en büyüğünü, MIN'de en küçüğünü seç. Ziyaret edilen düğüm ve değerlendirilen yaprak sayısını say.

**Savunmada hazır ol:** Oyun neden sıfır toplamlı? Minimax neden derinlik sınırlı? Değerler ağaçta nasıl yukarı taşınıyor?

---

## 6. Samet: Alfa-Beta Budama & Analiz

**Dosyalar:** `src/oyun/statik_degerlendirme.py`, `src/oyun/alfabeta.py`

**Ne yapacaksın:**
- Derinlik sınırında kullanılacak statik değerlendirme fonksiyonunu yazacaksın.
- Alfa-Beta budamayı yazacak ve Minimax'a göre ne kadar tasarruf sağladığını hesaplayacaksın.

**Nasıl:**
1. `degerlendir`: Şimdiye kadarki puan farkına (MAX − MIN), kalan kaynakların iki tarafa ne kazandırabileceğinin tahminini ekle. Örneğin her taraf için en yüksek puanlı bekleyen hastalar. MAX için iyi durumlar yüksek, MIN için iyi durumlar düşük değer almalı.
2. Alfa-Beta: Tarık'ın Minimax'ıyla aynı yapı, ek olarak α ve β taşınır. MAX düğümünde α güncellenir, MIN düğümünde β. α ≥ β olunca kalan çocuklara bakılmaz; budanan dal sayısını say.
3. `tasarruf`: Minimax'ın değerlendirdiği yaprak sayısı eksi Alfa-Beta'nınki, bir de yüzdesi. İkisi aynı durum ve aynı derinlikle çalıştırılmalı.

**Savunmada hazır ol:** α ve β neyi temsil ediyor? Budama neden sonucu değiştirmiyor? Hamle sırası budamayı nasıl etkiliyor?

---

## 7. Şebnem: Mantıksal Bilgi Tabanı

**Dosya:** `src/kural/bilgi_tabani.py`

**Ne yapacaksın:**
- Hastanın olgularından risk, ön tanı ve sevk kararı çıkaran IF-THEN kurallarını yazacaksın.

**Nasıl:**
1. Kullanılacak olgular: yaş, tansiyon, ateş, göğüs ağrısı, tahlil sonuçları.
2. Her kuralı `KURALLAR` listesine `Kural(...)` olarak ekle:
   - `kosullar`: `("yas", ">", 50)` gibi nesne-işlem-değer üçlüleri
   - `sonuc`: çıkan yeni olgu, ör. `("kalp_krizi_riski", True)`
   - `oncelik`: önemli kurallara büyük sayı
   - `aciklama`: kuralın neden var olduğunu anlatan kısa cümle
3. Kurallar zincir oluştursun: Bazı kurallar ara sonuç çıkarsın (ör. "yüksek risk"), bazıları bu ara sonuçtan ön tanıya ve sevk kararına gitsin.
4. Aynı anda tetiklenebilecek en az bir kural çifti olsun; çakışma çözümü bununla gösterilecek.

**Savunmada hazır ol:** IF-THEN kuralı ve olgu nedir? Modus Ponens nedir? Yüklem mantığında `tansiyon(hasta, yüksek)` ne demek?

---

## 8. Deniz: Çıkarım Motoru & Açıklama

**Dosya:** `src/kural/cikarim_motoru.py`

**Ne yapacaksın:**
- Şebnem'in kurallarını çalıştıran ileri zincirleme motorunu yazacaksın.
- "Bu karar neden verildi?" sorusuna cevap veren açıklamayı yazacaksın.

**Nasıl:**
1. `kosul_saglaniyor_mu`: `("yas", ">", 50)` gibi bir koşulu olgulara göre sına (`=`, `!=`, `>`, `<`, `>=`, `<=`).
2. `ileri_zincirleme`: Döngü kur. Her turda bütün koşulları sağlanan ve sonucu henüz olgularda olmayan kuralları bul. Birden fazlaysa `cakisma_coz` ile birini seç, sonucunu olgulara ekle ve adımı kaydet. Yeni kural ateşlenmeyince dur.
3. `cakisma_coz`: Önce en yüksek öncelikli kural; eşitlikte koşul sayısı en fazla (en spesifik) olan.
4. `acikla`: Her adım için bir cümle yaz, ör. "Kural 2 ateşlendi: yaş(hasta, 55) ve tansiyon(hasta, yüksek) olduğu için kalp krizi riski çıkarıldı."

**Savunmada hazır ol:** İleri zincirleme ile geri zincirlemenin farkı nedir? Çakışma neden olur, nasıl çözdünüz? Motor ne zaman durur?

---

## 9. Mustafa: Bulanık Denetim

**Dosyalar:** `src/bulanik/uyelik.py`, `src/bulanik/mamdani.py`

**Ne yapacaksın:**
- Sıcaklık, nabız ve ağrıdan 0–100 arası bir aciliyet katsayısı hesaplayan bulanık denetleyiciyi yazacaksın.

**Nasıl:**
1. `ucgen`: Hocanın üçgen üyelik formülü, `μ(x) = max{min[(x−x1)/(xt−x1), (x2−x)/(x2−xt)], 0}`. Tanım aralığının ucundaki kümelerde sıfıra bölmeye dikkat et.
2. `DEGISKENLER` ve `CIKIS` içinde her kümenin `(x1, xt, x2)` değerlerini doldur. Ör. sıcaklık: normal, hafif ateş, yüksek ateş; aciliyet: düşük, orta, yüksek.
3. `bulaniklastir`: Bir değerin her kümeye üyelik derecesini hesapla.
4. `KURALLAR`: ör. "sıcaklık yüksek ateş VE nabız taşikardi ise aciliyet yüksek".
5. Mamdani: Kural gücü = koşulların üyeliklerinin **en küçüğü (min)**. Çıkış kümesi bu güçten **kesilir (min)**. Kesilmiş kümeler **en büyüğü (max)** alınarak birleştirilir.
6. Centroid: 0–100 aralığını 0,1 adımla tara, `z* = Σ μ(z)·z / Σ μ(z)`.

**Önemli:** Mamdani ve centroid hocanın slaytlarında yok; bunları standart yöntemle yapıyoruz. Hoca derste anlatırsa onun anlattığı şekle göre güncelle.

**Savunmada hazır ol:** Üyelik derecesi ile olasılık arasındaki fark nedir? Neden min, neden max? Centroid formülü ne yapıyor?

---

## 10. Ensar: Arayüz (GUI)

**Dosya:** `src/arayuz.py`

**Ne yapacaksın:**
- Programın ekranını yapacaksın. Hoca canlı demoyu bu ekrandan izleyecek.

**Nasıl:**
1. Beş sekme hazır: Arama, Kaynak Oyunu, Kural Tabanı, Bulanık Triyaj, Senaryo. Her sekmeye giriş alanlarını, düğmeleri ve sonuç alanlarını ekle.
2. Arama: başlangıç ve hedef seçimi, algoritma seçimi; haritayı ve bulunan rotayı `Canvas` üzerine çiz; OPEN/CLOSED adımlarını ve karşılaştırma tablosunu göster.
3. Kaynak Oyunu: kaynak sayıları ve derinlik girişi; Minimax ve Alfa-Beta sonuçları, budama tasarrufu.
4. Kural Tabanı: hasta bilgilerini gir; ön tanıyı ve adım adım açıklamayı göster.
5. Bulanık Triyaj: sıcaklık, nabız, ağrı girişi; üyelik fonksiyonlarını çiz; aciliyet katsayısını göster.
6. Senaryo: "Rastgele Senaryo" düğmesi; Onur'un `calistir` fonksiyonunun sonucunu göster.
7. Diğer modüller bitene kadar ekran düzenini kur; modüller geldikçe düğmeleri onlara bağla.

**Savunmada hazır ol:** Ekrandaki bir düğmeye basınca hangi fonksiyon çağrılıyor? Harita nasıl çiziliyor?
