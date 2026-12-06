> Taslak: Onur okuyup kendi cümleleriyle düzenleyecek.

# Akıllı Hastane ve Otonom Acil Müdahale Sistemi

**Ders:** ISE 315 Yapay Zekaya Giriş
**Grup:** 10 kişi
**Kaynak kod:** https://github.com/onuraytekin-dot/ise315-akilli-hastane

## 1. Giriş

Bu projede bir şehirdeki acil sağlık hizmetini yöneten akıllı bir ajan tasarladık. Bir acil çağrı geldiğinde sistem:

1. En yakın ambulans istasyonundan vaka konumuna en kısa rotayı bulur (arama algoritmaları).
2. Hastanın vücut sıcaklığı, nabzı ve ağrı seviyesinden bir aciliyet katsayısı hesaplar (bulanık mantık).
3. Yaş, tansiyon, ateş, göğüs ağrısı ve tahlil sonuçlarından ön tanı ve sevk kararı verir, kararını adım adım açıklar (kural tabanlı çıkarım).
4. Hastanedeki sınırlı kaynakları (yoğun bakım yatağı, ameliyathane, cerrahi ekip) acil hastalar ile planlı operasyon hastaları arasında paylaştırır (Minimax ve Alfa-Beta).
5. Hastayı vakaya en yakın hastaneye götüren rotayı bulur.

Proje Python ile yazılmıştır ve yalnızca standart kütüphaneyi kullanır. Arayüz Tkinter ile hazırlanmıştır. Çalıştırmak için: `python -m src.arayuz`

## 2. Rol Dağılımı

| No | Rol / Sorumluluk Alanı | Ad Soyad | Öğrenci No | Sorumlu Olduğu Dosyalar |
|---|---|---|---|---|
| 1 | Proje Koordinatörü & Sistem Mimarı | Onur Aytekin | B231200013 | `src/senaryo.py`, `docs/mimari.md` |
| 2 | Ajan & Durum Uzayı Modelleme Uzmanı | Hatice Ebrar Ergül | B241200022 | `docs/peas.md`, `src/arama/sehir_grafi.py` |
| 3 | Bilgisiz Arama Algoritmaları Sorumlusu | Burhan Melih Taşcıoğlu | B241200066 | `src/ortak/oncelik_kuyrugu.py`, `src/arama/bilgisiz.py` |
| 4 | Bilgili Arama Algoritmaları Sorumlusu | Melik Mirza Çelik | B241200060 | `src/arama/bilgili.py`, `src/arama/karsilastirma.py` |
| 5 | Rekabetçi Arama & Minimax Sorumlusu | Tarık Emre Keskin | B241200371 | `src/oyun/kaynak_oyunu.py`, `src/oyun/minimax.py` |
| 6 | α-β Budama & Analiz Sorumlusu | Abdulsamet Nazlı | Y265052004 | `src/oyun/alfabeta.py`, `src/oyun/statik_degerlendirme.py` |
| 7 | Mantıksal Bilgi Tabanı Mühendisi | Şebnem Şahin | B241200379 | `src/kural/bilgi_tabani.py` |
| 8 | Çıkarım Motoru & Açıklama Modülü Sorumlusu | Deniz Özgören | B241200064 | `src/kural/cikarim_motoru.py` |
| 9 | Bulanık Denetim & Matematiksel Modelleme | Mustafa Toprak Karataş | B231200044 | `src/bulanik/uyelik.py`, `src/bulanik/mamdani.py` |
| 10 | Arayüz (GUI) & Entegrasyon / Test Sorumlusu | Ensar Yılmazer | B241200041 | `src/arayuz.py` |

## 3. Sistem Mimarisi

Sistem beş modülden oluşur. Her modül ayrı bir klasörde, ayrı bir kişinin sorumluluğundadır. Modüller birbirine yalnızca tanımlı fonksiyonlar ve veri yapıları üzerinden bağlanır; bu sayede herkes kendi modülünü bağımsız geliştirebilmiştir.

```
src/
├── arama/      Modül 2: şehir grafı, BFS, DFS, UCS, Greedy, A*, karşılaştırma
├── oyun/       Modül 3: kaynak paylaşım oyunu, Minimax, Alfa-Beta, statik değerlendirme
├── kural/      Modül 4: bilgi tabanı, ileri zincirleme, açıklama
├── bulanik/    Modül 5: üyelik fonksiyonları, Mamdani, centroid
├── ortak/      Öncelik kuyruğu (UCS, Greedy ve A* ortak kullanır)
├── senaryo.py  Modüllerin birleştirilmesi
└── arayuz.py   Grafik arayüz
```

Rastgele bir acil durum senaryosunda veri şu sırayla akar:

```
Rastgele senaryo (vaka konumu, en yakın istasyon, en yakın hastane, hasta ölçümleri)
   │
   ▼
[Modül 2] A* ile istasyon → vaka rotası
   ▼
[Modül 5] Sıcaklık, nabız, ağrı → aciliyet katsayısı (0–100)
   ▼
[Modül 4] Yaş, tansiyon, ateş, göğüs ağrısı, tahlil → ön tanı, sevk kararı, açıklama
   ▼
[Modül 3] Yeni hasta, aciliyet katsayısıyla acil listesine eklenir → kaynak paylaşım kararı
   ▼
[Modül 2] A* ile vaka → hastane rotası
   ▼
Arayüz sonuçları gösterir
```

Modüller arasındaki en önemli bağlantı, bulanık triyajın ürettiği aciliyet katsayısının kaynak oyununda hastanın öncelik puanı olarak kullanılmasıdır. Böylece hastanın ne kadar acil olduğu, kaynak alıp almayacağını doğrudan etkiler.

## 4. Proje Yönetimi

Görevler, birbirine bağımlılıklarına göre sıralanmıştır. Önce başkalarının kullanacağı parçalar yazılmıştır: şehir haritası, öncelik kuyruğu, oyun tanımı ve kurallar. Sonra bunları kullanan algoritmalar yazılmıştır. Herkes kendi GitHub hesabından, kendi dosyasına, küçük ve sık commitlerle çalışmıştır.
