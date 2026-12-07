"""Arayüz (GUI).

Sorumlu: Rol 10 (Arayüz (GUI) & Entegrasyon / Test Sorumlusu)

Rubrik: Sistemin gerçek zamanlı çalışması, parametre girişleri ve grafiksel sunum.
Tkinter (Python standart kütüphanesi) kullanılır; ek kütüphane gerekmez.
Grafikler (şehir haritası ve rota, üyelik fonksiyonları, oyun ağacı) tkinter.Canvas üzerine çizilir.

Sekmeler (docs/mimari.md):
  1. Arama   2. Kaynak Oyunu   3. Kural Tabanı   4. Bulanık Triyaj   5. Senaryo
"""

import tkinter as tk
try:
    from .arama.sehir_grafi import ornek_sehir, ISTASYONLAR, HASTANELER
    from .arama.karsilastirma import hepsini_calistir, tablo_satirlari
except ImportError:
    ornek_sehir = None
try:
    from .kural.bilgi_tabani import KURALLAR, yuklem
    from .kural.cikarim_motoru import ileri_zincirleme, acikla
except ImportError:
    ileri_zincirleme = None
try:
    from .oyun.kaynak_oyunu import baslangic_durumu
    from .oyun.minimax import minimax
    from .oyun.alfabeta import alfa_beta, tasarruf
except ImportError:
    minimax = None
try:
    from .bulanik.uyelik import bulaniklastir, DEGISKENLER, CIKIS
    from .bulanik.mamdani import triyaj
except ImportError:
    triyaj = None
try:
    from .senaryo import rastgele_senaryo, calistir, yeni_hasta_kaynak_aldi_mi
except ImportError:
    calistir = None
from tkinter import ttk

