def tckn_gecerli_mi(tckn: str) -> bool:
    if not isinstance(tckn, str) or len(tckn) != 11 or not tckn.isdigit() or tckn[0] == "0":
        return False
    d = [int(c) for c in tckn]
    tek = d[0] + d[2] + d[4] + d[6] + d[8]
    cift = d[1] + d[3] + d[5] + d[7]
    if (tek * 7 - cift) % 10 != d[9]:
        return False
    return sum(d[:10]) % 10 == d[10]


def iban_gecerli_mi(iban: str) -> bool:
    if not isinstance(iban, str):
        return False
    iban = iban.replace(" ", "").upper()
    if len(iban) != 26 or not iban.startswith("TR") or not iban[2:].isdigit():
        return False
    yeniden = iban[4:] + iban[:4]
    sayisal = "".join(str(int(c, 36)) for c in yeniden)
    return int(sayisal) % 97 == 1
