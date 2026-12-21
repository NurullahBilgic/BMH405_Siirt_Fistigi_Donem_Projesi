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
                "GECERSIZ_FIYAT", "GECERSIZ_TUTAR", "GEREKCE_ZORUNLU", "GECERSIZ_PARAMETRE", "KIMLIK_YOK",
                "YETKISIZ", "DORT_GOZ_IHLALI", "BULUNAMADI", "MUKERRER_URETICI", "URETICI_PASIF",
                "DURUM_GECERSIZ", "FIYAT_SIRASI_GECERSIZ", "DEPO_KAPASITESI_ASILDI", "YETERSIZ_STOK",
                "IBAN_YOK", "NAKIT_LIMIT_ASILDI", "ODENECEK_TESLIMAT_YOK", "TESLIMAT_BASKA_URETICININ"]
TES_DURUM = ["ACIK", "BRUT_TARTILDI", "TARTILDI", "FIYAT_BEKLIYOR", "FIYATLANDI", "ONAYLANDI", "ODEMEDE",
             "ODENDI", "REDDEDILDI", "IPTAL"]
ODE_DURUM = ["HAZIRLANDI", "ONAYLANDI", "GONDERILDI", "BASARISIZ", "TAMAMLANDI", "IPTAL"]

ond = {"$ref": "#/components/schemas/Ondalik"}
zmn = {"$ref": "#/components/schemas/Zaman"}


def nesne(zorunlu, **alanlar):
    s = {"type": "object", "properties": alanlar}
    if zorunlu:
        s["required"] = zorunlu
    return s