SEKMELER = ("Arama", "Kaynak Oyunu", "Kural Tabanı", "Bulanık Triyaj", "Senaryo")
def bulanik_sekmesi_kur(cerceve):
    sol = ttk.Frame(cerceve)
    sol.pack(side="left", anchor="n")
    sag = ttk.Frame(cerceve)
    sag.pack(side="right", fill="both", expand=True)

    ttk.Label(sol, text="Sıcaklık (35-42 °C):").pack(anchor="w")
    sicaklik_kutusu = ttk.Entry(sol)
    sicaklik_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Nabız (40-180):").pack(anchor="w")
    nabiz_kutusu = ttk.Entry(sol)
    nabiz_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Ağrı (0-10):").pack(anchor="w")
    agri_kutusu = ttk.Entry(sol)
    agri_kutusu.pack(anchor="w")
    sonuc_yazisi = ttk.Label(sol, text="Aciliyet: -", font=("Arial", 12, "bold"))
    cizim_alani = tk.Canvas(sag, width=700, height=380, bg="white")
    sonuc_alani = tk.Text(sag, height=14, width=80, wrap="word")

    def grafik_ciz(sol_x, ust_y, baslik, aralik, kumeler, deger):
        genislik = 280
        yukseklik = 120
        alt_y = ust_y + yukseklik
        alt_sinir, ust_sinir = aralik
        renkler = ("royalblue", "darkorange", "crimson")

        def px(x):
            return sol_x + (x - alt_sinir) / (ust_sinir - alt_sinir) * genislik

        cizim_alani.create_text(sol_x + genislik / 2, ust_y - 14, text=baslik, font=("Arial", 10, "bold"))
        cizim_alani.create_line(sol_x, alt_y, sol_x + genislik, alt_y)
        cizim_alani.create_text(sol_x - 10, ust_y, text="1")
        cizim_alani.create_text(sol_x - 10, alt_y, text="0")
        for sira, kume_adi in enumerate(kumeler):
            x1, xt, x2 = kumeler[kume_adi]
            renk = renkler[sira]
            cizim_alani.create_line(px(x1), alt_y, px(xt), ust_y, px(x2), alt_y, fill=renk, width=2)
            cizim_alani.create_text(px(xt), alt_y + 10, text=kume_adi, fill=renk, font=("Arial", 8))
        if deger is not None:
            cizim_alani.create_line(px(deger), alt_y, px(deger), ust_y, fill="black", dash=(4, 2))

    def grafikleri_ciz(girdiler, aciliyet):
        cizim_alani.delete("all")
        yerler = (
            ("sicaklik", 40, 30, "Sıcaklık (°C)"),
            ("nabiz", 360, 30, "Nabız (atım/dk)"),
            ("agri", 40, 220, "Ağrı (0-10)"),
        )
        for ad, x, y, baslik in yerler:
            grafik_ciz(x, y, baslik, DEGISKENLER[ad]["aralik"], DEGISKENLER[ad]["kumeler"], girdiler.get(ad))
        grafik_ciz(360, 220, "Aciliyet katsayısı (çıkış)", CIKIS["aralik"], CIKIS["kumeler"], aciliyet)

    def hesapla():
        sonuc_alani.delete("1.0", "end")
        if triyaj is None:
            sonuc_alani.insert("end", "Bulanık modül yüklenemedi")
            return
        try:
            girdiler = {
                "sicaklik": float(sicaklik_kutusu.get()),
                "nabiz": float(nabiz_kutusu.get()),
                "agri": float(agri_kutusu.get()),
            }
        except ValueError:
            sonuc_alani.insert("end", "Lütfen üç kutuya da sayı girin")
            return
        for ad, deger in girdiler.items():
            alt_sinir, ust_sinir = DEGISKENLER[ad]["aralik"]
            if not alt_sinir <= deger <= ust_sinir:
                sonuc_alani.insert("end", f"{ad} değeri {alt_sinir} ile {ust_sinir} arasında olmalı")
                return

        sonuc_alani.insert("end", "Bulanıklaştırma (üyelik dereceleri):\n")
        for ad, deger in girdiler.items():
            sonuc_alani.insert("end", f"  {ad} = {deger}\n")
            for kume, derece in bulaniklastir(ad, deger).items():
                sonuc_alani.insert("end", f"     {kume}: {derece:.2f}\n")

        try:
            sonuc = triyaj(girdiler["sicaklik"], girdiler["nabiz"], girdiler["agri"])
        except NotImplementedError:
            sonuc_yazisi.config(text="Aciliyet: (triyaj fonksiyonu bekleniyor)")
            grafikleri_ciz(girdiler, None)
            return

        sonuc_yazisi.config(text=f"Aciliyet: {sonuc.aciliyet:.1f} / 100")
        sonuc_alani.insert("end", "\nKural güçleri (sıfırdan büyük olanlar):\n")
        for kural, guc in sonuc.kural_gucleri:
            if guc > 0:
                kosul_yazisi = " ve ".join(f"{d}={k}" for d, k in kural[0].items())
                sonuc_alani.insert("end", f"  EĞER {kosul_yazisi} İSE aciliyet {kural[1]} (güç: {guc:.2f})\n")
        grafikleri_ciz(girdiler, sonuc.aciliyet)

    ttk.Button(sol, text="Hesapla", command=hesapla).pack(anchor="w", pady=8)
    sonuc_yazisi.pack(anchor="w")
    cizim_alani.pack()
    sonuc_alani.pack(fill="both", expand=True)
    if triyaj is not None:
        grafikleri_ciz({}, None)

