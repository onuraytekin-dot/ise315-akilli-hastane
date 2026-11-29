"""Bulanıklaştırma: üçgen üyelik fonksiyonları ve dilsel değişkenler.

Sorumlu: Rol 9 (Bulanık Denetim & Matematiksel Modelleme)

Hocanın Hafta 11 slaytındaki üçgen üyelik fonksiyonu:
    μ(x) = max{ min[ (x − x1) / (xt − x1), (x2 − x) / (x2 − xt) ], 0 }
x1: sol uç, xt: tepe noktası, x2: sağ uç.
Tanım aralığının ucundaki kümelerde tepe noktası uçla çakışır (x1 = xt veya xt = x2);
bu durumda ilgili kenarda üyelik 1 kabul edilir, sıfıra bölme yapılmaz.

Giriş değişkenleri (ister): vücut sıcaklığı, nabız, ağrı seviyesi.
Çıkış değişkeni: aciliyet katsayısı (0–100).
"""


def ucgen(x, x1, xt, x2):
    """Üçgen üyelik derecesi."""
    raise NotImplementedError("Rol 9")


# Rol 9: Küme parametreleri (x1, xt, x2) buraya yazılacak.
DEGISKENLER = {
    "sicaklik": {"aralik": (35.0, 42.0), "kumeler": {"normal": None, "hafif_ates": None, "yuksek_ates": None}},
    "nabiz": {"aralik": (40.0, 180.0), "kumeler": {"dusuk": None, "normal": None, "tasikardi": None}},
    "agri": {"aralik": (0.0, 10.0), "kumeler": {"hafif": None, "orta": None, "siddetli": None}},
}

CIKIS = {"aralik": (0.0, 100.0), "kumeler": {"dusuk": None, "orta": None, "yuksek": None}}


def bulaniklastir(degisken, x):
    """{küme_adı: üyelik_derecesi} döndürür."""
    raise NotImplementedError("Rol 9")
