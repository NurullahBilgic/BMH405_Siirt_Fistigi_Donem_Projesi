"""02_Spesifikasyon/openapi.yaml dosyasını üretir ve iki yönlü denetler:
(1) sözleşmedeki her uç nokta uygulamada var mı, (2) uygulamadaki her uç nokta sözleşmede var mı,
(3) üretilen belge OpenAPI 3.0 şemasına uygun mu (openapi-spec-validator).
Çalıştırma: python araclar/openapi_uret.py"""
import os
import sys

import yaml

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "05_Uygulama"))

ROLLER = ["KANTAR", "KALITE", "YONETICI", "MUHASEBE", "DEPO"]
HATA_KODLARI = ["GECERSIZ_ISTEK", "GECERSIZ_TCKN", "GECERSIZ_IBAN", "GECERSIZ_TARTIM", "GECERSIZ_KALITE",
                "GECERSIZ_FIYAT", "GECERSIZ_TUTAR", "GEREKCE_ZORUNLU", "GECERSIZ_PARAMETRE", "KIMLIK_YOK", "GIRIS_HATALI", "GIRIS_KILITLI",
                "YETKISIZ", "DORT_GOZ_IHLALI", "BULUNAMADI", "MUKERRER_URETICI", "URETICI_PASIF",
                "DURUM_GECERSIZ", "FIYAT_SIRASI_GECERSIZ", "DEPO_KAPASITESI_ASILDI", "YETERSIZ_STOK",
                "IBAN_YOK", "NAKIT_LIMIT_ASILDI", "ODENECEK_TESLIMAT_YOK", "TESLIMAT_BASKA_URETICININ"]
TES_DURUM = ["ACIK", "BRUT_TARTILDI", "TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI", "ONAYLANDI", "ODEMEDE",
             "ODENDI", "REDDEDILDI", "IPTAL"]
ODE_DURUM = ["HAZIRLANDI", "ONAYLANDI", "GONDERILDI", "BASARISIZ", "TAMAMLANDI", "IPTAL"]

def ref(ad):
    return {"$ref": f"#/components/schemas/{ad}"}


ond = {"$ref": "#/components/schemas/Ondalik"}
zmn = {"$ref": "#/components/schemas/Zaman"}


def nesne(zorunlu, **alanlar):
    s = {"type": "object", "properties": alanlar}
    if zorunlu:
        s["required"] = zorunlu
    return s


def kesin(zorunlu, **alanlar):
    """Yanıt şeması: alan listesi tam olmalı (fazla alan = sözleşme ile kod arasında sapma)."""
    s = nesne(zorunlu, **alanlar)
    s["additionalProperties"] = False
    return s


nzmn = {"type": "string", "format": "date-time", "nullable": True}
nond = {"type": "string", "pattern": r"^-?\d+(\.\d+)?$", "nullable": True,
        "description": "Ondalık (yanıtta metin) ya da henüz hesaplanmadıysa null"}
nstr = {"type": "string", "nullable": True}


