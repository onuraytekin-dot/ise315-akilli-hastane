"""Bilgili (sezgisel) arama yöntemleri: Greedy Best-First, A*.

Sorumlu: Rol 4 (Bilgili Arama Algoritmaları Sorumlusu)

Hocanın Hafta 5 slaytlarına göre:
- Sezgisel fonksiyon h(n): n düğümünden hedefe kuş uçuşu mesafe (h_SLD); h(hedef) = 0.
- Greedy: f(n) = h(n).
- A*: f(n) = g(n) + h(n); g(n) başlangıçtan n'ye gerçek maliyet.
- h_SLD gerçek kalan maliyeti hiçbir zaman aşmadığı (underestimate) için A* optimaldir.
- Yol silme: aynı düğüme daha pahalı bir yoldan ulaşılırsa o yol atılır.
"""

import time

from .sonuc import AramaSonucu, Adim
from ..ortak.oncelik_kuyrugu import OncelikKuyrugu


def h_sld(graf, dugum, hedef):
    """Sezgisel fonksiyon: kuş uçuşu mesafe."""
    raise NotImplementedError("Rol 4")


def greedy(graf, baslangic, hedef):
    """Açgözlü En İyi Öncelikli Arama."""
    raise NotImplementedError("Rol 4")


def a_yildiz(graf, baslangic, hedef):
    """A* Algoritması."""
    raise NotImplementedError("Rol 4")