def senaryo_sekmesi_kur(cerceve):
    graf = None
    if ornek_sehir is not None:
        graf = ornek_sehir()

    sol = ttk.Frame(cerceve)
    sol.pack(side="left", fill="both", expand=True)
    sag = ttk.Frame(cerceve)
    sag.pack(side="right", anchor="n")

    sonuc_alani = tk.Text(sol, height=30, width=70, wrap="word")
    harita = tk.Canvas(sag, width=560, height=420, bg="white")

    def yaz(metin):
        sonuc_alani.insert("end", metin + "\n")

    def konum(ad):
        x, y = graf.dugumler[ad]
        return 40 + 40 * x, 400 - 37 * y

    def yol_ciz(yol, renk, kalinlik):
        for a, b in zip(yol, yol[1:]):
            x1, y1 = konum(a)
            x2, y2 = konum(b)
            harita.create_line(x1, y1, x2, y2, fill=renk, width=kalinlik)

    def haritayi_ciz(s):
        harita.delete("all")
        if graf is None:
            harita.create_text(280, 210, text="Harita yüklenemedi")
            return
        for a in graf.kenarlar:
            for b in graf.kenarlar[a]:
                if a < b:
                    x1, y1 = konum(a)
                    x2, y2 = konum(b)
                    harita.create_line(x1, y1, x2, y2, fill="gray")
        if s is not None:
            yol_ciz(s.rota_vakaya.yol, "orange", 6)
            yol_ciz(s.rota_hastaneye.yol, "green", 3)
        for ad in graf.dugumler:
            x, y = konum(ad)
            if ad in ISTASYONLAR:
                renk = "royalblue"
            elif ad in HASTANELER:
                renk = "crimson"
            else:
                renk = "gray"
            if s is not None and ad == s.senaryo.vaka_konumu:
                harita.create_oval(x - 11, y - 11, x + 11, y + 11, outline="black", width=3)
            harita.create_oval(x - 7, y - 7, x + 7, y + 7, fill=renk)
            harita.create_text(x, y - 16, text=ad, font=("Arial", 8))

    def senaryo_uret():
        sonuc_alani.delete("1.0", "end")
        if calistir is None or graf is None:
            sonuc_alani.insert("end", "Senaryo modülü yüklenemedi")
            return
        s = calistir(rastgele_senaryo())
        sen = s.senaryo

        yaz("VAKA")
        yaz(f"  Vaka konumu: {sen.vaka_konumu}")
        yaz(f"  Ambulans istasyonu: {sen.istasyon}")
        yaz(f"  Götürülecek hastane: {sen.hastane}")
        yaz("")

        yaz("1) ROTA: istasyon > vaka (A*)")
        yaz("  " + " > ".join(s.rota_vakaya.yol))
        yaz(f"  Maliyet: {s.rota_vakaya.maliyet:.2f} km")
        yaz("")

        yaz("2) BULANIK TRİYAJ")
        olcum_yazisi = ", ".join(f"{ad}: {deger}" for ad, deger in sen.olcumler.items())
        yaz(f"  Ölçümler: {olcum_yazisi}")
        yaz(f"  Aciliyet katsayısı: {s.triyaj.aciliyet:.1f} / 100")
        yaz("")

        yaz("3) KURAL TABANLI ÖN TANI")
        olgu_yazisi = ", ".join(f"{ad}: {deger}" for ad, deger in sen.olgular.items())
        yaz(f"  Olgular: {olgu_yazisi}")
        yaz(f"  Ön tanı: {s.teshis.olgular.get('on_tani', 'belirlenemedi')}")
        yaz(f"  Sevk: {s.teshis.olgular.get('sevk', 'belirlenemedi')}")
        yaz("  Neden bu karar?")
        if s.aciklama:
            for cumle in s.aciklama:
                yaz(f"    {cumle}")
        else:
            yaz("    Hiçbir kural ateşlenmedi")
        yaz("")

        yaz("4) KAYNAK DAĞITIMI (Alfa-Beta)")
        baslangic = s.oyun_baslangici
        yaz(f"  Acil bekleyen puanlar: {list(baslangic.acil_bekleyen)} (sonuncusu yeni hasta)")
        yaz(f"  Planlı bekleyen puanlar: {list(baslangic.planli_bekleyen)}")
        oyuncu_adlari = {"MAX": "Acil Triyaj Masası", "MIN": "Planlı Operasyon"}
        if s.dagitim:
            for oyuncu, kaynak, puan in s.dagitim:
                yaz(f"  {oyuncu_adlari[oyuncu]}: {kaynak} kaynağı, puanı {puan} olan hastaya")
        else:
            yaz("  Kaynak dağıtılmadı")
        evet = yeni_hasta_kaynak_aldi_mi(s)
        yaz(f"  Yeni hasta kaynak aldı mı: {'Evet' if evet else 'Hayır'}")
        yaz("")

        yaz("5) ROTA: vaka > hastane (A*)")
        yaz("  " + " > ".join(s.rota_hastaneye.yol))
        yaz(f"  Maliyet: {s.rota_hastaneye.maliyet:.2f} km")
        toplam = s.rota_vakaya.maliyet + s.rota_hastaneye.maliyet
        yaz(f"  Toplam yol: {toplam:.2f} km")

        haritayi_ciz(s)

    ttk.Button(sol, text="Rastgele Senaryo", command=senaryo_uret).pack(anchor="w", pady=8)
    sonuc_alani.pack(fill="both", expand=True)
    ttk.Label(sag, text="Turuncu: istasyon > vaka   Yeşil: vaka > hastane   Siyah halka: vaka").pack()
    harita.pack()
    haritayi_ciz(None)