SEMALAR = {
    "Ondalik": {"description": "Ondalık sayı. Yanıtta her zaman metin ('436500.00'); istekte sayı ya da metin.",
                "oneOf": [{"type": "string", "pattern": r"^-?\d+([.,]\d+)?$"}, {"type": "number"}]},
    "Zaman": {"type": "string", "format": "date-time",
              "description": "ISO-8601; saat dilimi yoksa +03:00 (Europe/Istanbul) kabul edilir"},
    "Hata": kesin(["hata_kodu", "mesaj"], hata_kodu={"type": "string", "enum": HATA_KODLARI},
                  mesaj={"type": "string"}),
    "Uretici": kesin(["id", "tckn", "ad", "soyad", "durum"], id={"type": "integer"},
                     tckn={"type": "string", "pattern": r"^[1-9]\d{10}$"}, ad={"type": "string"},
                     soyad={"type": "string"}, telefon={"type": "string", "nullable": True},
                     koy_ilce={"type": "string", "nullable": True},
                     iban={"type": "string", "nullable": True, "pattern": r"^TR\d{24}$"},
                     cks_no={"type": "string", "nullable": True}, kooperatif_ortagi={"type": "boolean"},
                     durum={"type": "string", "enum": ["AKTIF", "PASIF"]}, kayit_zamani=zmn),
    "UreticiGirdi": nesne(["tckn", "ad", "soyad"], tckn={"type": "string"}, ad={"type": "string"},
                          soyad={"type": "string"}, telefon={"type": "string"}, koy_ilce={"type": "string"},
                          iban={"type": "string"}, cks_no={"type": "string"},
                          kooperatif_ortagi={"type": "boolean"}, zaman=zmn),
    "UreticiGuncelle": nesne(None, durum={"type": "string", "enum": ["AKTIF", "PASIF"]},
                             iban={"type": "string", "nullable": True}, telefon={"type": "string"},
                             koy_ilce={"type": "string"}, cks_no={"type": "string"},
                             kooperatif_ortagi={"type": "boolean"}),
    "Teslimat": kesin(["id", "fis_no", "uretici_id", "durum"], id={"type": "integer"},
                      fis_no={"type": "string", "pattern": r"^T-\d{4}-\d{6}$"}, uretici_id={"type": "integer"},
                      plaka={"type": "string", "nullable": True},
                      durum={"type": "string", "enum": TES_DURUM}, acilis_zamani=zmn,
                      brut_kg=nond, brut_zamani=nzmn, dara_kg=nond, dara_zamani=nzmn,
                      cuval_adedi={"type": "integer", "nullable": True}, net_kg=nond,
                      kalite={"type": "object", "nullable": True}, kalite_giren={"type": "string", "nullable": True},
                      sinif={"type": "string", "enum": ["1", "2", "3", "RED", None], "nullable": True},
                      red_nedenleri={"type": "array", "items": {"type": "string"}},
                      kesinti_orani=nond, fire_kg=nond, odemeye_esas_kg=nond,
                      fiyat_id={"type": "integer", "nullable": True},
                      birim_fiyat=nond, tutar=nond, onaylayan={"type": "string", "nullable": True}, onay_zamani=nzmn,
                      odeme_id={"type": "integer", "nullable": True},
                      iptal_gerekcesi={"type": "string", "nullable": True}),
    "FiyatGirdi": nesne(["tarih", "sinif", "fiyat"], tarih={"type": "string", "format": "date"},
                        sinif={"type": "string", "enum": ["1", "2", "3"]}, fiyat=ond, gecerlilik_baslangic=zmn,
                        zaman=zmn),
    "Fiyat": kesin(["id", "tarih", "sinif", "fiyat", "gecerlilik"], id={"type": "integer"},
                   sira={"type": "integer"}, tarih={"type": "string", "format": "date"},
                   sinif={"type": "string", "enum": ["1", "2", "3"]}, fiyat=ond,
                   gecerlilik=zmn, giren={"type": "string"}, giris_zamani=zmn),
    "Odeme": kesin(["id", "makbuz_no", "uretici_id", "durum", "brut_tutar", "kesintiler", "odenecek_tutar"],
                   id={"type": "integer"}, makbuz_no={"type": "string", "pattern": r"^M-\d{4}-\d{6}$"},
                   uretici_id={"type": "integer"}, durum={"type": "string", "enum": ODE_DURUM},
                   yontem={"type": "string", "enum": ["HAVALE", "NAKIT", "MAHSUP"]}, iban=nstr,
                   teslimat_idler={"type": "array", "items": {"type": "integer"}}, brut_tutar=ond,
                   kesintiler=kesin(["stopaj", "borsa_tescil", "sgk"], stopaj=ond, borsa_tescil=ond, sgk=ond),
                   toplam_kesinti=ond, net_hak_edis=ond,
                   avans_mahsuplari={"type": "array", "items": kesin(["avans_id", "tutar"],
                                                                     avans_id={"type": "integer"}, tutar=ond)},
                   avans_mahsup_toplam=ond, odenecek_tutar=ond, hazirlayan={"type": "string"},
                   hazirlanma_zamani=zmn, onaylayan=nstr, sonuc_aciklamasi=nstr),
    "Ekstre": kesin(["uretici", "teslimatlar", "kalan_avans_borcu"], uretici=ref("Uretici"),
                    teslimatlar={"type": "array", "items": ref("Teslimat")},
                    avanslar={"type": "array", "items": {"type": "object"}},
                    odemeler={"type": "array", "items": ref("Odeme")}, toplam_hak_edis=ond, toplam_avans=ond,
                    kalan_avans_borcu=ond, ayrilmis_avans_mahsubu=ond, acik_avans_bakiyesi=ond, toplam_odenen=ond),
    "Stok": kesin(["siniflar", "toplam_kg", "kapasite_kg", "doluluk_yuzde"],
                  siniflar={"type": "object", "additionalProperties": ond}, toplam_kg=ond, kapasite_kg=ond,
                  doluluk_yuzde=ond),
    "Serbest": {"type": "object", "additionalProperties": True},
}


