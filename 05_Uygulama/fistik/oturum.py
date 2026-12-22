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
        self._hatalar: dict[str, tuple[int, float]] = {}
        self.hesaplar = self._hesaplari_yukle()

    def _hesaplari_yukle(self) -> dict:
        if not os.path.exists(self._dosya):
            return {}
        with open(self._dosya, encoding="utf-8") as f:
            hesaplar = json.load(f)
        return {k: h for k, h in hesaplar.items() if h.get("rol") in self._roller}

    def giris(self, kullanici, parola) -> dict:
        if not isinstance(kullanici, str) or not isinstance(parola, str) or not kullanici or not parola:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "'kullanici' ve 'sifre' alanları zorunludur")
        simdi = self._saat()
        with self._kilit:
            sayi, ilk = self._hatalar.get(kullanici, (0, simdi))
            if sayi >= AZAMI_HATA and simdi - ilk < KILIT_SURESI:
                raise IsKuraliHatasi("GIRIS_KILITLI", "Çok sayıda hatalı deneme; 5 dakika sonra tekrar deneyin")
        hesap = self.hesaplar.get(kullanici)
        dogru = hesap is not None and hmac.compare_digest(parola_ozeti(parola, hesap["tuz"]), hesap["ozet"])
        if hesap is None:
            parola_ozeti(parola, "00" * 16)
        with self._kilit:
            if not dogru:
                sayi, ilk = self._hatalar.get(kullanici, (0, simdi))
                if simdi - ilk >= KILIT_SURESI:
                    sayi, ilk = 0, simdi
                self._hatalar[kullanici] = (sayi + 1, ilk)
                raise IsKuraliHatasi("GIRIS_HATALI", "Kullanıcı adı veya şifre hatalı")
            self._hatalar.pop(kullanici, None)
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
