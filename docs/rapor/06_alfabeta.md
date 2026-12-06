> Taslak: Samet okuyup kendi cümleleriyle düzenleyecek.

# Modül 3: Statik Değerlendirme ve Alfa-Beta Budama

Dosyalar: `src/oyun/statik_degerlendirme.py`, `src/oyun/alfabeta.py`

## 6.1 Statik Değerlendirme Fonksiyonu

Derinlik sınırına gelindiğinde oyun henüz bitmemiş olabilir. Bu durumda durumun ne kadar iyi olduğu tahmin edilir. Fikir, Tic-Tac-Toe örneğindeki e(p) fonksiyonuyla aynıdır:

e(durum) = (MAX puanı − MIN puanı) + (MAX'ın kalan kaynaklardan tahmini kazancı) − (MIN'in kalan kaynaklardan tahmini kazancı)

Tahmin şöyle yapılır: Kalan kaynaklar, sırası gelen taraftan başlayarak tek tek dağıtılır. Her taraf sırası geldiğinde bekleyen hastalarının en yüksek puanlısını alır; bekleyeni olmayan taraf pas geçer. MAX için iyi durumlar büyük, MIN için iyi durumlar küçük değer alır.

## 6.2 Alfa-Beta Budama

Alfa-Beta, Minimax ile aynı ağacı aynı sırada gezer ama sonucu etkilemeyecek dalları açmaz.

- **α (alfa):** MAX'ın o ana kadar garanti ettiği en iyi değer. Başta −∞.
- **β (beta):** MIN'in o ana kadar garanti ettiği en iyi değer. Başta +∞.
- MAX düğümünde α, MIN düğümünde β güncellenir.
- **α ≥ β** olduğunda o düğümün kalan çocuklarına bakılmaz; bu dallar **budanır.** Çünkü karşı taraf zaten bu düğüme gelinmesine izin vermeyecektir.

Budama yalnızca seçilmeyecek dalları atar. Bu yüzden **Alfa-Beta her zaman Minimax ile aynı değeri ve aynı hamleyi bulur.**

## 6.3 Tasarruf: Aynı Ağaçta Minimax ve Alfa-Beta

İster, Alfa-Beta'nın aynı oyun ağacında kaç düğümü budadığının ve Minimax'a göre ne kadar arama tasarrufu sağladığının sayısal olarak gösterilmesini istemektedir. `tasarruf` fonksiyonu iki algoritmanın sayaçlarını karşılaştırır.

**Örnek 1:** 1 yoğun bakım, 1 ameliyathane, 1 ekip. Acil: 60, 45, 70. Planlı: 70, 50, 35.

| Derinlik | Değer (MM / αβ) | Düğüm (MM) | Düğüm (αβ) | Budanan dal | Yaprak (MM) | Yaprak (αβ) | Düğüm tasarrufu | Yaprak tasarrufu |
|---|---|---|---|---|---|---|---|---|
| 2 | 60 / 60 | 84 | 27 | 57 | 73 | 16 | %67.9 | %78.1 |
| 3 | 60 / 60 | 364 | 71 | 67 | 280 | 44 | %80.5 | %84.3 |
| 4 | 60 / 60 | 1013 | 95 | 101 | 757 | 50 | %90.6 | %93.4 |
| 5 | 60 / 60 | 2103 | 101 | 103 | 1522 | 53 | %95.2 | %96.5 |

**Örnek 2:** 2 yoğun bakım, 1 ameliyathane, 1 ekip. Acil: 90, 60, 45, 20. Planlı: 75, 50, 35.

| Derinlik | Değer (MM / αβ) | Düğüm (MM) | Düğüm (αβ) | Budanan dal | Yaprak (MM) | Yaprak (αβ) | Düğüm tasarrufu | Yaprak tasarrufu |
|---|---|---|---|---|---|---|---|---|
| 2 | 25 / 25 | 120 | 36 | 84 | 106 | 22 | %70.0 | %79.2 |
| 3 | 25 / 25 | 838 | 142 | 141 | 718 | 106 | %83.1 | %85.2 |
| 4 | 25 / 25 | 3647 | 272 | 385 | 2809 | 130 | %92.5 | %95.4 |
| 5 | 25 / 25 | 11700 | 393 | 419 | 8917 | 210 | %96.6 | %97.6 |

## 6.4 Yorum

- Her derinlikte Alfa-Beta, Minimax ile **aynı değeri** buldu. Budama sonucu değiştirmedi.
- Derinlik arttıkça tasarruf da arttı. Örnek 2'de derinlik 5'te Minimax 11700 düğüme bakarken Alfa-Beta 393 düğüme baktı: **%96.6 tasarruf.**
- Tasarruf hamle sırasına bağlıdır. İyi hamleler önce denendiğinde α ve β daha erken daralır ve daha çok dal budanır.