def islem(ozet, roller, govde=None, yanit="Serbest", kod="200", kural="", hatalar=(), sorgu=(), zorunlu_sorgu=()):
    o = {"summary": ozet, "description": (f"Yetkili roller: {', '.join(roller)}. " if roller else "")
         + (f"İş kuralı: {kural}." if kural else ""),
         "responses": {kod: {"description": "Başarılı", "content": {"application/json": {"schema": ref(yanit)}}}}}
    if govde:
        o["requestBody"] = {"required": True, "content": {"application/json": {
            "schema": ref(govde) if isinstance(govde, str) else govde}}}
    for h in sorted(set(hatalar) | {"401", "403"} if roller else set(hatalar)):
        o["responses"][h] = {"$ref": f"#/components/responses/H{h}"}
    if sorgu:
        o["parameters"] = [{"name": s, "in": "query", "required": False, "schema": {"type": "string"}} for s in sorgu]
    if zorunlu_sorgu:
        o.setdefault("parameters", []).extend({"name": s, "in": "query", "required": True, "schema": {
            "type": "string", "format": "date"}} for s in zorunlu_sorgu)
    return o


H = ROLLER
YOLLAR = {
    "/saglik": {"get": islem("Sağlık denetimi", None)},
    "/parametreler": {"get": islem("Parametreleri oku", H),
                      "put": islem("Parametreleri güncelle", ["YONETICI"], "Serbest", kural="ADR-004, KK-47",
                                   hatalar=["400"])},
    "/ureticiler": {"post": islem("Üretici kaydet", ["KANTAR", "YONETICI", "MUHASEBE"], "UreticiGirdi", "Uretici",
                                  "201", "U1–U4", ["400", "409"]),
                    "get": islem("Üreticileri listele", H)},
    "/ureticiler/{uid}": {"get": islem("Üretici getir", H, yanit="Uretici", hatalar=["404"]),
                          "patch": islem("Üretici güncelle / pasife al", ["KANTAR", "YONETICI", "MUHASEBE"],
                                         "UreticiGuncelle", "Uretici", kural="U1, U4, U5, G4", hatalar=["400", "404"])},
    "/ureticiler/{uid}/ekstre": {"get": islem("Üretici ekstresi", H, yanit="Ekstre", kural="R2", hatalar=["404"])},
    "/fiyatlar": {"post": islem("Günlük fiyat gir (yeni sürüm)", ["YONETICI"], "FiyatGirdi", "Fiyat", "201",
                                "F1–F3", ["400", "409"]),
                  "get": islem("Fiyatları listele", H, sorgu=["tarih"])},
    "/teslimatlar": {"post": islem("Teslimat aç", ["KANTAR"], nesne(["uretici_id"], uretici_id={"type": "integer"},
                                   plaka={"type": "string"}, zaman=zmn), "Teslimat", "201", "K1, U5",
                                   ["400", "404", "409"]),
                     "get": islem("Teslimatları listele", H, sorgu=["uretici_id", "durum", "tarih"])},
    "/teslimatlar/{tid}": {"get": islem("Teslimat getir", H, yanit="Teslimat", hatalar=["404"])},
    "/ureticiler/{uid}/gecmis": {"get": islem("Üreticinin denetim izi (kayıt, durum, IBAN ve diğer alan değişiklikleri)", H,
                                               kural="G4", hatalar=["404"])},
    "/teslimatlar/{tid}/gecmis": {"get": islem("Teslimatın denetim izi", H, kural="G4", hatalar=["404"])},
    "/teslimatlar/{tid}/brut-tartim": {"post": islem("Brüt tartım", ["KANTAR"], nesne(["kg"], kg=ond, zaman=zmn),
                                                     "Teslimat", kural="K2, K4", hatalar=["400", "404", "409"])},
    "/teslimatlar/{tid}/dara-tartim": {"post": islem("Dara tartımı", ["KANTAR"],
                                                     nesne(["kg"], kg=ond, cuval_adedi={"type": "integer"}, zaman=zmn),
                                                     "Teslimat", kural="K2–K4", hatalar=["400", "404", "409"])},
    "/teslimatlar/{tid}/kalite": {"post": islem("Kalite sonucu", ["KALITE"], nesne(
        ["nem", "yabanci_madde", "kapali_oran", "aflatoksin_supheli"], nem=ond, yabanci_madde=ond, kapali_oran=ond,
        aflatoksin_supheli={"type": "boolean"}, zaman=zmn), "Teslimat", kural="Q1–Q5, F2",
        hatalar=["400", "404", "409"])},
    "/teslimatlar/{tid}/onay": {"post": islem("Teslimatı onayla", ["YONETICI"], yanit="Teslimat",
                                              kural="O1, S1, S2", hatalar=["404", "409"])},
    "/teslimatlar/{tid}/iptal": {"post": islem("Teslimatı iptal et", ["KANTAR", "YONETICI"],
                                               nesne(["gerekce"], gerekce={"type": "string"}), "Teslimat",
                                               kural="I1, I2", hatalar=["400", "404", "409"])},
    "/avanslar": {"post": islem("Avans ver", ["MUHASEBE"], nesne(["uretici_id", "tutar"], uretici_id={
        "type": "integer"}, tutar=ond, aciklama={"type": "string"}, zaman=zmn), kod="201", kural="A1",
        hatalar=["400", "404", "409"])},
    "/odemeler": {"post": islem("Ödeme hazırla", ["MUHASEBE"], nesne(["uretici_id", "yontem"], uretici_id={
        "type": "integer"}, yontem={"type": "string", "enum": ["HAVALE", "NAKIT"]},
        teslimat_idler={"type": "array", "items": {"type": "integer"}}), "Odeme", "201", "P1, P2, A2, D1",
        ["400", "404", "409"]),
                  "get": islem("Ödemeleri listele (yeniden eskiye)", H, kural="KK-63", sorgu=["uretici_id", "durum"])},
    "/odemeler/{oid}": {"get": islem("Ödeme getir", H, yanit="Odeme", hatalar=["404"])},
    "/odemeler/{oid}/onay": {"post": islem("Ödemeyi onayla", ["YONETICI"], yanit="Odeme", kural="P3",
                                           hatalar=["404", "409"])},
    "/odemeler/{oid}/gonder": {"post": islem("Bankaya gönderildi", ["MUHASEBE"], yanit="Odeme", kural="P3",
                                             hatalar=["404", "409"])},
    "/odemeler/{oid}/sonuc": {"post": islem("Banka sonucu", ["MUHASEBE"], nesne(["basarili"], basarili={
        "type": "boolean"}, aciklama={"type": "string"}), "Odeme", kural="P3, P4", hatalar=["400", "404", "409"])},
    "/odemeler/{oid}/iptal": {"post": islem("Ödemeyi iptal et", ["YONETICI", "MUHASEBE"], yanit="Odeme",
                                            kural="P4", hatalar=["404", "409"])},
    "/odemeler/{oid}/makbuz": {"get": islem("Müstahsil makbuzu dökümü", H, kural="P6", hatalar=["404", "409"])},
    "/stok": {"get": islem("Stok durumu", H, yanit="Stok", kural="R3")},
    "/stok/cikis": {"post": islem("Stok çıkışı", ["DEPO"], nesne(["sinif", "kg", "gerekce"], sinif={
        "type": "string", "enum": ["1", "2", "3"]}, kg=ond, gerekce={"type": "string", "enum": [
            "SATIS", "SEVK", "FIRE"]}, aciklama={"type": "string"}), "Stok", kural="S3", hatalar=["400", "409"])},
    "/raporlar/gunluk": {"get": islem("Günlük rapor", H, kural="R1", hatalar=["400"], zorunlu_sorgu=["tarih"])},
    "/_test/sifirla": {"post": islem("Veriyi sıfırla (YALNIZCA --test modunda vardır)", None)},
    "/_test/hesap": {"post": islem("Test hesabı kur (YALNIZCA --test modunda vardır)", None, nesne(
        ["kullanici", "rol", "sifre"], kullanici={"type": "string"}, rol={"type": "string", "enum": ROLLER},
        sifre={"type": "string"}), kod="201", hatalar=["400"])},
    "/oturum": {"post": islem("Kullanıcı adı ve şifreyle giriş; oturum anahtarı döner", None, nesne(
        ["kullanici", "sifre"], kullanici={"type": "string"}, sifre={"type": "string", "format": "password"}),
        kod="201", kural="G7, KK-62, ADR-016", hatalar=["400", "401"]),
                "get": islem("Oturumdaki kullanıcı ve rol", H, kural="G7")},
    "/oturum/kapat": {"post": islem("Çıkış: oturum anahtarını geçersiz kılar", None, kural="G7")},
}
YOLLAR["/oturum"]["post"]["responses"]["429"] = {"description": "GIRIS_KILITLI",
                                                 "content": {"application/json": {"schema": ref("Hata")}}}
