"""Bulanıklaştırma: üçgen üyelik fonksiyonları ve dilsel değişkenler.

Sorumlu: Rol 9 (Bulanık Denetim & Matematiksel Modelleme)

Hafta 11 slaytı üçgen üyelik fonksiyonu:
    μ(x) = max{ min[ (x − x1) / (xt − x1), (x2 − x) / (x2 − xt) ], 0 }
x1: sol uç, xt: tepe noktası, x2: sağ uç.
Tanım aralığının ucundaki kümelerde tepe noktası uçla çakışır (x1 = xt veya xt = x2);
bu durumda ilgili kenarda üyelik 1 kabul edilir, sıfıra bölme yapılmaz.

Giriş değişkenleri: vücut sıcaklığı, nabız, ağrı seviyesi.
Çıkış değişkeni: aciliyet katsayısı (0–100).
"""


def ucgen(x, x1, xt, x2):
    """Üçgen üyelik derecesi."""
    # Sol kenar: x1'den xt'ye doğru yükselen kısım
    if xt == x1:
        sol = 1.0  # küme aralığın sol ucunda, sıfıra bölmemek için 1 alıyoruz
    else:
        sol = (x - x1) / (xt - x1)

    # Sağ kenar: xt'den x2'ye doğru azalan kısım
    if x2 == xt:
        sag = 1.0  # küme aralığın sağ ucunda, sıfıra bölmemek için 1 alıyoruz
    else:
        sag = (x2 - x) / (x2 - xt)

    # Hocanın formülü: max{ min[sol, sag], 0 }
    return max(min(sol, sag), 0.0)


# Küme parametreleri (x1, xt, x2).
# Uçtaki kümelerde tepe noktası aralığın ucunda (ör. normal: x1 = xt = 35).
# Komşu kümeler üst üste biniyor, böylece aralıkta üyeliği 0 olan boşluk kalmıyor.
DEGISKENLER = {
    # Vücut sıcaklığı (°C)
    "sicaklik": {
        "aralik": (35.0, 42.0),
        "kumeler": {
            "normal": (35.0, 35.0, 38.0),
            "hafif_ates": (37.0, 38.0, 39.0),
            "yuksek_ates": (38.0, 42.0, 42.0),
        },
    },
    # Nabız (atım/dakika)
    "nabiz": {
        "aralik": (40.0, 180.0),
        "kumeler": {
            "dusuk": (40.0, 40.0, 65.0),
            "normal": (50.0, 75.0, 100.0),
            "tasikardi": (90.0, 180.0, 180.0),
        },
    },
    # Ağrı seviyesi (0–10 ölçeği)
    "agri": {
        "aralik": (0.0, 10.0),
        "kumeler": {
            "hafif": (0.0, 0.0, 4.0),
            "orta": (2.0, 5.0, 8.0),
            "siddetli": (6.0, 10.0, 10.0),
        },
    },
}

# Çıkış: aciliyet katsayısı (0–100)
CIKIS = {
    "aralik": (0.0, 100.0),
    "kumeler": {
        "dusuk": (0.0, 0.0, 50.0),
        "orta": (25.0, 50.0, 75.0),
        "yuksek": (50.0, 100.0, 100.0),
    },
}


def bulaniklastir(degisken, x):
    """{küme_adı: üyelik_derecesi} döndürür."""
    sonuc = {}
    kumeler = DEGISKENLER[degisken]["kumeler"]
    for kume_adi in kumeler:
        x1, xt, x2 = kumeler[kume_adi]
        sonuc[kume_adi] = ucgen(x, x1, xt, x2)
    return sonuc
