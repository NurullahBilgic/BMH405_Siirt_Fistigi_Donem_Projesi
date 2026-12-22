from __future__ import annotations

import os
from datetime import datetime
from decimal import Decimal

from flask import Flask, jsonify, request, send_from_directory

from .hatalar import IsKuraliHatasi
from .oturum import Oturumlar, hesap_olustur
from .servis import ROLLER, Sistem

VARSAYILAN_HESAPLAR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kullanicilar.json")


def _json(o):
    if isinstance(o, Decimal):
        return str(o)
    if isinstance(o, datetime):
        return o.isoformat()
    if isinstance(o, dict):
        return {k: _json(veri) for k, veri in o.items()}
    if isinstance(o, (list, tuple)):
        return [_json(veri) for veri in o]
    return o


def uygulama_olustur(veri_dosyasi: str | None = None, test_modu: bool = False,
                     hesap_dosyasi: str = VARSAYILAN_HESAPLAR, baslik_kimligi: bool = False) -> Flask:
    baslik_kimligi = baslik_kimligi or test_modu
    app = Flask(__name__, static_folder=None)
    app.json.ensure_ascii = False
    app.json.sort_keys = False
    sistem = Sistem(veri_dosyasi=None if test_modu else veri_dosyasi)
    app.config["SISTEM"] = sistem
    oturumlar = Oturumlar(hesap_dosyasi, ROLLER)
    app.config["OTURUMLAR"] = oturumlar
    web_klasoru = os.path.join(os.path.dirname(__file__), "web")

    def oturum_anahtari():
        yetki = request.headers.get("Authorization", "")
        return yetki[7:].strip() if yetki.startswith("Bearer ") else None

    def kimlik():
        anahtar = oturum_anahtari()
        if anahtar is not None:
            o = oturumlar.coz(anahtar)
            if o is None:
                raise IsKuraliHatasi("KIMLIK_YOK", "Oturum geçersiz ya da süresi doldu; yeniden giriş yapın")
            return o
        if not baslik_kimligi:
            raise IsKuraliHatasi("KIMLIK_YOK", "Bu işlem için kullanıcı adı ve şifreyle giriş yapılmalıdır")
        kullanici = request.headers.get("X-Kullanici", "").strip()
        rol = request.headers.get("X-Rol", "").strip().upper()
        if not kullanici or rol not in ROLLER:
            raise IsKuraliHatasi("KIMLIK_YOK", "X-Kullanici ve geçerli bir X-Rol başlığı gereklidir")
        return kullanici, rol

    def govde() -> dict:
        if not request.data:
            return {}
        veri = request.get_json(silent=True)
        if not isinstance(veri, dict):
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "Gövde bir JSON nesnesi olmalıdır")
        return veri

    def yanit(o, kod=200):
        return jsonify(_json(o)), kod

    @app.errorhandler(IsKuraliHatasi)
    def _hata(e: IsKuraliHatasi):
        return jsonify({"hata_kodu": e.kod, "mesaj": e.mesaj}), e.http

    @app.errorhandler(404)
    def _yok(_):
        return jsonify({"hata_kodu": "BULUNAMADI", "mesaj": "Kaynak bulunamadı"}), 404

    @app.errorhandler(405)
    def _yontem(_):
        return jsonify({"hata_kodu": "GECERSIZ_ISTEK", "mesaj": "HTTP yöntemi desteklenmiyor"}), 405

    @app.errorhandler(KeyError)
    def _eksik(e):
        return jsonify({"hata_kodu": "GECERSIZ_ISTEK", "mesaj": f"Zorunlu alan eksik: {e.args[0]}"}), 400

    @app.errorhandler(ValueError)
    @app.errorhandler(TypeError)
    def _tip(e):
        app.logger.info("Geçersiz alan: %s", e)
        return jsonify({"hata_kodu": "GECERSIZ_ISTEK", "mesaj": "Bir alanın değeri ya da biçimi geçersiz"}), 400

    @app.get("/")
    def ana_sayfa():
        return send_from_directory(web_klasoru, "index.html")

    @app.get("/web/<path:ad>")
    def web(ad):
        return send_from_directory(web_klasoru, ad)

    @app.get("/saglik")
    def saglik():
        return yanit({"durum": "CALISIYOR", "surum": "1.1.0", "kip": "test" if test_modu else "normal"})

    @app.post("/oturum")
    def giris():
        veri = govde()
        return yanit(oturumlar.giris(veri.get("kullanici"), veri.get("sifre"), request.remote_addr or ""), 201)

    @app.get("/oturum")
    def oturum_bilgisi():
        kullanici, rol = kimlik()
        return yanit({"kullanici": kullanici, "rol": rol})

    @app.post("/oturum/kapat")
    def cikis():
        anahtar = oturum_anahtari()
        if anahtar:
            oturumlar.cikis(anahtar)
        return yanit({"durum": "CIKIS_YAPILDI"})

    @app.get("/parametreler")
    def parametreleri_getir_istegi():
        kimlik()
        return yanit(sistem.parametreleri_getir())

    @app.put("/parametreler")
    def parametreleri_guncelle_istegi():
        kullanici, rol = kimlik()
        return yanit(sistem.parametreleri_guncelle(kullanici, rol, govde()))

    @app.post("/ureticiler")
    def uretici_kaydet_istegi():
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.uretici_kaydet(kullanici, rol, veri, veri.get("zaman")), 201)

    @app.get("/ureticiler")
    def uretici_listesi_istegi():
        kimlik()
        return yanit(sistem.ureticiler_listesi())

    @app.get("/ureticiler/<uid>")
    def uretici_getir_istegi(uid):
        kimlik()
        return yanit(sistem.uretici(uid))

    @app.patch("/ureticiler/<uid>")
    def uretici_guncelle_istegi(uid):
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.uretici_guncelle(kullanici, rol, uid, veri, veri.get("zaman")))

    @app.get("/ureticiler/<uid>/gecmis")
    def uretici_gecmisi_istegi(uid):
        kimlik()
        sistem.uretici(uid)
        return yanit(sistem.gecmis_listesi("uretici", uid))

    @app.get("/ureticiler/<uid>/ekstre")
    def uretici_ekstresi_istegi(uid):
        kimlik()
        return yanit(sistem.uretici_ekstresi(uid))

    @app.post("/fiyatlar")
    def fiyat_gir_istegi():
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.fiyat_gir(kullanici, rol, veri, veri.get("zaman")), 201)

    @app.get("/fiyatlar")
    def fiyat_listesi_istegi():
        kimlik()
        return yanit(sistem.fiyat_listesi(request.args.get("tarih")))

    @app.post("/teslimatlar")
    def teslimat_ac_istegi():
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.teslimat_ac(kullanici, rol, veri, veri.get("zaman")), 201)

    @app.get("/teslimatlar")
    def teslimat_listesi_istegi():
        kimlik()
        argumanlar = request.args
        return yanit(sistem.teslimat_listesi(argumanlar.get("uretici_id"), argumanlar.get("durum"), argumanlar.get("tarih")))

    @app.get("/teslimatlar/<tid>")
    def teslimat_getir_istegi(tid):
        kimlik()
        return yanit(sistem.teslimat(tid))

    @app.get("/teslimatlar/<tid>/gecmis")
    def teslimat_gecmisi_istegi(tid):
        kimlik(); sistem.teslimat(tid)
        return yanit(sistem.gecmis_listesi("teslimat", tid))

    @app.post("/teslimatlar/<tid>/brut-tartim")
    def brut_tartim_istegi(tid):
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.brut_tartim(kullanici, rol, tid, veri, veri.get("zaman")))

    @app.post("/teslimatlar/<tid>/dara-tartim")
    def dara_tartim_istegi(tid):
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.dara_tartim(kullanici, rol, tid, veri, veri.get("zaman")))

    @app.post("/teslimatlar/<tid>/kalite")
    def kalite_istegi(tid):
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.kalite_gir(kullanici, rol, tid, veri, veri.get("zaman")))

    @app.post("/teslimatlar/<tid>/onay")
    def onay_istegi(tid):
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.teslimat_onayla(kullanici, rol, tid, veri.get("zaman")))

    @app.post("/teslimatlar/<tid>/iptal")
    def iptal_istegi(tid):
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.teslimat_iptal(kullanici, rol, tid, veri, veri.get("zaman")))

    @app.post("/avanslar")
    def avans_ver_istegi():
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.avans_ver(kullanici, rol, veri, veri.get("zaman")), 201)

    @app.post("/odemeler")
    def odeme_hazirla_istegi():
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.odeme_hazirla(kullanici, rol, veri, veri.get("zaman")), 201)

    @app.get("/odemeler")
    def odeme_listesi():
        kimlik()
        argumanlar = request.args
        return yanit(sistem.odemeler_listesi(argumanlar.get("uretici_id"), argumanlar.get("durum")))

    @app.get("/odemeler/<oid>")
    def odeme_getir_istegi(oid):
        kimlik()
        return yanit(sistem.odeme(oid))

    @app.get("/odemeler/<oid>/makbuz")
    def odeme_makbuzu_istegi(oid):
        kimlik()
        return yanit(sistem.makbuz(oid))

    for olay in ("onay", "gonder", "sonuc", "iptal"):
        def _f(oid, olay=olay):
            kullanici, rol = kimlik(); veri = govde()
            return yanit(sistem.odeme_islem(kullanici, rol, oid, olay, veri, veri.get("zaman")))
        app.add_url_rule(f"/odemeler/<oid>/{olay}", f"odeme_{olay}", _f, methods=["POST"])

    @app.get("/stok")
    def stok_durumu_istegi():
        kimlik()
        return yanit(sistem.stok_durumu())

    @app.post("/stok/cikis")
    def stok_cikis_istegi():
        kullanici, rol = kimlik(); veri = govde()
        return yanit(sistem.stok_cikis(kullanici, rol, veri, veri.get("zaman")))

    @app.get("/raporlar/gunluk")
    def gunluk_rapor_istegi():
        kimlik()
        tarih = request.args.get("tarih")
        if not tarih:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "'tarih' parametresi zorunludur")
        return yanit(sistem.gunluk_rapor(tarih))

    if test_modu:
        @app.post("/_test/sifirla")
        def sifirla():
            sistem.sifirla()
            return yanit({"durum": "SIFIRLANDI"})

        @app.post("/_test/hesap")
        def test_hesabi():
            veri = govde()
            if veri.get("rol") not in ROLLER or not veri.get("kullanici") or not veri.get("sifre"):
                raise IsKuraliHatasi("GECERSIZ_ISTEK", "'kullanici', 'sifre' ve geçerli bir 'rol' gereklidir")
            oturumlar.hesaplar[veri["kullanici"]] = hesap_olustur(veri["rol"], veri["sifre"])
            return yanit({"kullanici": veri["kullanici"], "rol": veri["rol"]}, 201)

    return app