for yol, ops in YOLLAR.items():
    for prm in ("uid", "tid", "oid"):
        if "{" + prm + "}" in yol:
            for o in ops.values():
                o.setdefault("parameters", []).insert(0, {"name": prm, "in": "path", "required": True,
                                                          "schema": {"type": "integer"}})

YANITLAR = {f"H{k}": {"description": d, "content": {"application/json": {"schema": ref("Hata")}}}
            for k, d in {"400": "Geçersiz istek / iş kuralı ihlali (girdi)", "401": "KIMLIK_YOK",
                         "403": "YETKISIZ ya da DORT_GOZ_IHLALI", "404": "BULUNAMADI",
                         "409": "Durum/çakışma (DURUM_GECERSIZ, YETERSIZ_STOK, ...)"}.items()}

BELGE = {
    "openapi": "3.0.3",
    "info": {"title": "Siirt Fıstığı Alım ve Üretici Ödeme Sistemi — Arayüz Sözleşmesi (grup önerisi)",
             "version": "1.0.0",
             "description": "BMH-405 dönem projesi. Hocanın sabit arayüz sözleşmesi gelince yalnızca adaptör "
                            "katmanı (api.py) uyarlanır. Ayrıntı: 11_Arayuz_Sozlesmesi.md. Bu dosya "
                            "araclar/openapi_uret.py ile üretilir; elle düzenlemeyin."},
    "servers": [{"url": "http://127.0.0.1:5000"}],
    "security": [{"oturum": []}, {"kullanici": [], "rol": []}],
    "paths": YOLLAR,
    "components": {"schemas": SEMALAR, "responses": YANITLAR, "securitySchemes": {
        "oturum": {"type": "http", "scheme": "bearer",
                   "description": "POST /oturum ile alınan anahtar. Rol hesaptan gelir (ADR-016)."},
        "kullanici": {"type": "apiKey", "in": "header", "name": "X-Kullanici",
                      "description": "Yalnızca --test ya da --baslik-kimligi kipinde (otomatik testler)"},
        "rol": {"type": "apiKey", "in": "header", "name": "X-Rol",
                "description": "Rollerden biri: " + ", ".join(ROLLER)}}},
}
BELGE["paths"]["/saglik"]["get"]["security"] = []
for _y, _m in (("/oturum", "post"), ("/oturum/kapat", "post"), ("/_test/hesap", "post"), ("/_test/sifirla", "post")):
    BELGE["paths"][_y][_m]["security"] = []

