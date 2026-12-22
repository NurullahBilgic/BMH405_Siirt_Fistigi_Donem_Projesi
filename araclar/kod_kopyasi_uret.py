import ast
import io
import os
import re
import shutil
import tokenize

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEDEF = os.path.join(KOK, "10_Kaynak_Kod")

API_ADLARI = {
    "p_getir": "parametreleri_getir_istegi", "p_guncelle": "parametreleri_guncelle_istegi",
    "u_kaydet": "uretici_kaydet_istegi", "u_liste": "uretici_listesi_istegi", "u_getir": "uretici_getir_istegi",
    "u_guncelle": "uretici_guncelle_istegi", "u_gecmis": "uretici_gecmisi_istegi", "u_ekstre": "uretici_ekstresi_istegi",
    "f_gir": "fiyat_gir_istegi", "f_liste": "fiyat_listesi_istegi",
    "t_ac": "teslimat_ac_istegi", "t_liste": "teslimat_listesi_istegi", "t_getir": "teslimat_getir_istegi",
    "t_gecmis": "teslimat_gecmisi_istegi", "t_brut": "brut_tartim_istegi", "t_dara": "dara_tartim_istegi",
    "t_kalite": "kalite_istegi", "t_onay": "onay_istegi", "t_iptal": "iptal_istegi",
    "a_ver": "avans_ver_istegi", "o_hazirla": "odeme_hazirla_istegi", "o_getir": "odeme_getir_istegi",
    "o_makbuz": "odeme_makbuzu_istegi", "r_gunluk": "gunluk_rapor_istegi",
    "s_cikis": "stok_cikis_istegi", "s_durum": "stok_durumu_istegi",
    "v": "veri", "kul": "kullanici", "a": "argumanlar",
}


def belge_dizesi_satirlari(kaynak):
    satirlar = set()
    bos_kalanlar = []
    for dugum in ast.walk(ast.parse(kaynak)):
        if isinstance(dugum, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            govde = dugum.body
            if govde and isinstance(govde[0], ast.Expr) and isinstance(govde[0].value, ast.Constant) \
                    and isinstance(govde[0].value.value, str):
                ilk = govde[0]
                satirlar.update(range(ilk.lineno, ilk.end_lineno + 1))
                if len(govde) == 1:
                    bos_kalanlar.append(ilk)
    return satirlar, bos_kalanlar


def yorumsuz_python(kaynak, adlar=None):
    silinecek, bos_kalanlar = belge_dizesi_satirlari(kaynak)
    satirlar = kaynak.splitlines()
    for d in bos_kalanlar:
        girinti = re.match(r"\s*", satirlar[d.lineno - 1]).group(0)
        satirlar[d.lineno - 1] = girinti + "pass"
        silinecek.discard(d.lineno)
    kesimler = {}
    degisimler = []
    for tk in tokenize.generate_tokens(io.StringIO(kaynak).readline):
        if tk.type == tokenize.COMMENT:
            kesimler[tk.start[0]] = tk.start[1]
        elif adlar and tk.type == tokenize.NAME and tk.string in adlar:
            degisimler.append(tk)
    for tk in sorted(degisimler, key=lambda t: (t.start[0], -t.start[1])):
        s = satirlar[tk.start[0] - 1]
        satirlar[tk.start[0] - 1] = s[:tk.start[1]] + adlar[tk.string] + s[tk.end[1]:]
        if tk.start[0] in kesimler and kesimler[tk.start[0]] > tk.start[1]:
            kesimler[tk.start[0]] += len(adlar[tk.string]) - len(tk.string)
    cikti = []
    for no, satir in enumerate(satirlar, 1):
        if no in silinecek:
            continue
        if no in kesimler:
            yeni = satir[:kesimler[no]].rstrip()
            if not yeni.strip():
                continue
            satir = yeni
        cikti.append(satir.rstrip())
    metin = "\n".join(cikti).strip("\n") + "\n"
    metin = re.sub(r"\n{4,}", "\n\n\n", metin)
    ast.parse(metin)
    return metin


def yorumsuz_html(metin):
    metin = re.sub(r"<!--.*?-->", "", metin, flags=re.S)
    metin = re.sub(r"/\*.*?\*/", "", metin, flags=re.S)
    metin = "\n".join(s for s in metin.splitlines() if not s.strip().startswith("//"))
    return re.sub(r"\n\s*\n\s*\n+", "\n\n", metin)


def kopyala(kaynak_klasor, hedef_klasor, dosyalar):
    for d in dosyalar:
        k = os.path.join(KOK, kaynak_klasor, d)
        h = os.path.join(HEDEF, hedef_klasor, d)
        os.makedirs(os.path.dirname(h), exist_ok=True)
        metin = open(k, encoding="utf-8").read()
        if d.endswith(".py"):
            metin = yorumsuz_python(metin, API_ADLARI if d.endswith("api.py") else None)
        if d == "conftest.py":
            metin = metin.replace('"..", "05_Uygulama"', '"..", "uygulama"')
        elif d.endswith(".html"):
            metin = yorumsuz_html(metin)
        open(h, "w", encoding="utf-8", newline="\n").write(metin)


def main():
    if os.path.isdir(HEDEF):
        shutil.rmtree(HEDEF)
    kopyala("05_Uygulama", "uygulama", ["calistir.py", "fistik/__init__.py", "fistik/alan.py", "fistik/api.py",
                                        "fistik/dogrulama.py", "fistik/durumlar.py", "fistik/hatalar.py",
                                        "fistik/oturum.py", "fistik/parametreler.py", "fistik/servis.py", "fistik/web/index.html", "kullanicilar.json"])
    testler = sorted(f for f in os.listdir(os.path.join(KOK, "04_Dogrulama_Paketi"))
                     if f.endswith(".py") or f == "pytest.ini")
    kopyala("04_Dogrulama_Paketi", "testler", testler)
    print("yazıldı:", HEDEF)


if __name__ == "__main__":
    main()
