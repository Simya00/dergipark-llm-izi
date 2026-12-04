#!/usr/bin/env python3
"""
Model Ciktilarinin Kalite Kontrolu (2026-12-04)
===============================================
Kelime saymadan ONCE: model gorevi dogru yapti mi? (anlam ve bulgular korunmus mu,
bilgi eklenmis/cikarilmis mi). Iki parca:

  otomatik : her cevap icin bilgisayarin yakalayabildikleri (insan okumasi yerine GECMEZ):
             - bos cevap
             - uzunluk orani (cevap / orijinal, karakter) %70'in altinda ya da %140'in ustunde
             - SAYI kaybi/eklenmesi: orijinaldeki sayilardan cevapta olmayan ya da cevapta
               olup orijinalde olmayan (orn. "n=120", "%45", "2019") -> bulgu degismis olabilir
             - baslik/aciklama izi: ilk satir "Özet", "Düzenlenmiş", "İşte", "#", "**" ile basliyor
             - Ingilizce kayma: cevapta sik Ingilizce kelimelerin (the, and, of...) orani > %5
             ESIKLER (%70, %140, %5) CLAUDE'UN SECIMI; yalnizca "bakilacaklar" listesi uretir.
  excel    : rastgele 20 ornek (tohum 20261204) -> cikti_kontrol_<alan>.xlsx
             sol: orijinal, sag: model cevabi; iki soru (kullanici doldurur):
               S1 anlam ve bulgular korunmus mu?          E / H / K (kismen)
               S2 bilgi eklenmis ya da cikarilmis mi?     E / H
  hesapla  : doldurulmus Excel'den oranlar ve Wilson %95 araligi

Kullanim (deney/ klasorunde):
  python3 cikti_kontrol.py otomatik --alan claude
  python3 cikti_kontrol.py excel --alan claude
  python3 cikti_kontrol.py hesapla --alan claude
"""

import argparse
import json
import math
import random
import re
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
DENEY = KLASOR / "deney_ornekleri.json"
TOHUM, ORNEK = 20261204, 20
ALT_ORAN, UST_ORAN, EN_ESIK = 0.70, 1.40, 0.05   # Claude'un secimi
SAYI = re.compile(r"\d+(?:[.,]\d+)*")
EN_SIK = {"the", "and", "of", "to", "in", "is", "was", "were", "with", "for", "that", "this"}
BASLIK = re.compile(r"^\s*(#|\*\*|özet\b|düzenlenmiş|duzenlenmis|işte|iste\b|abstract\b)", re.I)
S1, S2 = "S1 anlam ve bulgular korunmuş mu? (E/H/K)", "S2 bilgi eklenmiş ya da çıkarılmış mı? (E/H)"


def kaynak(o, alan):
    return o.get("ozet_en") if alan.endswith("_ceviri") else o.get("ozet_tr")


def sayilar(metin):
    return {s.replace(",", ".") for s in SAYI.findall(metin or "")}


def wilson(d, n, z=1.96):
    if not n:
        return 0.0, 0.0
    p = d / n
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    o = (p + z * z / (2 * n)) / (1 + z * z / n)
    return o - m, o + m


def otomatik(arg, veri):
    sorunlar, n = [], 0
    for o in veri["ornekler"]:
        cevap, orj = (o["cevaplar"].get(arg.alan) or "").strip(), (kaynak(o, arg.alan) or "").strip()
        if not orj:
            continue
        n += 1
        s = []
        if not cevap:
            s.append("BOS")
        else:
            oran = len(cevap) / len(orj)
            if not ALT_ORAN <= oran <= UST_ORAN:
                s.append(f"uzunluk x{oran:.2f}")
            if not arg.alan.endswith("_ceviri"):  # ceviride sayi bicimi degisebilir; yine de bakilir
                kayip, ek = sayilar(orj) - sayilar(cevap), sayilar(cevap) - sayilar(orj)
                if kayip:
                    s.append("kaybolan sayi: " + ", ".join(sorted(kayip)[:6]))
                if ek:
                    s.append("eklenen sayi: " + ", ".join(sorted(ek)[:6]))
            if BASLIK.match(cevap.splitlines()[0]):
                s.append("baslik/aciklama izi: " + cevap.splitlines()[0][:40])
            kelimeler = re.findall(r"[a-zçğıöşü]+", cevap.lower())
            if kelimeler and sum(k in EN_SIK for k in kelimeler) / len(kelimeler) > EN_ESIK:
                s.append("Ingilizce kayma")
        if s:
            sorunlar.append((o["no"], s))
    print(f"{arg.alan}: {n} ornek, bakilacak {len(sorunlar)}")
    for no, s in sorunlar:
        print(f"  #{no}: " + " | ".join(s))