def yanitlari_dogrula(app):
    """Uçtan uca bir akış çalıştırır ve her yanıtı sözleşmedeki şemasıyla doğrular (sözleşme testi).
    Şema 'kesin' olduğu için kodda olup sözleşmede olmayan alan da sapma sayılır."""
    from openapi_schema_validator import OAS30Validator

    def dogrula(sema, veri, ne):
        v = OAS30Validator({"$ref": f"#/components/schemas/{sema}", "components": BELGE["components"]})
        return [f"{ne} → {sema}: {e.message[:160]} @ {list(e.absolute_path)}" for e in v.iter_errors(veri)]

    c = app.test_client()

    def istek(yontem, yol, rol="YONETICI", govde=None, kul=None):
        b = {"X-Kullanici": kul or rol.lower() + ".kisi", "X-Rol": rol}
        return getattr(c, yontem)(yol, json=govde, headers=b).get_json()

    sorun = []
    sys.path.insert(0, os.path.join(KOK, "04_Dogrulama_Paketi"))
    from yardimci import gecerli_iban, gecerli_tckn
    u = istek("post", "/ureticiler", "KANTAR", {"tckn": gecerli_tckn(), "ad": "A", "soyad": "B",
                                                "iban": gecerli_iban()})
    sorun += dogrula("Uretici", u, "POST /ureticiler")
    sorun += dogrula("Uretici", istek("patch", f"/ureticiler/{u['id']}", govde={"telefon": "0532"}), "PATCH")
    f = istek("post", "/fiyatlar", govde={"tarih": "2026-09-15", "sinif": "1", "fiyat": "450"})
    sorun += dogrula("Fiyat", f, "POST /fiyatlar")
    istek("post", "/avanslar", "MUHASEBE", {"uretici_id": u["id"], "tutar": "1000"})
    t = istek("post", "/teslimatlar", "KANTAR", {"uretici_id": u["id"], "zaman": "2026-09-15T09:00:00+03:00"})
    sorun += dogrula("Teslimat", t, "POST /teslimatlar (ACIK, alanlar null)")
    istek("post", f"/teslimatlar/{t['id']}/brut-tartim", "KANTAR", {"kg": "12500", "zaman": "2026-09-15T09:00:00"})
    istek("post", f"/teslimatlar/{t['id']}/dara-tartim", "KANTAR", {"kg": "8000", "zaman": "2026-09-15T09:10:00"})
    t = istek("post", f"/teslimatlar/{t['id']}/kalite", "KALITE", {"nem": "6", "yabanci_madde": "0",
                                                                   "kapali_oran": "5", "aflatoksin_supheli": False})
    sorun += dogrula("Teslimat", t, "kalite sonrası")
    t = istek("post", f"/teslimatlar/{t['id']}/onay")
    sorun += dogrula("Teslimat", t, "onay sonrası")
    o = istek("post", "/odemeler", "MUHASEBE", {"uretici_id": u["id"], "yontem": "HAVALE"})
    sorun += dogrula("Odeme", o, "POST /odemeler")
    istek("post", f"/odemeler/{o['id']}/onay")
    istek("post", f"/odemeler/{o['id']}/gonder", "MUHASEBE")
    o = istek("post", f"/odemeler/{o['id']}/sonuc", "MUHASEBE", {"basarili": True, "aciklama": "EFT tamam"})
    sorun += dogrula("Odeme", o, "sonuc sonrası")
    sorun += dogrula("Ekstre", istek("get", f"/ureticiler/{u['id']}/ekstre"), "GET ekstre")
    sorun += dogrula("Stok", istek("get", "/stok"), "GET /stok")
    sorun += dogrula("Hata", istek("get", "/teslimatlar/999"), "404 gövdesi")
    sorun += dogrula("Hata", istek("post", "/ureticiler", "KANTAR", {"tckn": "1"}), "400 gövdesi")
    return sorun


