# Akıllı Hastane ve Otonom Acil Müdahale Sistemi

ISE 315 Yapay Zekaya Giriş dönem projesi. Sistem, şehir ölçeğindeki bir ambulans ağında acil vakaya rota bulur, hastayı bulanık mantıkla triyaj eder, kural tabanlı bir motorla ön tanı koyar ve sınırlı hastane kaynaklarını Minimax ile paylaştırır

## Çalıştırma

Python 3.10 veya üstü yeterlidir. Ek kütüphane gerekmez; arayüz Python'un standart kütüphanesindeki Tkinter ile yazılmıştır.

```
python -m src.arayuz
```

## Modüller

| Modül | Klasör | İçerik |
|---|---|---|
| 1. Ajan ve PEAS | `docs/peas.md` | PEAS tablosu ve ortam özellikleri |
| 2. Arama | `src/arama/` | Şehir grafı G=(V,E); BFS, DFS, UCS, Greedy, A*; OPEN/CLOSED listeleri ve karşılaştırma |
| 3. Rekabetçi karar | `src/oyun/` | Kaynak paylaşım oyunu; Minimax, Alfa-Beta, statik değerlendirme |
| 4. Kural tabanlı çıkarım | `src/kural/` | Bilgi tabanı, ileri zincirleme, çakışma çözümü, açıklama |
| 5. Bulanık triyaj | `src/bulanik/` | Üçgen üyelik fonksiyonları, Mamdani min-max, centroid |
| Entegrasyon ve GUI | `src/senaryo.py`, `src/arayuz.py` | Rastgele acil durum senaryosu ve arayüz |

Herkesin ne yapacağı ve nasıl çalışacağı: [`docs/gorevler.md`](docs/gorevler.md)

Mimari ve modüller arası veri akışı: [`docs/mimari.md`](docs/mimari.md)

## Rol Dağılımı

| No | Rol / Sorumluluk Alanı | Ad Soyad | Öğrenci No | Sorumlu Olduğu Dosyalar |
|---|---|---|---|---|
| 1 | Proje Koordinatörü & Sistem Mimarı | Onur Aytekin | B231200013 | `src/senaryo.py`, `docs/mimari.md`, GitHub organizasyonu |
| 2 | Ajan & Durum Uzayı Modelleme Uzmanı | Hatice Ebrar Ergül | B241200022 | `docs/peas.md`, `src/arama/sehir_grafi.py` |
| 3 | Bilgisiz Arama Algoritmaları Sorumlusu | Burhan Melih Taşcıoğlu | B241200066 | `src/ortak/oncelik_kuyrugu.py`, `src/arama/bilgisiz.py` |
| 4 | Bilgili Arama Algoritmaları Sorumlusu | Melik Mirza Çelik | B241200060 | `src/arama/bilgili.py`, `src/arama/karsilastirma.py` |
| 5 | Rekabetçi Arama & Minimax Sorumlusu | Tarık Emre Keskin | B241200371 | `src/oyun/kaynak_oyunu.py`, `src/oyun/minimax.py` |
| 6 | α-β Budama & Analiz Sorumlusu | Abdulsamet Nazlı | Y265052004 | `src/oyun/alfabeta.py`, `src/oyun/statik_degerlendirme.py` |
| 7 | Mantıksal Bilgi Tabanı Mühendisi | Şebnem Şahin | B241200379 | `src/kural/bilgi_tabani.py` |
| 8 | Çıkarım Motoru & Açıklama Modülü Sorumlusu | Deniz Özgören | B241200064 | `src/kural/cikarim_motoru.py` |
| 9 | Bulanık Denetim & Matematiksel Modelleme | Mustafa Toprak Karataş | B231200044 | `src/bulanik/uyelik.py`, `src/bulanik/mamdani.py` |
| 10 | Arayüz (GUI) & Entegrasyon / Test Sorumlusu | Ensar Yılmazer | B241200041 | `src/arayuz.py` |

## Çalışma Kuralları

- Herkes yalnızca kendi dosyalarında çalışır ve kendi GitHub hesabından commit atar.
- Herkes başlamadan önce `git config user.email` adresini GitHub hesabındaki e-postayla aynı yapar.
- Küçük ve sık commit atılır. Son gün toplu yükleme yapılmaz.
- Herkes kendi dosyasını satır satır açıklayabilecek düzeyde bilmelidir; sözlü savunmada her öğrenciye kendi kodundan soru sorulacaktır.

Teslim: 16 Aralık 2026
