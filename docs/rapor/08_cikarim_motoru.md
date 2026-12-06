> Taslak: Deniz okuyup kendi cümleleriyle düzenleyecek.

# Modül 4: Çıkarım Motoru ve Açıklama Mekanizması

Dosya: `src/kural/cikarim_motoru.py`

## 8.1 İleri Zincirleme (Forward Chaining)

İleri zincirleme **veri güdümlüdür (data-driven):** Eldeki olgulardan başlanır, koşulları sağlanan kurallar çalıştırılır (ateşlenir) ve sonuçları yeni olgu olarak eklenir. Yeni olgu çıkmayana kadar devam edilir.

Motorun her turu:

1. **Eşleştirme:** Daha önce ateşlenmemiş ve sonucu henüz bilinmeyen her kural için, IF kısmındaki bütün koşullar olgulara göre sınanır (`kosul_saglaniyor_mu`). Bütün koşulları sağlanan kurallar **tetiklenen kurallar** listesine girer.
2. **Çakışma çözümü:** Tetiklenen birden fazla kural varsa biri seçilir (`cakisma_coz`).
3. **Ateşleme:** Seçilen kuralın sonucu yeni olgu olarak eklenir. Hangi olguların kullanıldığı, eklenen olgu ve çakışan kurallar kaydedilir.
4. Tetiklenen kural kalmadıysa motor **durur.**

Başlangıç olguları değiştirilmez; motor onların kopyası üzerinde çalışır.

Her ateşleme bir **Modus Ponens** adımıdır:

p → q (kural), p (olgu) ⊢ q (yeni olgu)

Örneğin: "kardiyak_belirti ve troponin pozitif → akut koroner sendrom şüphesi" kuralı ve bu iki olgu varsa, "akut koroner sendrom şüphesi" sonucu çıkarılır.

## 8.2 Çakışma Çözümü

Aynı anda birden fazla kural tetiklendiğinde:

1. **Önceliği en yüksek** kural ateşlenir.
2. Öncelikler eşitse **en spesifik** kural, yani koşul sayısı en fazla olan kural ateşlenir.

Seçilmeyen kurallar kaybolmaz; sonraki turda hâlâ tetikleniyorlarsa yeniden aday olurlar.

## 8.3 Açıklama Mekanizması

İster, sistemin "Bu hastanın sevk/teşhis kararı neden verildi?" sorusuna adım adım cevap vermesini istemektedir. `acikla` fonksiyonu kaydedilen ateşleme adımlarını cümleye çevirir. Olgular yüklem biçiminde yazılır.

**Örnek hasta:** yaş 62, tansiyon yüksek, ateş 36.8, göğüs ağrısı baskı, nefes darlığı var, troponin pozitif, lökosit 8.

> Adım 1: K2 ateşlendi çünkü gogus_agrisi(hasta, baski) ve nefes_darligi(hasta, var). Yeni olgu: kardiyak_belirti(hasta, var). Çakışan kurallar: K1.
>
> Adım 2: K5 ateşlendi çünkü kardiyak_belirti(hasta, var) ve troponin(hasta, pozitif). Yeni olgu: on_tani(hasta, akut_koroner_sendrom_suphesi). Çakışan kurallar: K1, K7.
>
> Adım 3: K1 ateşlendi çünkü yas(hasta, 62) ve tansiyon(hasta, yuksek). Yeni olgu: kalp_krizi_riski(hasta, var). Çakışan kurallar: K7.
>
> Adım 4: K7 ateşlendi çünkü kardiyak_belirti(hasta, var). Yeni olgu: sevk(hasta, acil_kardiyoloji).

Aynı hastanın troponini negatif olsaydı K5 tetiklenmezdi; K2 ve K1'den sonra K4 ateşlenir ve ön tanı **kalp krizi şüphesi** olurdu.

**Örnek hasta 2:** yaş 30, ateş 39.0, lökosit 15, diğer bulgular normal.

> Adım 1: K3 ateşlendi çünkü ates(hasta, 39.0) ve lokosit(hasta, 15). Yeni olgu: enfeksiyon_bulgusu(hasta, var).
>
> Adım 2: K6 ateşlendi çünkü enfeksiyon_bulgusu(hasta, var). Yeni olgu: on_tani(hasta, enfeksiyon). Çakışan kurallar: K8.
>
> Adım 3: K8 ateşlendi çünkü enfeksiyon_bulgusu(hasta, var). Yeni olgu: sevk(hasta, dahiliye).