if __name__ == "__main__":
    from openapi_spec_validator import validate

    validate(BELGE)
    from fistik.api import uygulama_olustur

    app = uygulama_olustur(test_modu=True)
    gercek = set()
    for r in app.url_map.iter_rules():
        if r.rule in ("/", "/web/<path:ad>", "/static/<path:filename>"):
            continue
        for m in r.methods - {"HEAD", "OPTIONS"}:
            gercek.add((m.lower(), r.rule.replace("<", "{").replace(">", "}")))
    sozlesme = {(m, y) for y, ops in YOLLAR.items() for m in ops}
    eksik_uyg, eksik_soz = sozlesme - gercek, gercek - sozlesme
    hedef = os.path.join(KOK, "02_Spesifikasyon", "openapi.yaml")
    with open(hedef, "w", encoding="utf-8") as f:
        yaml.safe_dump(BELGE, f, allow_unicode=True, sort_keys=False, width=120)
    print(f"openapi.yaml: {len(sozlesme)} işlem, OpenAPI 3.0 şeması GEÇERLİ")
    sapma = yanitlari_dogrula(app)
    print("Gerçek yanıtlar şemaya uyuyor:", "EVET" if not sapma else "HAYIR")
    for s in sapma:
        print("  SAPMA:", s)
    print("Uygulamada olmayan:", sorted(eksik_uyg) or "yok")
    print("Sözleşmede olmayan:", sorted(eksik_soz) or "yok")
    sys.exit(1 if eksik_uyg or eksik_soz or sapma else 0)
