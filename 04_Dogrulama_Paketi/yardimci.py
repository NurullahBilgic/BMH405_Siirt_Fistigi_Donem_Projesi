"""Kara kutu test yardımcıları.

Bu dosya uygulamanın HİÇBİR modülünü içe aktarmaz. Testler sistemi yalnızca
arayüz sözleşmesi (HTTP/JSON) üzerinden görür (Hafta 5: kabul kriteri dışarıdan
gözlenebilir olmalıdır; Hafta 3: doğrulama paketi koddan bağımsızdır).
TCKN ve IBAN üreticileri de spesifikasyondan bağımsız olarak yeniden yazılmıştır.
"""
from __future__ import annotations

import itertools
import random
from decimal import Decimal

import requests

ROLLER = {
    "KANTAR": ("kantar.ali", "KANTAR"),
    "KALITE": ("kalite.ayse", "KALITE"),
    "YONETICI": ("mudur.hasan", "YONETICI"),
    "MUHASEBE": ("muhasebe.zeynep", "MUHASEBE"),
    "DEPO": ("depo.mehmet", "DEPO"),
}

_sayac = itertools.count(100000001)


def gecerli_tckn(taban: int | None = None) -> str:
    """Resmî algoritmaya uygun benzersiz TCKN üretir."""
    n = taban if taban is not None else next(_sayac)
    d = [int(c) for c in f"{n:09d}"[-9:]]
    if d[0] == 0:
        d[0] = 1
    d10 = ((d[0] + d[2] + d[4] + d[6] + d[8]) * 7 - (d[1] + d[3] + d[5] + d[7])) % 10
    d11 = (sum(d) + d10) % 10
    return "".join(map(str, d + [d10, d11]))


def gecersiz_tckn() -> str:
    t = gecerli_tckn()
    return t[:-1] + str((int(t[-1]) + 1) % 10)


def gecerli_iban(hesap: str | None = None) -> str:
    bban = hesap or "".join(random.choice("0123456789") for _ in range(22))
    sayisal = int(bban + "2927" + "00")  # T=29, R=27
    kontrol = 98 - sayisal % 97
    return f"TR{kontrol:02d}{bban}"


def D(x) -> Decimal:
    return Decimal(str(x))


class Yanit:
    def __init__(self, r: requests.Response):
        self.kod = r.status_code
        try:
            self.json = r.json()
        except ValueError:
            self.json = None

    @property
    def hata(self):
        return (self.json or {}).get("hata_kodu")

    def __repr__(self):
        return f"<Yanit {self.kod} {self.json}>"


class Istemci:
    def __init__(self, taban_url: str):
        self.url = taban_url.rstrip("/")
        self.s = requests.Session()

    def istek(self, yontem, yol, rol="YONETICI", govde=None, kullanici=None, basliksiz=False, **params):
        baslik = {}
        if not basliksiz:
            kul, r = ROLLER[rol]
            baslik = {"X-Kullanici": kullanici or kul, "X-Rol": r}
        r = self.s.request(yontem, self.url + yol, json=govde, headers=baslik, params=params or None,
                           timeout=10)
        return Yanit(r)

    def sifirla(self):
        """Temiz başlangıç. conftest bunu sınanan sisteme göre (sıfırlama uç noktası ya da yeniden başlatma)
        değiştirir; tek başına kullanıldığında /_test/sifirla çağırır."""
        r = self.post("/_test/sifirla", basliksiz=True)
        assert r.kod == 200, "Test modu (/_test/sifirla) açık olmalı"

    def get(self, yol, rol="YONETICI", **kw):
        return self.istek("GET", yol, rol, **kw)

    def post(self, yol, govde=None, rol="YONETICI", **kw):
        return self.istek("POST", yol, rol, govde, **kw)

    # ---------------------------------------------------------------- akış kısayolları
    def uretici(self, iban=True, **ek):
        g = {"tckn": gecerli_tckn(), "ad": "Mehmet", "soyad": "Kaya", "koy_ilce": "Kurtalan"}
        if iban:
            g["iban"] = gecerli_iban()
        g.update(ek)
        r = self.post("/ureticiler", g, rol="KANTAR")
        assert r.kod == 201, r
        return r.json

    def fiyat(self, tarih="2026-09-15", sinif="1", fiyat="450.00", gecerlilik=None):
        g = {"tarih": tarih, "sinif": sinif, "fiyat": fiyat}
        if gecerlilik:
            g["gecerlilik_baslangic"] = gecerlilik
        r = self.post("/fiyatlar", g, rol="YONETICI")
        assert r.kod == 201, r
        return r.json

    def tartilmis_teslimat(self, uretici_id, brut="12500", dara="8000", cuval=0,
                           brut_zaman="2026-09-15T09:00:00+03:00", dara_zaman=None):
        t = self.post("/teslimatlar", {"uretici_id": uretici_id, "plaka": "56 AB 123",
                                       "zaman": brut_zaman}, rol="KANTAR")
        assert t.kod == 201, t
        tid = t.json["id"]
        r = self.post(f"/teslimatlar/{tid}/brut-tartim", {"kg": brut, "zaman": brut_zaman}, rol="KANTAR")
        assert r.kod == 200, r
        r = self.post(f"/teslimatlar/{tid}/dara-tartim",
                      {"kg": dara, "cuval_adedi": cuval, "zaman": dara_zaman or brut_zaman}, rol="KANTAR")
        assert r.kod == 200, r
        return r.json

    def kalite(self, tid, nem="6.0", ym="0.0", kapali="5.0", afl=False, kullanici=None):
        return self.post(f"/teslimatlar/{tid}/kalite",
                         {"nem": nem, "yabanci_madde": ym, "kapali_oran": kapali,
                          "aflatoksin_supheli": afl}, rol="KALITE", kullanici=kullanici)

    def onayli_teslimat(self, uretici_id, brut="12500", dara="8000", nem="6.0", ym="0.0", kapali="5.0",
                        brut_zaman="2026-09-15T09:00:00+03:00"):
        t = self.tartilmis_teslimat(uretici_id, brut, dara, brut_zaman=brut_zaman)
        r = self.kalite(t["id"], nem, ym, kapali)
        assert r.json["durum"] == "FIYATLANDI", r
        r = self.post(f"/teslimatlar/{t['id']}/onay", rol="YONETICI")
        assert r.kod == 200, r
        return r.json
