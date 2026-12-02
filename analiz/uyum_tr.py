#!/usr/bin/env python3
"""
Turkce Govde Listesi: Iki Isaretleyici Uyumu ve Ortak Karar (2026-12-02)
=======================================================================
Kararlar (kullanici, 2026-12-02): yeniden isaretleme YOK; anlasilamayan govdeler
hocayla birlikte konusulup ortak karar verilir. Varsayilanlar (Claude'un onerisi,
kullanici "liste yap" dedi):
  - Kappa (bagimsiz olcu): kullanicinin ILK KOR dosyasi <-> hocanin kor dosyasi.
    Gozden gecirilmis surumle de ayrica verilir.
  - Ana kappa yalnizca Ü/İ verilen govdelerde (Kobak kontrol setiyle ayni);
    ek olarak 4 etiketli (Ü/İ/B/D) kappa. Bos olanlar disarida, sayilari yazilir.
  - Anlasmazlik listesi: kullanicinin GUNCEL (gozden gecirilmis) etiketi ile
    hocanin etiketi farkli olan HER govde (bos ya da B dahil).
    Sira: once 2024 ya da 2025'te asiri cikan govdeler (alt sinir sonucunu
    etkileyebilenler), her grupta once Ü<->İ catismasi, sonra B/D/bos iceren.

  liste : kappa + anlasmazlik_tr_govde.xlsx (bos 'ortak karar' sutunuyla)
  ortak : doldurulmus anlasmazlik Excel'inden ortak etiket dosyasi
          isaretleme_kayit/isaretleme_tr_govde_ortak.xlsx (alt_sinir_govde.py
          --isaretleme ile kullanilir)

Kullanim (analiz/ klasorunde):
  python3 uyum_tr.py liste
  python3 uyum_tr.py ortak anlasmazlik_tr_govde.xlsx
"""

import argparse
from collections import Counter
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
KAYIT = KLASOR / "isaretleme_kayit"
KULLANICI_KOR = KAYIT / "isaretleme_tr_govde_kor_ilk.xlsx"
KULLANICI_GUNCEL = KAYIT / "isaretleme_tr_govde_2026-11-26.xlsx"
HOCA = KAYIT / "isaretleme_tr_govde_hoca_kor_2026-12-02.xlsx"
LISTE = KLASOR / "anlasmazlik_tr_govde.xlsx"
ORTAK = KAYIT / "isaretleme_tr_govde_ortak.xlsx"
ETIKETLER = ("Ü", "İ", "B", "D")
KARAR_BASLIK = "ORTAK KARAR (Ü/İ/B/D)"


def norm(e):
    e = str(e or "").strip().upper()[:1].replace("I", "İ").replace("U", "Ü")
    return e if e in ETIKETLER else ""


def oku(dosya):
    """govde -> {etiket, not, satir (tum hucreler)} ; etiket ve not sutunu basliktan bulunur."""
    from openpyxl import load_workbook
    wb = load_workbook(dosya, read_only=True)
    ws = wb["isaretleme"] if "isaretleme" in wb.sheetnames else wb["2_isaretleme"]
    r = list(ws.iter_rows(values_only=True))
    j = next(i for i, h in enumerate(r[0]) if h and str(h).startswith("etiket"))
    k = r[0].index("not")
    return {x[1]: {"etiket": norm(x[j]), "not": x[k] or "", "satir": x} for x in r[1:] if x[1]}


def asiri_yillari(dosya):
    from openpyxl import load_workbook
    r = list(load_workbook(dosya, read_only=True)["bilgi"].iter_rows(values_only=True))
    k = r[0].index("asiri yillar")
    return {x[1]: {int(y) for y in str(x[k]).split(",") if y.strip()} for x in r[1:] if x[1]}


