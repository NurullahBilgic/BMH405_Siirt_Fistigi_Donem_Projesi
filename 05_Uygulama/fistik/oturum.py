"""Kullanıcı hesapları, parola doğrulama ve oturumlar (ADR-016).

Parolalar düz metin saklanmaz: her hesap için rastgele tuz + PBKDF2-HMAC-SHA256 özeti tutulur.
Oturum anahtarı rastgele üretilir, yalnızca bellekte durur ve 8 saat sonra geçersizleşir.
Art arda 5 hatalı parola girilen hesap 5 dakika kilitlenir.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import threading
import time

from .hatalar import IsKuraliHatasi

TEKRAR = 200_000
OTURUM_SURESI = 8 * 60 * 60
AZAMI_HATA = 5
KILIT_SURESI = 5 * 60


def parola_ozeti(parola: str, tuz: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", parola.encode("utf-8"), bytes.fromhex(tuz), TEKRAR).hex()


def hesap_olustur(rol: str, parola: str) -> dict:
    tuz = secrets.token_hex(16)
    return {"rol": rol, "tuz": tuz, "ozet": parola_ozeti(parola, tuz)}


class Oturumlar:
    def __init__(self, hesap_dosyasi: str, roller: set, saat=time.time):
        self._dosya = hesap_dosyasi
        self._roller = roller
        self._saat = saat
        self._kilit = threading.Lock()
        self._oturumlar: dict[str, tuple[str, str, float]] = {}
        self._hatalar: dict[tuple[str, str], dict] = {}
        self.hesaplar = self._hesaplari_yukle()

    def _hesaplari_yukle(self) -> dict:
        if not os.path.exists(self._dosya):
            return {}
        with open(self._dosya, encoding="utf-8") as f:
            hesaplar = json.load(f)
        return {k: h for k, h in hesaplar.items() if h.get("rol") in self._roller}

    def _temizle(self, simdi):
        """Süresi dolan oturumları ve eski hatalı deneme kayıtlarını atar (bellek sınırsız büyümesin)."""
        for k in [k for k, o in self._oturumlar.items() if simdi >= o[2]]:
            del self._oturumlar[k]
        for k in [k for k, h in self._hatalar.items() if h["kilit_bitis"] <= simdi and simdi - h["son"] >= KILIT_SURESI]:
            del self._hatalar[k]

    def giris(self, kullanici, parola, istemci: str = "") -> dict:
        if not isinstance(kullanici, str) or not isinstance(parola, str) or not kullanici or not parola:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "'kullanici' ve 'sifre' alanları zorunludur")
        anahtar_h = (kullanici, istemci)      # kilit kullanıcı + istemci adresine göre: başkası hesabı kilitleyemez
        simdi = self._saat()
        with self._kilit:
            if len(self._hatalar) > 1000 or len(self._oturumlar) > 1000:
                self._temizle(simdi)
            h = self._hatalar.setdefault(anahtar_h, {"sayi": 0, "bekleyen": 0, "kilit_bitis": 0.0, "son": simdi})
            if h["kilit_bitis"] > simdi:
                raise IsKuraliHatasi("GIRIS_KILITLI", "Çok sayıda hatalı deneme; 5 dakika sonra tekrar deneyin")
            if h["sayi"] + h["bekleyen"] >= AZAMI_HATA:      # aynı anda gelen denemeler de sınıra sayılır
                raise IsKuraliHatasi("GIRIS_KILITLI", "Çok sayıda hatalı deneme; 5 dakika sonra tekrar deneyin")
            h["bekleyen"] += 1
        hesap = self.hesaplar.get(kullanici)
        dogru = hesap is not None and hmac.compare_digest(parola_ozeti(parola, hesap["tuz"]), hesap["ozet"])
        if hesap is None:
            parola_ozeti(parola, "00" * 16)       # olmayan kullanıcıda da aynı süre: kullanıcı adı sızmasın
        with self._kilit:
            h["bekleyen"] -= 1
            h["son"] = simdi
            if not dogru:
                h["sayi"] += 1
                if h["sayi"] >= AZAMI_HATA:
                    h["kilit_bitis"] = simdi + KILIT_SURESI
                    h["sayi"] = 0
                raise IsKuraliHatasi("GIRIS_HATALI", "Kullanıcı adı veya şifre hatalı")
            h["sayi"] = 0
            anahtar = secrets.token_urlsafe(32)
            self._oturumlar[anahtar] = (kullanici, hesap["rol"], simdi + OTURUM_SURESI)
        return {"anahtar": anahtar, "kullanici": kullanici, "rol": hesap["rol"], "sure_saniye": OTURUM_SURESI}

    def coz(self, anahtar: str):
        with self._kilit:
            o = self._oturumlar.get(anahtar)
            if o is None:
                return None
            if self._saat() >= o[2]:
                del self._oturumlar[anahtar]
                return None
            return o[0], o[1]

    def cikis(self, anahtar: str) -> None:
        with self._kilit:
            self._oturumlar.pop(anahtar, None)