SEMALAR = {
    "Ondalik": {"description": "Ondalık sayı. Yanıtta her zaman metin ('436500.00'); istekte sayı ya da metin.",
                "oneOf": [{"type": "string", "pattern": r"^-?\d+([.,]\d+)?$"}, {"type": "number"}]},
    "Zaman": {"type": "string", "format": "date-time",
              "description": "ISO-8601; saat dilimi yoksa +03:00 (Europe/Istanbul) kabul edilir"},
    "Hata": nesne(["hata_kodu", "mesaj"], hata_kodu={"type": "string", "enum": HATA_KODLARI},
                  mesaj={"type": "string"}),
    "Uretici": nesne(["id", "tckn", "ad", "soyad", "durum"], id={"type": "integer"},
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
    "Teslimat": nesne(["id", "fis_no", "uretici_id", "durum"], id={"type": "integer"},
                      fis_no={"type": "string", "pattern": r"^T-\d{4}-\d{6}$"}, uretici_id={"type": "integer"},
                      plaka={"type": "string", "nullable": True},
                      durum={"type": "string", "enum": TES_DURUM}, acilis_zamani=zmn,
                      brut_kg=ond, brut_zamani=zmn, dara_kg=ond, dara_zamani=zmn,
                      cuval_adedi={"type": "integer"}, net_kg=ond,
                      kalite={"type": "object", "nullable": True}, kalite_giren={"type": "string", "nullable": True},
                      sinif={"type": "string", "enum": ["1", "2", "3", "RED"], "nullable": True},
                      red_nedenleri={"type": "array", "items": {"type": "string"}},
                      kesinti_orani=ond, fire_kg=ond, odemeye_esas_kg=ond, fiyat_id={"nullable": True},
                      birim_fiyat=ond, tutar=ond, onaylayan={"type": "string", "nullable": True}, onay_zamani=zmn,
                      odeme_id={"type": "integer", "nullable": True},
                      iptal_gerekcesi={"type": "string", "nullable": True}),
    "Fiyat": nesne(["tarih", "sinif", "fiyat"], tarih={"type": "string", "format": "date"},
                   sinif={"type": "string", "enum": ["1", "2", "3"]}, fiyat=ond, gecerlilik_baslangic=zmn),
    "Odeme": nesne(["id", "uretici_id", "durum"], id={"type": "integer"}, uretici_id={"type": "integer"},
                   durum={"type": "string", "enum": ODE_DURUM},
                   yontem={"type": "string", "enum": ["HAVALE", "NAKIT", "MAHSUP"]},
                   teslimat_idler={"type": "array", "items": {"type": "integer"}}, brut_tutar=ond,
                   stopaj=ond, borsa_tescil=ond, sgk_kesinti=ond, avans_mahsup_toplam=ond,
                   odenecek_tutar=ond, hazirlayan={"type": "string"}, onaylayan={"type": "string", "nullable": True}),
    "Stok": nesne(["siniflar", "toplam_kg", "kapasite_kg", "doluluk_yuzde"],
                  siniflar={"type": "object", "additionalProperties": ond}, toplam_kg=ond, kapasite_kg=ond,
                  doluluk_yuzde=ond),
    "Serbest": {"type": "object", "additionalProperties": True},
}


def ref(ad):
    return {"$ref": f"#/components/schemas/{ad}"}


def islem(ozet, roller, govde=None, yanit="Serbest", kod="200", kural="", hatalar=(), sorgu=()):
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
                                         "UreticiGuncelle", "Uretici", kural="U4, U5", hatalar=["400", "404"])},
    "/ureticiler/{uid}/ekstre": {"get": islem("Üretici ekstresi", H, kural="R2", hatalar=["404"])},
    "/fiyatlar": {"post": islem("Günlük fiyat gir (yeni sürüm)", ["YONETICI"], "Fiyat", "Fiyat", "201",
                                "F1–F3", ["400", "409"]),
                  "get": islem("Fiyatları listele", H, sorgu=["tarih"])},
    "/teslimatlar": {"post": islem("Teslimat aç", ["KANTAR"], nesne(["uretici_id"], uretici_id={"type": "integer"},
                                   plaka={"type": "string"}, zaman=zmn), "Teslimat", "201", "K1, U5",
                                   ["400", "404", "409"]),
                     "get": islem("Teslimatları listele", H, sorgu=["uretici_id", "durum", "tarih"])},
    "/teslimatlar/{tid}": {"get": islem("Teslimat getir", H, yanit="Teslimat", hatalar=["404"])},
    "/teslimatlar/{tid}/gecmis": {"get": islem("Teslimatın denetim izi", H, kural="G4", hatalar=["404"])},
    "/teslimatlar/{tid}/brut-tartim": {"post": islem("Brüt tartım", ["KANTAR"], nesne(["kg"], kg=ond, zaman=zmn),
                                                     "Teslimat", kural="K2, K4", hatalar=["400", "404", "409"])},
    "/teslimatlar/{tid}/dara-tartim": {"post": islem("Dara tartımı", ["KANTAR"],
                                                     nesne(["kg"], kg=ond, cuval_adedi={"type": "integer"}, zaman=zmn),
                                                     "Teslimat", kural="K2–K4", hatalar=["400", "404", "409"])},
    "/teslimatlar/{tid}/kalite": {"post": islem("Kalite sonucu", ["KALITE"], nesne(
        ["nem", "yabanci_madde", "kapali_oran"], nem=ond, yabanci_madde=ond, kapali_oran=ond,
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
        ["400", "404", "409"])},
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
    "/raporlar/gunluk": {"get": islem("Günlük rapor", H, kural="R1", sorgu=["tarih"])},
    "/_test/sifirla": {"post": islem("Veriyi sıfırla (YALNIZCA --test modunda vardır)", None)},
}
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
    "security": [{"kullanici": [], "rol": []}],
    "paths": YOLLAR,
    "components": {"schemas": SEMALAR, "responses": YANITLAR, "securitySchemes": {
        "kullanici": {"type": "apiKey", "in": "header", "name": "X-Kullanici"},
        "rol": {"type": "apiKey", "in": "header", "name": "X-Rol",
                "description": "Rollerden biri: " + ", ".join(ROLLER)}}},
}
BELGE["paths"]["/saglik"]["get"]["security"] = []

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
    print("Uygulamada olmayan:", sorted(eksik_uyg) or "yok")
    print("Sözleşmede olmayan:", sorted(eksik_soz) or "yok")
    sys.exit(1 if eksik_uyg or eksik_soz else 0)