def kaynak_sekmesi_kur(cerceve):
    sol = ttk.Frame(cerceve)
    sol.pack(side="left", anchor="n")
    sag = ttk.Frame(cerceve)
    sag.pack(side="right", fill="both", expand=True)

    ttk.Label(sol, text="Boş yoğun bakım yatağı:").pack(anchor="w")
    yatak_kutusu = ttk.Entry(sol)
    yatak_kutusu.insert(0, "1")
    yatak_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Boş ameliyathane:").pack(anchor="w")
    ameliyathane_kutusu = ttk.Entry(sol)
    ameliyathane_kutusu.insert(0, "1")
    ameliyathane_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Boş cerrahi ekip:").pack(anchor="w")
    ekip_kutusu = ttk.Entry(sol)
    ekip_kutusu.insert(0, "1")
    ekip_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Acil hasta puanları (virgülle):").pack(anchor="w")
    acil_kutusu = ttk.Entry(sol)
    acil_kutusu.insert(0, "9, 5")
    acil_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Planlı hasta puanları (virgülle):").pack(anchor="w")
    planli_kutusu = ttk.Entry(sol)
    planli_kutusu.insert(0, "8, 6")
    planli_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Arama derinliği (en fazla 5):").pack(anchor="w")
    derinlik_kutusu = ttk.Entry(sol)
    derinlik_kutusu.insert(0, "4")
    derinlik_kutusu.pack(anchor="w")
    sonuc_alani = tk.Text(sag, height=30, width=70, wrap="word")

    def hamle_yazisi(hamle, durum):
        if hamle is None:
            return "yok (oyun bitti ya da derinlik 0)"
        if hamle.pas_mi:
            return "pas geç"
        puan = durum.acil_bekleyen[hamle.hasta_no]
        return f"{hamle.kaynak} kaynağını {hamle.hasta_no + 1}. acil hastaya ver (puan {puan})"

    def hesapla():
        sonuc_alani.delete("1.0", "end")
        if minimax is None:
            sonuc_alani.insert("end", "Oyun modülü yüklenemedi")
            return
        try:
            yatak = int(yatak_kutusu.get())
            ameliyathane = int(ameliyathane_kutusu.get())
            ekip = int(ekip_kutusu.get())
            acil = [float(p) for p in acil_kutusu.get().split(",") if p.strip() != ""]
            planli = [float(p) for p in planli_kutusu.get().split(",") if p.strip() != ""]
            derinlik = int(derinlik_kutusu.get())
            durum = baslangic_durumu(yatak, ameliyathane, ekip, acil, planli)
        except ValueError:
            sonuc_alani.insert("end", "Kaynaklar ve derinlik negatif olmayan tam sayı, puanlar virgülle ayrılmış sayı olmalı")
            return
        if derinlik > 5:
            sonuc_alani.insert("end", "Derinlik en fazla 5 olsun, yoksa program uzun süre donar")
            return

        mm_deger, mm_hamle, mm_ist = minimax(durum, derinlik)
        ab_deger, ab_hamle, ab_ist = alfa_beta(durum, derinlik)
        ozet = tasarruf(mm_ist, ab_ist)

        sonuc_alani.insert("end", "MINIMAX\n")
        sonuc_alani.insert("end", f"  Değer: {mm_deger}\n")
        sonuc_alani.insert("end", f"  En iyi hamle: {hamle_yazisi(mm_hamle, durum)}\n")
        sonuc_alani.insert("end", f"  Ziyaret edilen düğüm: {mm_ist['ziyaret_edilen']}\n")
        sonuc_alani.insert("end", f"  Değerlendirilen yaprak: {mm_ist['degerlendirilen_yaprak']}\n\n")

        sonuc_alani.insert("end", "ALFA-BETA\n")
        sonuc_alani.insert("end", f"  Değer: {ab_deger}\n")
        sonuc_alani.insert("end", f"  En iyi hamle: {hamle_yazisi(ab_hamle, durum)}\n")
        sonuc_alani.insert("end", f"  Ziyaret edilen düğüm: {ab_ist['ziyaret_edilen']}\n")
        sonuc_alani.insert("end", f"  Değerlendirilen yaprak: {ab_ist['degerlendirilen_yaprak']}\n")
        sonuc_alani.insert("end", f"  Budanan dal: {ab_ist['budanan_dal']}\n\n")

        sonuc_alani.insert("end", "TASARRUF\n")
        sonuc_alani.insert("end", f"  Düğüm: {ozet['tasarruf_dugum']} az (%{ozet['tasarruf_dugum_yuzde']})\n")
        sonuc_alani.insert("end", f"  Yaprak: {ozet['tasarruf_yaprak']} az (%{ozet['tasarruf_yaprak_yuzde']})\n\n")

        if mm_deger == ab_deger and mm_hamle == ab_hamle:
            sonuc_alani.insert("end", "İki algoritma aynı değeri ve aynı hamleyi buldu.")
        else:
            sonuc_alani.insert("end", "Dikkat: iki algoritmanın sonucu farklı çıktı.")

    ttk.Button(sol, text="Hesapla", command=hesapla).pack(anchor="w", pady=8)
    sonuc_alani.pack(fill="both", expand=True)