def kappa(a, b, kume):
    """Cohen kappa; yalnizca ikisinin de 'kume' icinde etiket verdigi govdeler."""
    ortak = [g for g in a if g in b and a[g] in kume and b[g] in kume]
    n = len(ortak)
    if not n:
        return n, float("nan"), float("nan")
    po = sum(a[g] == b[g] for g in ortak) / n
    pe = sum((sum(a[g] == e for g in ortak) / n) * (sum(b[g] == e for g in ortak) / n) for e in kume)
    return n, po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def liste(arg):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    kor, guncel, hoca = oku(KULLANICI_KOR), oku(KULLANICI_GUNCEL), oku(HOCA)
    assert set(kor) == set(guncel) == set(hoca), "govde listeleri ayni degil"
    yil = asiri_yillari(KULLANICI_GUNCEL)
    h = {g: v["etiket"] for g, v in hoca.items()}
    for ad, k in (("ILK KOR", kor), ("GOZDEN GECIRILMIS", guncel)):
        a = {g: v["etiket"] for g, v in k.items()}
        print(f"\nKullanici ({ad}) <-> hoca, {len(a)} govde")
        print("  kullanici: " + ", ".join(f"{e or 'bos'} {c}" for e, c in Counter(a.values()).most_common()))
        print("  hoca     : " + ", ".join(f"{e or 'bos'} {c}" for e, c in Counter(h.values()).most_common()))
        n, po, kp = kappa(a, h, ("Ü", "İ"))
        print(f"  ANA (yalnizca Ü/İ, n={n}): ham uyum %{100 * po:.0f}, kappa {kp:.2f}")
        n, po, kp = kappa(a, h, ETIKETLER)
        print(f"  EK  (Ü/İ/B/D, bos haric, n={n}): ham uyum %{100 * po:.0f}, kappa {kp:.2f}")
        capraz = Counter((a[g] or "bos", h[g] or "bos") for g in a)
        print("  capraz tablo (kullanici -> hoca): " + ", ".join(f"{x}->{y} {c}" for (x, y), c in sorted(capraz.items())))

    def oncelik(g):
        sonuc_ilgili = bool(yil.get(g, set()) & {2024, 2025})
        ui = {guncel[g]["etiket"], h[g]} == {"Ü", "İ"}
        return (0 if sonuc_ilgili else 1, 0 if ui else 1, g)

    fark = sorted((g for g in guncel if guncel[g]["etiket"] != h[g]), key=oncelik)
    wb = Workbook()
    ac = wb.active
    ac.title = "aciklama"
    for s in ["Sizin GUNCEL etiketiniz ile hocanin etiketi FARKLI olan govdeler. Her biri icin hocayla birlikte",
              "konusup sari 'ORTAK KARAR' sutununa Ü / İ / B / D yazin; kisa gerekce 'gerekce' sutununa.",
              "Karar kilavuza gore verilir (hocanin dosyasindaki '1_kilavuz' sayfasi).",
              "Sira: once 'oncelik 1' = 2024 ya da 2025'te asiri cikan govdeler (alt sinir sonucunu etkileyebilir);",
              "her grupta once Ü<->İ catismalari, sonra B / D / bos iceren satirlar.",
              "Zaman darsa: once 'oncelik 1' satirlarini bitirin. Etiketlerin AYNI oldugu govdeler bu listede yok;",
              "onlar ortak karar sayilir."]:
        ac.append([s])
    ac.column_dimensions["A"].width = 110
    ws = wb.create_sheet("anlasmazlik")
    ws.append(["sira", "oncelik", "govde", "en sık biçimler", "örnek cümle 1", "örnek cümle 2",
               "sizin etiket", "hoca etiket", "sizin not", "hoca not", KARAR_BASLIK, "gerekce"])
    for i, g in enumerate(fark, 1):
        s = hoca[g]["satir"]  # hocanin formundaki bicimler ve ornek cumleler
        ws.append([i, oncelik(g)[0] + 1, g, s[2], s[3], s[4], guncel[g]["etiket"] or "bos", h[g] or "bos",
                   guncel[g]["not"], hoca[g]["not"], "", ""])
    dv = DataValidation(type="list", formula1='"Ü,İ,B,D"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"K2:K{ws.max_row}")
    sari = PatternFill("solid", fgColor="FFF2CC")
    for c, w in zip("ABCDEFGHIJKL", (5, 7, 14, 28, 55, 55, 8, 8, 30, 30, 12, 30)):
        ws.column_dimensions[c].width = w
    for row in ws.iter_rows(min_row=2):
        for hc in (row[3], row[4], row[5], row[8], row[9]):
            hc.alignment = Alignment(wrap_text=True, vertical="top")
        row[10].fill = sari
    for hc in ws[1]:
        hc.font = Font(bold=True)
    ws.freeze_panes = "D2"
    wb.active = 1
    wb.save(LISTE)
    o = Counter(oncelik(g)[:2] for g in fark)
    print(f"\nAnlasmazlik (guncel <-> hoca): {len(fark)} govde -> {LISTE}")
    print(f"  oncelik 1 (2024/2025 asiri): Ü<->İ {o[(0, 0)]}, diger {o[(0, 1)]}")
    print(f"  oncelik 2                  : Ü<->İ {o[(1, 0)]}, diger {o[(1, 1)]}")


def ortak(arg):
    from openpyxl import load_workbook
    guncel, hoca = oku(KULLANICI_GUNCEL), oku(HOCA)
    r = list(load_workbook(arg.excel, read_only=True)["anlasmazlik"].iter_rows(values_only=True))
    j = r[0].index(KARAR_BASLIK)
    karar = {x[2]: norm(x[j]) for x in r[1:] if x[2]}
    sonuc, eksik = {}, []
    for g in guncel:
        if guncel[g]["etiket"] == hoca[g]["etiket"]:
            sonuc[g] = guncel[g]["etiket"]
        elif karar.get(g):
            sonuc[g] = karar[g]
        else:
            eksik.append(g)
    if eksik:
        raise SystemExit(f"{len(eksik)} govdede ortak karar bos: {', '.join(eksik[:20])}"
                         + (" ..." if len(eksik) > 20 else ""))
    wb = load_workbook(KULLANICI_GUNCEL)  # 'bilgi' sayfasi ve bicim alt_sinir_govde.py icin korunur
    ws = wb["isaretleme"]
    bas = [c.value for c in ws[1]]
    je = bas.index("etiket (Ü/İ/B)")
    for row in ws.iter_rows(min_row=2):
        if row[1].value in sonuc:
            row[je].value = sonuc[row[1].value]
    wb.save(ORTAK)
    print(f"-> {ORTAK}: " + ", ".join(f"{e} {c}" for e, c in Counter(sonuc.values()).most_common()))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = p.add_subparsers(dest="komut", required=True)
    alt.add_parser("liste")
    o = alt.add_parser("ortak")
    o.add_argument("excel")
    arg = p.parse_args()
    liste(arg) if arg.komut == "liste" else ortak(arg)


if __name__ == "__main__":
    main()
