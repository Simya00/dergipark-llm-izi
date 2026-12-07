#!/usr/bin/env python3
"""
Gondermeden Once Ornek Kontrolu (2026-12-06)
============================================
Hicbir yere istek GONDERMEZ, para harcamaz. deney_ornekleri.json'daki orijinal
metinlere bakar (model cevaplarina bakmaz):

  1. ozet_tr (K1, K2'nin girdisi): Turkce mi, 400-1500 karakter mi
     (ornek seciminin AYNI kurallari; yeni esik yok)
  2. ozet_en (K3'un girdisi, --kosullar-ekle sonrasi): bos mu, Ingilizce mi,
     ozet_tr ile ayni metin mi, 400 karakterden (TR alt siniri) kisa mi, noktalama ile bitmiyor mu
     (kesik olabilir). Hicbir ornek otomatik cikarilmaz.
  3. ayni dergiden iki ornek var mi
  4. --yedek verilirse: yedekte olmayan (YENI gelen) ornekleri listeler ve
     okumaniz icin yeni_ornekler.xlsx yazar (solda TR, sagda EN ozet).

Kullanim (deney/ klasorunde):
  python3 ornek_kontrol.py --yedek deney_ornekleri_yedek_2026-12-06.json
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
sys.path.insert(0, str(KLASOR.parent / "toplama"))
from oai_ayristir import dil_kesin, dil_tahmin  # noqa: E402

DENEY = KLASOR / "deney_ornekleri.json"
MIN, MAX = 400, 1500  # deney_hazirla.py varsayilanlari (secim kurali)
EN_KISA = MIN                           # kullanici (2026-12-07): Turkce ozetle AYNI alt sinir (400); yalnizca "bakilacak" listesi
BITIS = (".", "!", "?", ")", "]", '"', "”", "’", "'")  # bunlarla bitmeyen EN ozet "kesik olabilir"


def sorunlar(o):
    s = []
    tr = (o.get("ozet_tr") or "").strip()
    if not (MIN <= len(tr) <= MAX):
        s.append(f"TR uzunluk {len(tr)}")
    if not (dil_tahmin(tr) == "tr" and dil_kesin(tr) != "en"):
        s.append("TR ozet Turkce DEGIL")
    if "ozet_en" in o:
        en = (o.get("ozet_en") or "").strip()
        if not en:
            s.append("EN ozet BOS (K3 gonderilemez)")
        elif en == tr:
            s.append("EN ozet = TR ozet")
        elif dil_tahmin(en) != "en":
            s.append(f"EN ozet Ingilizce DEGIL ({dil_tahmin(en)})")
        if en and len(en) < EN_KISA:
            s.append(f"EN ozet KISA ({len(en)} karakter)")
        if en and not en.rstrip().endswith(BITIS):
            s.append("EN ozet KESIK olabilir (son: ..." + en[-30:] + ")")
    return s


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--yedek", help="degistirmeden onceki kopya; yeni gelenleri bulmak icin")
    arg = p.parse_args()
    veri = json.loads(DENEY.read_text(encoding="utf-8"))
    ornekler = veri["ornekler"]
    print(f"{len(ornekler)} ornek; komutlar: {', '.join(veri.get('komutlar', {})) or 'YOK (--kosullar-ekle calismamis)'}")

    bulgu = {o["no"]: sorunlar(o) for o in ornekler}
    sorunlu = {n: s for n, s in bulgu.items() if s}
    print(f"Sorunlu ornek: {len(sorunlu)}")
    for n, s in sorted(sorunlu.items()):
        print(f"  #{n}: " + " | ".join(s))
    cift = [d for d, c in Counter(o["dergi_kodu"] for o in ornekler).items() if c > 1]
    print(f"Ayni dergiden birden fazla ornek: {len(cift)}" + (f" ({', '.join(cift)})" if cift else ""))

    if not arg.yedek:
        return
    eski = {o["oai_id"] for o in json.loads(Path(arg.yedek).read_text(encoding="utf-8"))["ornekler"]}
    yeni = [o for o in ornekler if o["oai_id"] not in eski]
    print(f"\nYeni gelen ornek: {len(yeni)} -> " + ", ".join(f"#{o['no']}" for o in yeni))
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = "yeni_ornekler"
    ws.append(["örnek no", "dergi", "yıl", "TÜRKÇE ÖZET (K1, K2)", "İNGİLİZCE ÖZET (K3)",
               "otomatik bulgu", "sorun var mı? (E/H)", "not"])
    for o in yeni:
        ws.append([o["no"], o["dergi_kodu"], o.get("yil"), o["ozet_tr"], o.get("ozet_en", "(henuz eklenmedi)"),
                   " | ".join(bulgu[o["no"]]) or "-", "", ""])
    for c, w in zip("ABCDEFGH", (8, 10, 6, 70, 70, 25, 12, 30)):
        ws.column_dimensions[c].width = w
    sari = PatternFill("solid", fgColor="FFF2CC")
    for row in ws.iter_rows(min_row=2):
        for h in (row[3], row[4], row[5], row[7]):
            h.alignment = Alignment(wrap_text=True, vertical="top")
        row[6].fill = sari
    for h in ws[1]:
        h.font = Font(bold=True)
    ws.freeze_panes = "D2"
    hedef = KLASOR / "yeni_ornekler.xlsx"
    wb.save(hedef)
    print(f"-> {hedef}")


if __name__ == "__main__":
    main()