def kural_sekmesi_kur(cerceve):
    sol = ttk.Frame(cerceve)
    sol.pack(side="left", anchor="n")
    sag = ttk.Frame(cerceve)
    sag.pack(side="right", fill="both", expand=True)

    ttk.Label(sol, text="Yaş:").pack(anchor="w")
    yas_kutusu = ttk.Entry(sol)
    yas_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Ateş (°C):").pack(anchor="w")
    ates_kutusu = ttk.Entry(sol)
    ates_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Lökosit (bin/µL):").pack(anchor="w")
    lokosit_kutusu = ttk.Entry(sol)
    lokosit_kutusu.pack(anchor="w")
    ttk.Label(sol, text="Tansiyon:").pack(anchor="w")
    tansiyon_listesi = ttk.Combobox(sol, values=["dusuk", "normal", "yuksek"], state="readonly")
    tansiyon_listesi.current(1)
    tansiyon_listesi.pack(anchor="w")
    ttk.Label(sol, text="Göğüs ağrısı:").pack(anchor="w")
    gogus_listesi = ttk.Combobox(sol, values=["yok", "baski", "batici"], state="readonly")
    gogus_listesi.current(0)
    gogus_listesi.pack(anchor="w")
    ttk.Label(sol, text="Nefes darlığı:").pack(anchor="w")
    nefes_listesi = ttk.Combobox(sol, values=["yok", "var"], state="readonly")
    nefes_listesi.current(0)
    nefes_listesi.pack(anchor="w")
    ttk.Label(sol, text="Troponin:").pack(anchor="w")
    troponin_listesi = ttk.Combobox(sol, values=["negatif", "pozitif"], state="readonly")
    troponin_listesi.current(0)
    troponin_listesi.pack(anchor="w")
    aciklama_alani = tk.Text(sag, height=30, width=70, wrap="word")

    def teshis_et():
        aciklama_alani.delete("1.0", "end")
        if ileri_zincirleme is None:
            aciklama_alani.insert("end", "Çıkarım modülü yüklenemedi")
            return
        try:
            olgular = {
                "yas": int(yas_kutusu.get()),
                "ates": float(ates_kutusu.get()),
                "lokosit": float(lokosit_kutusu.get()),
                "tansiyon": tansiyon_listesi.get(),
                "gogus_agrisi": gogus_listesi.get(),
                "nefes_darligi": nefes_listesi.get(),
                "troponin": troponin_listesi.get(),
            }
        except ValueError:
            aciklama_alani.insert("end", "Lütfen yaş, ateş ve lökosit için sayı girin")
            return

        sonuc = ileri_zincirleme(olgular, KURALLAR)
        aciklama_alani.insert("end", "Girilen olgular:\n")
        for nesne, deger in olgular.items():
            aciklama_alani.insert("end", f"  {yuklem(nesne, deger)}\n")

        if not sonuc.adimlar:
            aciklama_alani.insert("end", "\nHiçbir kural ateşlenmedi, ön tanı çıkarılamadı.\n")
            return

        aciklama_alani.insert("end", "\nÇıkarılan olgular:\n")
        for nesne, deger in sonuc.olgular.items():
            if nesne not in olgular:
                aciklama_alani.insert("end", f"  {yuklem(nesne, deger)}\n")

        aciklama_alani.insert("end", "\nNeden bu karar verildi?\n")
        try:
            for cumle in acikla(sonuc):
                aciklama_alani.insert("end", f"  {cumle}\n")
        except NotImplementedError:
            for sira, adim in enumerate(sonuc.adimlar, start=1):
                nesne, deger = adim.yeni_olgu
                aciklama_alani.insert("end", f"{sira}. {adim.kural.ad} ateşlendi: {adim.kural.aciklama}\n")
                for n, d in adim.kullanilan_olgular.items():
                    aciklama_alani.insert("end", f"     kullanılan: {yuklem(n, d)}\n")
                aciklama_alani.insert("end", f"     sonuç: {yuklem(nesne, deger)}\n")
                if adim.cakisan_kurallar:
                    adlar = ", ".join(k.ad for k in adim.cakisan_kurallar)
                    aciklama_alani.insert("end", f"     çakışan, seçilmeyen kurallar: {adlar}\n")

    ttk.Button(sol, text="Teşhis Et", command=teshis_et).pack(anchor="w", pady=8)
    aciklama_alani.pack(fill="both", expand=True)

