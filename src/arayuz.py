"""Arayüz (GUI).

Sorumlu: Rol 10 (Arayüz (GUI) & Entegrasyon / Test Sorumlusu)

Rubrik: Sistemin gerçek zamanlı çalışması, parametre girişleri ve grafiksel sunum.
Tkinter (Python standart kütüphanesi) kullanılır; ek kütüphane gerekmez.
Grafikler (şehir haritası ve rota, üyelik fonksiyonları, oyun ağacı) tkinter.Canvas üzerine çizilir.

Sekmeler (docs/mimari.md):
  1. Arama   2. Kaynak Oyunu   3. Kural Tabanı   4. Bulanık Triyaj   5. Senaryo
"""

import tkinter as tk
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
        ttk.Label(cerceve, text=f"{ad} sekmesi burada Ensar çalışıyor").pack(anchor="w")
        sekmeler.add(cerceve, text=ad)
    sekmeler.pack(fill="both", expand=True)
    return pencere


if __name__ == "__main__":
    ana_pencere().mainloop()
