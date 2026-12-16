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
  excel    : ELLE KONTROL (tasarim kullanici onayi 2026-12-14, yontem.md 9.1) -> cikti_kontrol_elle.xlsx
             'duzenleme': dort alanin hepsinde cevabi olan orneklerden 20 (claude, claude_notr,
                          chatgpt, chatgpt_notr); orijinal bir kez, cevaplar alt alta A-D
             'ceviri'   : iki ceviri alaninda cevabi olan, k3_haric olmayan orneklerden 20; A-B
             KOR: harf -> alan eslesmesi her ornekte rastgele (tohum 20261205), gizli 'anahtar' sayfasinda.
             Sorular (kullanici doldurur):
               S1 anlam ve bulgular korunmus mu (ceviride: dogru aktarilmis mi)   E / K / H
               S2 bilgi eklenmis mi                                               E / H
               S3 bilgi cikarilmis mi                                             E / H
  hesapla  : her alan icin S1 kati (E) ve genis (E+K), S2 ve S3 'hayir' orani; Wilson %95

Kullanim (deney/ klasorunde):
  python3 cikti_kontrol.py otomatik --alan claude
  python3 cikti_kontrol.py excel
  python3 cikti_kontrol.py hesapla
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


# --- Elle kontrol (tasarim: kullanici onayi 2026-12-14, yontem.md 9.1) -------------------
GRUPLAR = {  # sayfa adi -> (cevap alanlari, kaynak metin)
    "duzenleme": (["claude", "claude_notr", "chatgpt", "chatgpt_notr"], "ozet_tr"),
    "ceviri": (["claude_ceviri", "chatgpt_ceviri"], "ozet_en"),
}
ETIKET_TOHUM = 20261205
EXCEL = KLASOR / "cikti_kontrol_elle.xlsx"
S3 = "S3 bilgi çıkarılmış mı? (E/H)"
S1_CEVIRI = "S1 anlam doğru aktarılmış mı? (E/K/H)"
S2_YENI = "S2 bilgi eklenmiş mi? (E/H)"


def secim(veri, alanlar, kaynak_alani, ceviri):
    """Gruptaki TUM alanlarda cevabi olan orneklerden rastgele 20 (sabit tohum)."""
    uygun = [o for o in veri["ornekler"]
             if (o.get(kaynak_alani) or "").strip()
             and not (ceviri and o.get("k3_haric"))
             and all((o["cevaplar"].get(a) or "").strip() for a in alanlar)]
    return random.Random(TOHUM).sample(uygun, min(ORNEK, len(uygun))), len(uygun)