def excel(arg, veri):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    hedef = KLASOR / f"cikti_kontrol_{arg.alan}.xlsx"
    if hedef.exists() and not arg.uzerine_yaz:
        raise SystemExit(f"{hedef} zaten var (cevaplariniz olabilir). Yeniden: --uzerine-yaz")
    dolu = [o for o in veri["ornekler"] if (o["cevaplar"].get(arg.alan) or "").strip()]
    secilen = random.Random(TOHUM).sample(dolu, min(ORNEK, len(dolu)))
    wb = Workbook()
    a = wb.active
    a.title = "aciklama"
    for s in ["Her satirda solda ORIJINAL ozet, sagda modelin yeniden yazdigi metin var.",
              "S1: Anlam ve bulgular korunmus mu?  E = evet, H = hayir, K = kismen (kucuk bir anlam kaymasi).",
              "S2: Bilgi eklenmis ya da cikarilmis mi? (yeni bulgu, yorum, sayi; ya da bir cumlenin/bulgunun atlanmasi)",
              "     E = evet, H = hayir. Ifadenin degismesi (es anlamli kelime, cumle yapisi) BILGI degisikligi DEGILDIR.",
              "Ne gorduyseniz 'not' sutununa kisaca yazin.",
              "DIKKAT: Kelime secmeyin ('su kelimeyi cok eklemis' gibi); bu kontrol yalnizca gorevin dogru yapilip",
              "yapilmadigini olcer. Eklenen kelimeler ayrica, onceden yazilan kurala gore sayilacak."]:
        a.append([s])
    a.column_dimensions["A"].width = 110
    ws = wb.create_sheet("kontrol")
    ws.append(["no", "örnek no", "ORİJİNAL", "MODEL CEVABI", S1, S2, "not"])
    for i, o in enumerate(secilen, 1):
        ws.append([i, o["no"], kaynak(o, arg.alan), o["cevaplar"][arg.alan], "", "", ""])
    for kol, liste in (("E", '"E,H,K"'), ("F", '"E,H"')):
        dv = DataValidation(type="list", formula1=liste, allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{kol}2:{kol}{ws.max_row}")
    sari = PatternFill("solid", fgColor="FFF2CC")
    for kol, w in zip("ABCDEFG", (5, 8, 70, 70, 14, 14, 30)):
        ws.column_dimensions[kol].width = w
    for row in ws.iter_rows(min_row=2):
        for h in (row[2], row[3], row[6]):
            h.alignment = Alignment(wrap_text=True, vertical="top")
        row[4].fill = row[5].fill = sari
    for h in ws[1]:
        h.font = Font(bold=True)
        h.alignment = Alignment(wrap_text=True)
    ws.freeze_panes = "C2"
    wb.active = 1
    wb.save(hedef)
    print(f"-> {hedef} ({len(secilen)} ornek, tohum {TOHUM})")


def hesapla(arg, veri):
    from openpyxl import load_workbook
    r = list(load_workbook(KLASOR / f"cikti_kontrol_{arg.alan}.xlsx", read_only=True)["kontrol"]
             .iter_rows(values_only=True))
    i1, i2 = r[0].index(S1), r[0].index(S2)
    c1 = [str(x[i1] or "").strip().upper()[:1] for x in r[1:] if x[0]]
    c2 = [str(x[i2] or "").strip().upper()[:1] for x in r[1:] if x[0]]
    n1 = [c for c in c1 if c in "EHK" and c]
    n2 = [c for c in c2 if c in "EH" and c]
    for ad, cevaplar, iyi in (("S1 anlam korunmus (E)", n1, "E"), ("S2 bilgi degismemis (H)", n2, "H")):
        d, n = cevaplar.count(iyi), len(cevaplar)
        a, b = wilson(d, n)
        print(f"{ad}: {d}/{n}" + (f" = %{100 * d / n:.0f} (Wilson %95 {100 * a:.0f}-{100 * b:.0f})" if n else ""))
    print(f"S1 dagilim: E {n1.count('E')}, K {n1.count('K')}, H {n1.count('H')}; bos {len(c1) - len(n1)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("komut", choices=["otomatik", "excel", "hesapla"])
    p.add_argument("--alan", default="claude", help="cevap alani: claude, claude_duzelt, gemini ...")
    p.add_argument("--uzerine-yaz", action="store_true")
    arg = p.parse_args()
    veri = json.loads(DENEY.read_text(encoding="utf-8"))
    {"otomatik": otomatik, "excel": excel, "hesapla": hesapla}[arg.komut](arg, veri)


if __name__ == "__main__":
    main()
