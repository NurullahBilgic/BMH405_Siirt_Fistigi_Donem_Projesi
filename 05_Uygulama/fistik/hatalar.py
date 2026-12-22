"""Arayüz sözleşmesindeki hata kodları (bkz. 02_Spesifikasyon/11_Arayuz_Sozlesmesi.md §4)."""

HTTP_DURUMLARI = {
    # 400 – geçersiz girdi
    "GECERSIZ_ISTEK": 400, "GECERSIZ_TCKN": 400, "GECERSIZ_IBAN": 400,
    "GECERSIZ_TARTIM": 400, "GECERSIZ_KALITE": 400, "GECERSIZ_FIYAT": 400,
    "GECERSIZ_TUTAR": 400, "GEREKCE_ZORUNLU": 400, "GECERSIZ_PARAMETRE": 400,
    # 401 / 403 – kimlik ve yetki
    "KIMLIK_YOK": 401, "GIRIS_HATALI": 401, "YETKISIZ": 403, "DORT_GOZ_IHLALI": 403,
    # 404
    "BULUNAMADI": 404,
    # 409 – iş kuralı çatışmaları
    "MUKERRER_URETICI": 409, "URETICI_PASIF": 409, "DURUM_GECERSIZ": 409,
    "YETERSIZ_STOK": 409, "DEPO_KAPASITESI_ASILDI": 409, "IBAN_YOK": 409,
    "NAKIT_LIMIT_ASILDI": 409, "ODENECEK_TESLIMAT_YOK": 409,
    "TESLIMAT_BASKA_URETICININ": 409, "FIYAT_SIRASI_GECERSIZ": 409,
    # 429 – çok sayıda hatalı giriş
    "GIRIS_KILITLI": 429,
}


class IsKuraliHatasi(Exception):
    def __init__(self, kod: str, mesaj: str):
        super().__init__(mesaj)
        self.kod = kod
        self.mesaj = mesaj

    @property
    def http(self) -> int:
        return HTTP_DURUMLARI.get(self.kod, 400)