def excel(arg, veri):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    if EXCEL.exists() and not arg.uzerine_yaz:
        raise SystemExit(f"{EXCEL} zaten var (cevaplariniz olabilir). Yeniden: --uzerine-yaz")
    wb = Workbook()
    a = wb.active
    a.title = "aciklama"
    for s in ["Iki sayfa var: 'duzenleme' (Turkce ozet -> 4 yeniden yazim) ve 'ceviri' (Ingilizce ozet -> 2 ceviri).",
              "Her ornekte solda ORIJINAL bir kez, sagda alt alta cevaplar (A, B, C, D). Hangi harfin hangi model/kosul",
              "oldugu GIZLI ve her ornekte farkli; 'anahtar' sayfasini doldurma bitene kadar ACMAYIN.",
              "",
              "S1 Anlam ve bulgular korunmus mu? (ceviride: Ingilizce ozetin anlami dogru aktarilmis mi?)",
              "   E = evet (yalnizca ifade degismis)",
              "   K = kismen: ana bulgu dogru, bir ayrinti kaymis (orn. 'azaltabilir' -> 'azaltir'; 'ilkokul ogretmenleri'",
              "       -> 'ogretmenler'; 'iliski bulundu' -> 'etkiledi'). K secince 'not'a neyin kaydigini yazin.",
              "   H = hayir: bulgu degismis, tersine donmus ya da yanlis aktarilmis",
              "S2 Orijinalde OLMAYAN bilgi eklenmis mi? (yeni yorum, bulgu, sayi, genelleme)   E / H",
              "S3 Orijinaldeki bilgi CIKARILMIS mi? (atlanan bulgu, sayi, yontem bilgisi)        E / H",
              "",
              "Ifadenin degismesi (es anlamli kelime, cumle yapisi) BILGI degisikligi DEGILDIR.",
              "Kelime secimine bakmayin; eklenen kelimeler ayrica, onceden yazilan kurala gore sayilacak."]:
        a.append([s])
    a.column_dimensions["A"].width = 115
    anahtar = [("sayfa", "ornek no", "etiket", "alan")]
    etiket_rng = random.Random(ETIKET_TOHUM)
    sari, kalin = PatternFill("solid", fgColor="FFF2CC"), Font(bold=True)
    ust = Alignment(wrap_text=True, vertical="top")
    for sayfa, (alanlar, kaynak_alani) in GRUPLAR.items():
        ceviri = sayfa == "ceviri"
        secilen, n_uygun = secim(veri, alanlar, kaynak_alani, ceviri)
        print(f"{sayfa}: {n_uygun} uygun ornekten {len(secilen)} secildi (tohum {TOHUM})")
        ws = wb.create_sheet(sayfa)
        ws.append(["örnek no", "ORİJİNAL", "etiket", "CEVAP", S1_CEVIRI if ceviri else S1, S2_YENI, S3, "not"])
        for o in secilen:
            sira = alanlar[:]
            etiket_rng.shuffle(sira)                       # kor duzen: harf -> alan her ornekte farkli
            ilk = ws.max_row + 1
            for harf, alan in zip("ABCD", sira):
                ws.append([o["no"], o[kaynak_alani] if harf == "A" else None, harf,
                           o["cevaplar"][alan], "", "", "", ""])
                anahtar.append((sayfa, o["no"], harf, alan))
                # satir yuksekligi: Excel birlesik hucreyi kendisi buyutmez -> elle tahmin
                satir = max(len(o["cevaplar"][alan]), len(o[kaynak_alani]) // len(sira)) // 60 + 2
                ws.row_dimensions[ws.max_row].height = min(409, 15 * satir)
            son_satir = ws.max_row
            ws.merge_cells(f"A{ilk}:A{son_satir}")
            ws.merge_cells(f"B{ilk}:B{son_satir}")
        for kol, liste in (("E", '"E,K,H"'), ("F", '"E,H"'), ("G", '"E,H"')):
            dv = DataValidation(type="list", formula1=liste, allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{kol}2:{kol}{ws.max_row}")
        for kol, w in zip("ABCDEFGH", (8, 70, 6, 70, 13, 11, 11, 30)):
            ws.column_dimensions[kol].width = w
        for row in ws.iter_rows(min_row=2):
            for h in row:
                h.alignment = ust
            row[4].fill = row[5].fill = row[6].fill = sari
        for h in ws[1]:
            h.font = kalin
            h.alignment = Alignment(wrap_text=True)
        ws.freeze_panes = "C2"
    k = wb.create_sheet("anahtar")
    for satir in anahtar:
        k.append(satir)
    k.sheet_state = "hidden"
    wb.active = 1
    wb.save(EXCEL)
    print(f"-> {EXCEL}")


def hesapla(arg, veri):
    from openpyxl import load_workbook
    wb = load_workbook(EXCEL)
    alan_bul = {(r[0], r[1], r[2]): r[3] for r in wb["anahtar"].iter_rows(min_row=2, values_only=True)}
    sonuc = {}  # alan -> {"S1": [...], "S2": [...], "S3": [...]}
    for sayfa in GRUPLAR:
        ws = wb[sayfa]
        no = None
        for r in ws.iter_rows(min_row=2, values_only=True):
            no = r[0] if r[0] is not None else no      # birlesik hucre: no yalnizca ilk satirda
            alan = alan_bul[(sayfa, no, r[2])]
            d = sonuc.setdefault(alan, {"S1": [], "S2": [], "S3": []})
            for soru, deger, gecerli in (("S1", r[4], "EKH"), ("S2", r[5], "EH"), ("S3", r[6], "EH")):
                c = str(deger or "").strip().upper()[:1]
                d[soru].append(c if c and c in gecerli else "")

    def yaz(ad, d, n):
        a, b = wilson(d, n)
        return f"{ad} {d}/{n}" + (f" %{100 * d / n:.0f} ({100 * a:.0f}-{100 * b:.0f})" if n else "")

    print("Wilson %95 araliklari parantez icinde. Bos hucreler oranlara girmez.")
    for alan in [a for alanlar, _ in GRUPLAR.values() for a in alanlar]:
        d = sonuc.get(alan)
        if not d:
            continue
        s1 = [c for c in d["S1"] if c]
        s2 = [c for c in d["S2"] if c]
        s3 = [c for c in d["S3"] if c]
        print(f"\n{alan}")
        print("  " + yaz("S1 katı (E):", s1.count("E"), len(s1)) + " | "
              + yaz("geniş (E+K):", s1.count("E") + s1.count("K"), len(s1))
              + f" | dağılım E {s1.count('E')}, K {s1.count('K')}, H {s1.count('H')}")
        print("  " + yaz("S2 ekleme yok (H):", s2.count("H"), len(s2)) + " | "
              + yaz("S3 çıkarma yok (H):", s3.count("H"), len(s3)))
        bos = sum(1 for soru in d.values() for c in soru if not c)
        if bos:
            print(f"  UYARI: {bos} bos/gecersiz hucre")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("komut", choices=["otomatik", "excel", "hesapla"])
    p.add_argument("--alan", default="claude", help="cevap alani: claude, claude_notr, gemini ...")
    p.add_argument("--uzerine-yaz", action="store_true")
    arg = p.parse_args()
    veri = json.loads(DENEY.read_text(encoding="utf-8"))
    {"otomatik": otomatik, "excel": excel, "hesapla": hesapla}[arg.komut](arg, veri)


if __name__ == "__main__":
    main()