def arama_sekmesi_kur(cerceve):
    graf = None
    if ornek_sehir is not None:
        try:
            graf = ornek_sehir()
        except NotImplementedError:
            graf = None
    dugum_adlari = sorted(graf.dugumler) if graf else []
    algoritma_adlari = ["BFS", "DFS", "UCS", "Greedy", "A*"]
    sonuclar = []

    sol = ttk.Frame(cerceve)
    sol.pack(side="left", fill="both", expand=True)
    sag = ttk.Frame(cerceve)
    sag.pack(side="right", anchor="n")

    ttk.Label(sol, text="Başlangıç düğümü:").pack(anchor="w")
    baslangic_listesi = ttk.Combobox(sol, values=dugum_adlari, state="readonly", width=30)
    baslangic_listesi.pack(anchor="w")
    ttk.Label(sol, text="Hedef düğüm:").pack(anchor="w")
    hedef_listesi = ttk.Combobox(sol, values=dugum_adlari, state="readonly", width=30)
    hedef_listesi.pack(anchor="w")

    durum_yazisi = ttk.Label(sol, text="")
    kolonlar = ("algoritma", "yol", "maliyet", "genisletilen", "sure")
    basliklar = ("Algoritma", "Yol", "Maliyet (km)", "Genişletilen", "Süre (ms)")
    tablo = ttk.Treeview(sol, columns=kolonlar, show="headings", height=5)
    for kolon, baslik in zip(kolonlar, basliklar):
        tablo.heading(kolon, text=baslik)
        tablo.column(kolon, width=70)
    tablo.column("yol", width=180)
    algoritma_listesi = ttk.Combobox(sol, values=algoritma_adlari, state="readonly", width=12)
    algoritma_listesi.current(4)
    adim_alani = tk.Text(sol, height=12, width=60)
    harita = tk.Canvas(sag, width=560, height=420, bg="white")

    def konum(ad):
        x, y = graf.dugumler[ad]
        return 40 + 40 * x, 400 - 37 * y

    def haritayi_ciz(yol=None):
        harita.delete("all")
        if graf is None:
            harita.create_text(280, 210, text="Harita yüklenemedi")
            return
        for a in graf.kenarlar:
            for b, maliyet in graf.kenarlar[a].items():
                if a < b:
                    x1, y1 = konum(a)
                    x2, y2 = konum(b)
                    harita.create_line(x1, y1, x2, y2, fill="gray")
                    harita.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=str(maliyet), fill="#555555")
        if yol:
            for a, b in zip(yol, yol[1:]):
                x1, y1 = konum(a)
                x2, y2 = konum(b)
                harita.create_line(x1, y1, x2, y2, fill="orange", width=4)
        for ad in graf.dugumler:
            x, y = konum(ad)
            if ad in ISTASYONLAR:
                renk = "royalblue"
            elif ad in HASTANELER:
                renk = "crimson"
            else:
                renk = "gray"
            harita.create_oval(x - 7, y - 7, x + 7, y + 7, fill=renk)
            harita.create_text(x, y - 16, text=ad, font=("Arial", 8))

    def adimlari_goster(olay=None):
        adim_alani.delete("1.0", "end")
        secim = algoritma_listesi.current()
        if not sonuclar or secim < 0:
            return
        haritayi_ciz(sonuclar[secim].yol)
        for sira, adim in enumerate(sonuclar[secim].adimlar, start=1):
            adim_alani.insert("end", f"{sira}. genişletilen: {adim.genisletilen}\n")
            adim_alani.insert("end", f"   OPEN: {adim.open_listesi}\n")
            adim_alani.insert("end", f"   CLOSED: {adim.closed_listesi}\n")

    def karsilastir():
        for satir in tablo.get_children():
            tablo.delete(satir)
        if graf is None:
            durum_yazisi.config(text="Harita ya da arama modülü yüklenemedi")
            return
        baslangic = baslangic_listesi.get()
        hedef = hedef_listesi.get()
        if baslangic == "" or hedef == "":
            durum_yazisi.config(text="Önce başlangıç ve hedef düğümü seçin")
            return
        durum_yazisi.config(text="")
        sonuclar.clear()
        sonuclar.extend(hepsini_calistir(graf, baslangic, hedef))
        for algoritma, yol, maliyet, genisletilen, sure in tablo_satirlari(sonuclar):
            yol_yazisi = " > ".join(yol) if yol else "yol yok"
            tablo.insert("", "end", values=(algoritma, yol_yazisi, f"{maliyet:.2f}", genisletilen, f"{sure:.3f}"))
        adimlari_goster()

    ttk.Button(sol, text="Karşılaştır", command=karsilastir).pack(anchor="w")
    durum_yazisi.pack(anchor="w")
    tablo.pack(fill="x")
    ttk.Label(sol, text="OPEN/CLOSED adımları ve rota için algoritma:").pack(anchor="w")
    algoritma_listesi.pack(anchor="w")
    adim_alani.pack(fill="both", expand=True)
    ttk.Label(sag, text="Mavi: istasyon   Kırmızı: hastane   Gri: kavşak").pack()
    harita.pack()
    algoritma_listesi.bind("<<ComboboxSelected>>", adimlari_goster)
    haritayi_ciz()

def ana_pencere():
    pencere = tk.Tk()
    pencere.title("Akıllı Hastane ve Otonom Acil Müdahale Sistemi")
    pencere.geometry("1100x720")
    sekmeler = ttk.Notebook(pencere)
    for ad in SEKMELER:
        cerceve = ttk.Frame(sekmeler, padding=12)
        if ad == "Bulanık Triyaj":
            bulanik_sekmesi_kur(cerceve)
        elif ad == "Senaryo":
            senaryo_sekmesi_kur(cerceve)
        elif ad == "Kaynak Oyunu":
            kaynak_sekmesi_kur(cerceve)
        elif ad == "Kural Tabanı":
            kural_sekmesi_kur(cerceve)
        elif ad == "Arama":
            arama_sekmesi_kur(cerceve)
        sekmeler.add(cerceve, text=ad)
    sekmeler.pack(fill="both", expand=True)
    return pencere


if __name__ == "__main__":
    ana_pencere().mainloop()
