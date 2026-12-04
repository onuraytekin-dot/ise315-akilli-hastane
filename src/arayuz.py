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
    ttk.Label(cerceve, text="Yoğun bakım yatağı sayısı:").pack()
    yatak_kutusu = ttk.Entry(cerceve)
    yatak_kutusu.pack()
    ttk.Label(cerceve, text="Ameliyathane sayısı:").pack()
    ameliyathane_kutusu = ttk.Entry(cerceve)
    ameliyathane_kutusu.pack()
    ttk.Label(cerceve, text="Arama derinliği:").pack()
    derinlik_kutusu = ttk.Entry(cerceve)
    derinlik_kutusu.pack()
    sonuc_yazisi = ttk.Label(cerceve, text="Sonuç: -")

    def calistir():
        try:
            yatak = int(yatak_kutusu.get())
            ameliyathane = int(ameliyathane_kutusu.get())
            derinlik = int(derinlik_kutusu.get())
            sonuc_yazisi.config(text="Sonuç: Minimax ve Alfa-Beta (örnek değer)")
        except ValueError:
            sonuc_yazisi.config(text="Lütfen üç kutuya da tam sayı girin")

    ttk.Button(cerceve, text="Çalıştır", command=calistir).pack()
    sonuc_yazisi.pack()


def kural_sekmesi_kur(cerceve):
    ttk.Label(cerceve, text="Yaş:").pack()
    yas_kutusu = ttk.Entry(cerceve)
    yas_kutusu.pack()
    ttk.Label(cerceve, text="Ateş (°C):").pack()
    ates_kutusu = ttk.Entry(cerceve)
    ates_kutusu.pack()
    ttk.Label(cerceve, text="Lökosit (bin/µL):").pack()
    lokosit_kutusu = ttk.Entry(cerceve)
    lokosit_kutusu.pack()
    ttk.Label(cerceve, text="Tansiyon:").pack()
    tansiyon_listesi = ttk.Combobox(cerceve, values=["dusuk", "normal", "yuksek"], state="readonly")
    tansiyon_listesi.current(1)
    tansiyon_listesi.pack()
    ttk.Label(cerceve, text="Göğüs ağrısı:").pack()
    gogus_listesi = ttk.Combobox(cerceve, values=["yok", "baski", "batici"], state="readonly")
    gogus_listesi.current(0)
    gogus_listesi.pack()
    ttk.Label(cerceve, text="Nefes darlığı:").pack()
    nefes_listesi = ttk.Combobox(cerceve, values=["yok", "var"], state="readonly")
    nefes_listesi.current(0)
    nefes_listesi.pack()
    ttk.Label(cerceve, text="Troponin:").pack()
    troponin_listesi = ttk.Combobox(cerceve, values=["negatif", "pozitif"], state="readonly")
    troponin_listesi.current(0)
    troponin_listesi.pack()
    aciklama_alani = tk.Text(cerceve, height=12, width=80)

    def teshis_et():
        aciklama_alani.delete("1.0", "end")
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
            aciklama_alani.insert("end", "Girilen olgular:\n")
            for nesne, deger in olgular.items():
                aciklama_alani.insert("end", f"  {nesne}(hasta, {deger})\n")
            aciklama_alani.insert("end", "\nÖn tanı: (örnek değer)\n")
            aciklama_alani.insert("end", "Neden: çıkarım motoru bağlanınca adım adım açıklama burada görünecek")
        except ValueError:
            aciklama_alani.insert("end", "Lütfen yaş, ateş ve lökosit için sayı girin")

    ttk.Button(cerceve, text="Teşhis Et", command=teshis_et).pack()
    aciklama_alani.pack()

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
