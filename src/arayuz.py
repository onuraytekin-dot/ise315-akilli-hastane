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
from tkinter import ttk

SEKMELER = ("Arama", "Kaynak Oyunu", "Kural Tabanı", "Bulanık Triyaj", "Senaryo")
def bulanik_sekmesi_kur(cerceve):
    ttk.Label(cerceve, text="Sıcaklık:").pack()
    sicaklik_kutusu = ttk.Entry(cerceve)
    sicaklik_kutusu.pack()
    ttk.Label(cerceve, text="Nabız:").pack()
    nabiz_kutusu = ttk.Entry(cerceve)
    nabiz_kutusu.pack()
    ttk.Label(cerceve, text="Ağrı:").pack()
    agri_kutusu = ttk.Entry(cerceve)
    agri_kutusu.pack()
    def hesapla():
        try:
            sicaklik = float(sicaklik_kutusu.get())
            nabiz = float(nabiz_kutusu.get())
            agri = float(agri_kutusu.get())
            sonuc_yazisi.config(text="Aciliyet: 7.5 (örnek değer)")
        except ValueError:
            sonuc_yazisi.config(text="Lütfen üç kutuya da sayı girin")
    ttk.Button(cerceve, text="Hesapla", command=hesapla).pack()
    sonuc_yazisi = ttk.Label(cerceve, text="Aciliyet: -")
    sonuc_yazisi.pack()


def senaryo_sekmesi_kur(cerceve):
    sonuc_yazisi = ttk.Label(cerceve, text="Henüz senaryo üretilmedi")
    def senaryo_uret():
        sonuc_yazisi.config(text="Örnek senaryo: Hasta 45 yaşında, göğüs ağrısı var")
    ttk.Button(cerceve, text="Rastgele Senaryo", command=senaryo_uret).pack()
    sonuc_yazisi.pack()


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
