"""Kullanıcı hesaplarını yönetir (ADR-016). Parolalar kullanicilar.json'a yalnızca özet olarak yazılır.

Kullanım:
    python araclar/hesap_yonet.py ornek                      # örnek hesapları rastgele parolalarla kurar
    python araclar/hesap_yonet.py sifre <kullanici> <sifre>  # bir hesabın parolasını değiştirir
    python araclar/hesap_yonet.py ekle <kullanici> <ROL> <sifre>
    python araclar/hesap_yonet.py liste

'ornek' komutu düz metin parolaları yalnızca 05_Uygulama/ornek_hesaplar.json dosyasına yazar
(git'e girmez); örnek veri yükleyici bu dosyayla giriş yapar. Sunucu çalışıyorsa değişiklik için yeniden başlatın.
"""
import json
import os
import secrets
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "05_Uygulama"))
from fistik.oturum import hesap_olustur  # noqa: E402
from fistik.servis import ROLLER  # noqa: E402

HESAPLAR = os.path.join(KOK, "05_Uygulama", "kullanicilar.json")
ORNEK = os.path.join(KOK, "05_Uygulama", "ornek_hesaplar.json")
ORNEK_HESAPLAR = [("mudur.hasan", "YONETICI"), ("mudur.yardimcisi.elif", "YONETICI"), ("kantar.ali", "KANTAR"),
                  ("kalite.ayse", "KALITE"), ("muhasebe.zeynep", "MUHASEBE"), ("depo.mehmet", "DEPO")]
HARFLER = "abcdefghjkmnpqrstuvwxyz23456789"


def oku():
    if not os.path.exists(HESAPLAR):
        return {}
    with open(HESAPLAR, encoding="utf-8") as f:
        return json.load(f)


def yaz(hesaplar):
    with open(HESAPLAR, "w", encoding="utf-8", newline="\n") as f:
        json.dump(hesaplar, f, ensure_ascii=False, indent=2)
        f.write("\n")


def rastgele_sifre():
    return "-".join("".join(secrets.choice(HARFLER) for _ in range(4)) for _ in range(3))


def main(arg):
    if not arg:
        raise SystemExit(__doc__)
    komut = arg[0]
    hesaplar = oku()
    if komut == "ornek":
        duz = {}
        for kul, rol in ORNEK_HESAPLAR:
            duz[kul] = {"rol": rol, "sifre": rastgele_sifre()}
            hesaplar[kul] = hesap_olustur(rol, duz[kul]["sifre"])
        yaz(hesaplar)
        with open(ORNEK, "w", encoding="utf-8", newline="\n") as f:
            json.dump(duz, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("Örnek hesaplar kuruldu; parolalar:", ORNEK)
    elif komut == "sifre" and len(arg) == 3:
        if arg[1] not in hesaplar:
            raise SystemExit(f"Böyle bir hesap yok: {arg[1]}")
        hesaplar[arg[1]] = hesap_olustur(hesaplar[arg[1]]["rol"], arg[2])
        yaz(hesaplar)
        print("Parola değiştirildi:", arg[1])
    elif komut == "ekle" and len(arg) == 4:
        if arg[2] not in ROLLER:
            raise SystemExit(f"Rol şunlardan biri olmalı: {', '.join(sorted(ROLLER))}")
        hesaplar[arg[1]] = hesap_olustur(arg[2], arg[3])
        yaz(hesaplar)
        print("Hesap eklendi:", arg[1], arg[2])
    elif komut == "liste":
        for kul, h in sorted(hesaplar.items()):
            print(f"{kul:28} {h['rol']}")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
