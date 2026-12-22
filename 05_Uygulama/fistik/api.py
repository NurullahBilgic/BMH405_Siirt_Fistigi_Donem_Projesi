"""HTTP/JSON arayüzü (bkz. 02_Spesifikasyon/11_Arayuz_Sozlesmesi.md ve openapi.yaml).

Bu katman yalnızca çeviri yapar: istek -> servis komutu -> JSON yanıt.
Hiçbir iş kuralı burada yaşamaz (ADR-002).
"""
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
        return {k: _json(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_json(v) for v in o]
    return o


def uygulama_olustur(veri_dosyasi: str | None = None, test_modu: bool = False,
                     hesap_dosyasi: str = VARSAYILAN_HESAPLAR, baslik_kimligi: bool = False) -> Flask:
    # Başlıkla kimlik (X-Kullanici/X-Rol) yalnızca otomatik testler için açılır: test modu ya da --baslik-kimligi.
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
        # Kimlik, giriş yapılan hesaptan gelir: rol istemciden alınmaz (ADR-016).
        anahtar = oturum_anahtari()
        if anahtar is not None:
            o = oturumlar.coz(anahtar)
            if o is None:
                raise IsKuraliHatasi("KIMLIK_YOK", "Oturum geçersiz ya da süresi doldu; yeniden giriş yapın")
            return o
        if not baslik_kimligi:
            raise IsKuraliHatasi("KIMLIK_YOK", "Bu işlem için kullanıcı adı ve şifreyle giriş yapılmalıdır")
        # Yalnızca otomatik test kipleri: kara kutu paketi kimliği başlıkla verir (arayüz sözleşmesi §1).
        kul = request.headers.get("X-Kullanici", "").strip()
        rol = request.headers.get("X-Rol", "").strip().upper()
        if not kul or rol not in ROLLER:
            raise IsKuraliHatasi("KIMLIK_YOK", "X-Kullanici ve geçerli bir X-Rol başlığı gereklidir")
        return kul, rol

    def govde() -> dict:
        if not request.data:
            return {}
        v = request.get_json(silent=True)
        if not isinstance(v, dict):
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "Gövde bir JSON nesnesi olmalıdır")
        return v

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

    # ---------------------------------------------------------------- web arayüzü
    @app.get("/")
    def ana_sayfa():
        return send_from_directory(web_klasoru, "index.html")

    @app.get("/web/<path:ad>")
    def web(ad):
        return send_from_directory(web_klasoru, ad)

    @app.get("/saglik")
    def saglik():
        return yanit({"durum": "CALISIYOR", "surum": "1.1.0", "kip": "test" if test_modu else "normal"})

    # ---------------------------------------------------------------- oturum
    @app.post("/oturum")
    def giris():
        v = govde()
        return yanit(oturumlar.giris(v.get("kullanici"), v.get("sifre"), request.remote_addr or ""), 201)

    @app.get("/oturum")
    def oturum_bilgisi():
        kul, rol = kimlik()
        return yanit({"kullanici": kul, "rol": rol})

    @app.post("/oturum/kapat")
    def cikis():
        anahtar = oturum_anahtari()
        if anahtar:
            oturumlar.cikis(anahtar)
        return yanit({"durum": "CIKIS_YAPILDI"})

    # ---------------------------------------------------------------- parametreler
    @app.get("/parametreler")
    def p_getir():
        kimlik()
        return yanit(sistem.parametreleri_getir())

    @app.put("/parametreler")
    def p_guncelle():
        kul, rol = kimlik()
        return yanit(sistem.parametreleri_guncelle(kul, rol, govde()))

    # ---------------------------------------------------------------- üreticiler
    @app.post("/ureticiler")
    def u_kaydet():
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.uretici_kaydet(kul, rol, v, v.get("zaman")), 201)

    @app.get("/ureticiler")
    def u_liste():
        kimlik()
        return yanit(sistem.ureticiler_listesi())

    @app.get("/ureticiler/<uid>")
    def u_getir(uid):
        kimlik()
        return yanit(sistem.uretici(uid))

    @app.patch("/ureticiler/<uid>")
    def u_guncelle(uid):
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.uretici_guncelle(kul, rol, uid, v, v.get("zaman")))

    @app.get("/ureticiler/<uid>/gecmis")
    def u_gecmis(uid):
        kimlik()
        sistem.uretici(uid)                       # yoksa 404
        return yanit(sistem.gecmis_listesi("uretici", uid))

    @app.get("/ureticiler/<uid>/ekstre")
    def u_ekstre(uid):
        kimlik()
        return yanit(sistem.uretici_ekstresi(uid))

    # ---------------------------------------------------------------- fiyatlar
    @app.post("/fiyatlar")
    def f_gir():
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.fiyat_gir(kul, rol, v, v.get("zaman")), 201)

    @app.get("/fiyatlar")
    def f_liste():
        kimlik()
        return yanit(sistem.fiyat_listesi(request.args.get("tarih")))

    # ---------------------------------------------------------------- teslimatlar
    @app.post("/teslimatlar")
    def t_ac():
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.teslimat_ac(kul, rol, v, v.get("zaman")), 201)

    @app.get("/teslimatlar")
    def t_liste():
        kimlik()
        a = request.args
        return yanit(sistem.teslimat_listesi(a.get("uretici_id"), a.get("durum"), a.get("tarih")))

    @app.get("/teslimatlar/<tid>")
    def t_getir(tid):
        kimlik()
        return yanit(sistem.teslimat(tid))

    @app.get("/teslimatlar/<tid>/gecmis")
    def t_gecmis(tid):
        kimlik(); sistem.teslimat(tid)
        return yanit(sistem.gecmis_listesi("teslimat", tid))

    @app.post("/teslimatlar/<tid>/brut-tartim")
    def t_brut(tid):
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.brut_tartim(kul, rol, tid, v, v.get("zaman")))

    @app.post("/teslimatlar/<tid>/dara-tartim")
    def t_dara(tid):
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.dara_tartim(kul, rol, tid, v, v.get("zaman")))

    @app.post("/teslimatlar/<tid>/kalite")
    def t_kalite(tid):
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.kalite_gir(kul, rol, tid, v, v.get("zaman")))

    @app.post("/teslimatlar/<tid>/onay")
    def t_onay(tid):
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.teslimat_onayla(kul, rol, tid, v.get("zaman")))

    @app.post("/teslimatlar/<tid>/iptal")
    def t_iptal(tid):
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.teslimat_iptal(kul, rol, tid, v, v.get("zaman")))

    # ---------------------------------------------------------------- avans ve ödeme
    @app.post("/avanslar")
    def a_ver():
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.avans_ver(kul, rol, v, v.get("zaman")), 201)

    @app.post("/odemeler")
    def o_hazirla():
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.odeme_hazirla(kul, rol, v, v.get("zaman")), 201)

    @app.get("/odemeler")
    def odeme_listesi():
        kimlik()
        a = request.args
        return yanit(sistem.odemeler_listesi(a.get("uretici_id"), a.get("durum")))

    @app.get("/odemeler/<oid>")
    def o_getir(oid):
        kimlik()
        return yanit(sistem.odeme(oid))

    @app.get("/odemeler/<oid>/makbuz")
    def o_makbuz(oid):
        kimlik()
        return yanit(sistem.makbuz(oid))

    for olay in ("onay", "gonder", "sonuc", "iptal"):
        def _f(oid, olay=olay):
            kul, rol = kimlik(); v = govde()
            return yanit(sistem.odeme_islem(kul, rol, oid, olay, v, v.get("zaman")))
        app.add_url_rule(f"/odemeler/<oid>/{olay}", f"odeme_{olay}", _f, methods=["POST"])

    # ---------------------------------------------------------------- stok ve raporlar
    @app.get("/stok")
    def s_durum():
        kimlik()
        return yanit(sistem.stok_durumu())

    @app.post("/stok/cikis")
    def s_cikis():
        kul, rol = kimlik(); v = govde()
        return yanit(sistem.stok_cikis(kul, rol, v, v.get("zaman")))

    @app.get("/raporlar/gunluk")
    def r_gunluk():
        kimlik()
        tarih = request.args.get("tarih")
        if not tarih:
            raise IsKuraliHatasi("GECERSIZ_ISTEK", "'tarih' parametresi zorunludur")
        return yanit(sistem.gunluk_rapor(tarih))

    # ---------------------------------------------------------------- yalnızca test modu
    if test_modu:
        @app.post("/_test/sifirla")
        def sifirla():
            sistem.sifirla()
            return yanit({"durum": "SIFIRLANDI"})

        @app.post("/_test/hesap")
        def test_hesabi():
            v = govde()
            if v.get("rol") not in ROLLER or not v.get("kullanici") or not v.get("sifre"):
                raise IsKuraliHatasi("GECERSIZ_ISTEK", "'kullanici', 'sifre' ve geçerli bir 'rol' gereklidir")
            oturumlar.hesaplar[v["kullanici"]] = hesap_olustur(v["rol"], v["sifre"])
            return yanit({"kullanici": v["kullanici"], "rol": v["rol"]}, 201)

    return app
