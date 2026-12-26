#!/usr/bin/env python3
"""
Alt Sinir, Govde Duzeyi (on kayit: notlar/yontem.md §6.2, 2026-11-22)
====================================================================
"Ozetlerin EN AZ yuzde kacinda LLM izi var?" Kobak vd.'nin frekans farki:
isaretci govdelerden EN AZ BIRINI iceren ozet orani p, ayni karsi-olgusal q
(taban T-2, egilim T-3 -> T-2, iki yil ileri) ve

    alt sinir = Delta = p_T - q_T        (Kobak vd. gibi; 1 - q'ya bolunmez)

Isaretciler: elle isaretlemede Ü (uslup) denen govdeler (isaretleme Excel'i).

A) ANA SONUC, CAPRAZ (on kayit karari 1-A): secim yili S ile olcum yili M farkli.
     S = 2024 -> M = 2025  ve  S = 2025 -> M = 2024.
   Isaretci: Ü + S yilinda Kobak kuralina gore asiri + taban yilinda (2022)
   ozetlerin %10'undan azinda gecen (karar 2: X = %10; tek sabit esik, tarama yok).
C) KARSILASTIRMA, Kobak vd. ile birebir (karar 1-C): secim ve olcum AYNI yil T;
   Ü + T'de asiri govdeler, T yilindaki sikliklarina gore 11 esikle (0,0002 ... 0,5)
   gruplanir, her esik icin Delta; raporlanan en buyuk Delta ("iyimser").

Olcum, govde sayiminin makale basina sonuclarindan (govde_parcalar/, SURUM 2):
her makalenin govde kumesi. --dergiler ile panel (karar 3: kisa panel sagamlik).
Yumusatma Kobak vd. gibi (sayi + 1) / (ozet + 1).

PLASEBO (ek on kayit §6.2.1): A icin 2018-2022 komsu yil ciftleri (8 deger; taban
min(S, M) - 2), C icin T = 2018-2022 (5 deger), birebir ayni adimlar. Ana sonuc,
plasebo degerlerinin en buyugunu gecmeli.

Kullanim (analiz/ klasorunde; Zemberek gerekmez):
  python3 alt_sinir_govde.py
  python3 alt_sinir_govde.py --dergiler dergi_paneli_tr_kisa.txt
  # EK (seffaflik; kullanicinin etiketleriyle, 2026-12-14 karari):
  python3 alt_sinir_govde.py --isaretleme isaretleme_kayit/isaretleme_tr_govde_2026-11-26.xlsx
  python3 alt_sinir_govde.py --x-esigi 0.05      # saglamlik (on kayit karar 2): %5 ve %20
  python3 alt_sinir_govde.py --en-kisa-govde 3   # duyarlilik: 3 harften kisa govdeler disarida

DUYARLILIK (2026-12-04, kullanici karari, SONUCLAR GORULDUKTEN SONRA eklendi):
--en-kisa-govde N, N harften kisa govdeleri Ü kumesinden cikarir (orn. bu, el, aç).
Ana sonuc ON KAYITTAKI haldir (sinir yok, varsayilan 1); bu yalniz sonucun birkac
kisa govdeye dayanip dayanmadigini gosterir. Zemberek'in yeniden calismasi gerekmez.
"""

import argparse
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

from asiri_kullanim import oku
from govde_siklik import PARCA_KLASORU, SURUM
from kelime_siklik import dergi_filtresi

KLASOR = Path(__file__).resolve().parent
# 2026-12-14 karari (kullanici): ANA sonuc HOCANIN KOR etiketleriyle; kullanicinin etiketleri
# yalnizca ekte (seffaflik). Asiri yillar hoca dosyasinda yok -> her zaman kullanici dosyasinin
# 'bilgi' sayfasindan (ayni 379 govde; hoca dosyasi karisik sirali, eslesme govde adiyla).
VARSAYILAN_EXCEL = KLASOR / "isaretleme_kayit" / "isaretleme_tr_govde_hoca_kor_2026-12-02.xlsx"
KULLANICI_EXCEL = KLASOR / "isaretleme_kayit" / "isaretleme_tr_govde_2026-11-26.xlsx"
TABAN_YILI, X_ESIGI = 2022, 0.10           # on kayit karari 2
KOBAK_ESIKLERI = [0.0002, 0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5]
CAPRAZ = [(2024, 2025), (2025, 2024)]      # (secim yili, olcum yili)
# PLASEBO (ek on kayit, yontem.md §6.2.1, 2026-11-28): LLM oncesi yillarda AYNI adimlar.
# Kural: ana sonuc, plasebo degerlerinin EN BUYUGUNU gecmezse "LLM izi" diye yorumlanmaz.
PLASEBO_YILLARI = range(2018, 2023)        # 2018-2022
A_PLASEBO = [c for a in range(2018, 2022) for c in ((a, a + 1), (a + 1, a))]  # komsu yillar, iki yon


def etiketleri_oku(yol, yillar_yolu=KULLANICI_EXCEL):
    """govde -> (etiket, Kobak'a gore asiri oldugu yillar).
    Etiket: verilen dosyadan (hoca: '2_isaretleme' sayfasi, sutun 'etiket (Ü/İ/B/D)';
    kullanici: 'isaretleme' sayfasi, sutun 'etiket (Ü/İ/B)'). Asiri yillar: kullanici dosyasinin
    'bilgi' sayfasi. Iki dosyanin govde kumesi ayni degilse durur."""
    from collections import Counter as _C
    from openpyxl import load_workbook
    wb = load_workbook(yol, read_only=True)
    sayfa = "isaretleme" if "isaretleme" in wb.sheetnames else "2_isaretleme"
    satirlar = list(wb[sayfa].iter_rows(values_only=True))
    wb.close()
    j = next(i for i, b in enumerate(satirlar[0]) if str(b or "").startswith("etiket (Ü/İ/B"))
    ham = {r[1]: str(r[j] or "").strip() for r in satirlar[1:] if r[1]}
    etiket = {g: h.upper()[:1].replace("I", "İ").replace("U", "Ü") for g, h in ham.items()}
    # Sessiz hata onlemi: etiket sayimi basilir; beklenmeyen etiket varsa durulur (2026-12-26 kod incelemesi)
    sayim = _C(etiket.values())
    print(f"Etiket sayimi ({Path(yol).name}): " + ", ".join(f"{e or 'ETIKETSIZ'}: {n}" for e, n in sorted(sayim.items())))
    beklenmeyen = {e: n for e, n in sayim.items() if e not in {"Ü", "İ", "B", "D", ""}}
    if beklenmeyen:
        raise SystemExit(f"Beklenmeyen etiket(ler): {beklenmeyen}; ham degerler: "
                         f"{sorted({h for g, h in ham.items() if etiket[g] in beklenmeyen})}")
    uzun = sorted({h for h in ham.values() if len(h) > 1})
    if uzun:
        print(f"  DIKKAT: tek harften uzun ham etiket (yalniz ilk harf alindi): {uzun}")
    wb2 = load_workbook(yillar_yolu, read_only=True)
    bilgi = list(wb2["bilgi"].iter_rows(values_only=True))
    wb2.close()
    k = bilgi[0].index("asiri yillar")

    def yil_kumesi(h):
        """'2018, 2024' ya da 2024.0 / bos hucre: ondalik ve bos hucre hata vermesin, bos sayilsin ve raporlansin."""
        if h is None or str(h).strip() in ("", "None"):
            return set()
        return {int(float(y)) for y in str(h).split(",") if y.strip()}
    yillar = {r[1]: yil_kumesi(r[k]) for r in bilgi[1:] if r[1]}
    bos_yil = sum(1 for v in yillar.values() if not v)
    if bos_yil:
        print(f"  DIKKAT: 'asiri yillar' hucresi bos olan govde: {bos_yil}")
    if set(etiket) != set(yillar):
        raise SystemExit(f"Govde kumeleri farkli: {len(set(etiket) ^ set(yillar))} govde (etiket: {yol})")
    print(f"Etiketler: {Path(yol).name} ({sayfa}); asiri yillar: {Path(yillar_yolu).name}")
    return etiket, yillar


def karsi_olgusal_T(p, T):
    return p[T - 2] + 2 * max(p[T - 2] - p[T - 3], 0)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--isaretleme", default=str(VARSAYILAN_EXCEL))
    a.add_argument("--siklik", default="siklik_tr_govde.tsv.gz", help="taban ve hedef yil sikliklari (tum veri)")
    a.add_argument("--dergiler", help="olcum yalnizca bu dergilerde (orn. dergi_paneli_tr_kisa.txt)")
    a.add_argument("--en-kisa-govde", type=int, default=1,
                   help="duyarlilik: bundan kisa govdeler Ü kumesinden cikar (varsayilan 1 = on kayit, sinir yok)")
    a.add_argument("--x-esigi", type=float, default=X_ESIGI,
                   help="saglamlik (on kayit §6.2 karar 2): tabanda bu orandan sik gecen govdeler hesaba girmez; "
                        "ana sonuc 0.10 (varsayilan), saglamlik 0.05 ve 0.20")
    arg = a.parse_args()
    x_esigi = arg.x_esigi

    etiket, asiri_yil = etiketleri_oku(arg.isaretleme)
    uslup = {g for g, e in etiket.items() if e == "Ü"}
    cikarilan = sorted(g for g in uslup if len(g) < arg.en_kisa_govde)
    uslup -= set(cikarilan)
    belge, sayi = oku(KLASOR / arg.siklik)
    siklik = lambda g, y: sayi.get(g, {}).get(y, 0) / belge[y]  # ham oran (secim kurallari icin)

    kumeler = {}  # ad -> isaretci govde kumesi
    for S, M in CAPRAZ + A_PLASEBO:
        taban = min(S, M) - 2  # ana sonucta 2022 (= TABAN_YILI); plaseboda ayni kural
        kumeler[f"A {S}->{M}"] = {g for g in uslup if S in asiri_yil.get(g, ()) and siklik(g, taban) < x_esigi}
    if not all(min(S, M) - 2 == TABAN_YILI for S, M in CAPRAZ):   # assert degil: python -O ile silinmesin
        raise SystemExit("Capraz secimlerde taban yili 2022 degil; X esigi kurali varsayimi bozuldu.")
    for T in [*PLASEBO_YILLARI, 2024, 2025]:
        for c in KOBAK_ESIKLERI:
            kumeler[f"C {T} <{c}"] = {g for g in uslup if T in asiri_yil.get(g, ()) and siklik(g, T) < c}

    dergiler = dergi_filtresi(arg.dergiler)
    ozet, isaretli = Counter(), defaultdict(Counter)
    parcalar = sorted(PARCA_KLASORU.glob("*.json.gz"))
    if not parcalar:
        raise SystemExit(f"{PARCA_KLASORU} bos: govde sayimi (govde_siklik.py sayim) gerekli.")
    for p in parcalar:
        with gzip.open(p, "rt", encoding="utf-8") as f:
            d = json.load(f)
        if d.get("surum") != SURUM:
            raise SystemExit(f"{p} eski bicimde.")
        for yil, dergi, govdeler, _, _ in d["makaleler"]:
            if dergiler is not None and dergi not in dergiler:
                continue
            ozet[yil] += 1
            gs = set(govdeler)
            for ad, kume in kumeler.items():
                if kume and not kume.isdisjoint(gs):
                    isaretli[ad][yil] += 1

    def oran(ad):
        return {y: (isaretli[ad][y] + 1) / (ozet[y] + 1) for y in ozet}

    print(f"Olcum: {'tum veri' if dergiler is None else arg.dergiler} "
          f"| yila gore ozet sayisi: " + ", ".join(f"{y}:{ozet[y]}" for y in sorted(ozet) if 2015 <= y <= 2025))
    if arg.en_kisa_govde > 1:
        print(f"DUYARLILIK ANALIZI (ana sonuc DEGIL): {arg.en_kisa_govde} harften kisa "
              f"{len(cikarilan)} govde cikarildi: {', '.join(cikarilan)}")
    print(f"Ü govde: {len(uslup)} | formul: Delta = p_T - q_T (Kobak vd.), q: taban T-2, egilim T-3 -> T-2\n")

    print(f"A) ANA SONUC — capraz secim (secim yili != olcum yili), tabanda (2022) < %{100 * x_esigi:g}"
          + ("" if x_esigi == X_ESIGI else "  [SAGLAMLIK; on kayitli ana esik %10]") + ":")
    for S, M in CAPRAZ:
        ad = f"A {S}->{M}"
        p = oran(ad)
        q = karsi_olgusal_T(p, M)
        print(f"  {S}'te secilen {len(kumeler[ad])} govdeyle {M}: p = {p[M]:.4f}, q = {q:.4f}, "
              f"ALT SINIR = {p[M] - q:+.4f} ({100 * (p[M] - q):.1f}%)")
        print("    yillara gore p: " + ", ".join(f"{y}:{p[y]:.3f}" for y in sorted(p) if 2015 <= y <= 2025))
        print("    govdeler: " + ", ".join(sorted(kumeler[ad])))

    print("\nC) Kobak vd. ile birebir (ayni yil secim ve olcum; 11 esik, en buyuk Delta = iyimser):")
    for T in (2024, 2025):
        print(f"  {T}:  {'esik':>7} {'govde':>6} {'p':>7} {'q':>7} {'Delta':>7}")
        en_iyi = None
        for c in KOBAK_ESIKLERI:
            ad = f"C {T} <{c}"
            p = oran(ad)
            q = karsi_olgusal_T(p, T)
            dlt = p[T] - q
            en_iyi = max(en_iyi or (dlt, c), (dlt, c))
            print(f"       {c:>7} {len(kumeler[ad]):>6} {p[T]:>7.4f} {q:>7.4f} {dlt:>+7.4f}")
        print(f"     en buyuk Delta: {en_iyi[0]:+.4f} ({100 * en_iyi[0]:.1f}%), esik {en_iyi[1]}")

    def delta_A(S, M):
        p = oran(f"A {S}->{M}")
        return p[M] - karsi_olgusal_T(p, M)

    def delta_C(T):
        sonuc = []
        for c in KOBAK_ESIKLERI:
            p = oran(f"C {T} <{c}")
            sonuc.append((p[T] - karsi_olgusal_T(p, T), c))
        return max(sonuc)

    print("\nPLASEBO (ek on kayit §6.2.1; LLM oncesi yillarda ayni adimlar):")
    print("  A) capraz secim, komsu yillar:")
    pa = []
    for S, M in A_PLASEBO:
        d = delta_A(S, M)
        pa.append(d)
        print(f"     {S}->{M}: {len(kumeler[f'A {S}->{M}']):>4} govde  Delta = {100 * d:+.1f}%")
    print(f"     plasebo en buyuk: {100 * max(pa):+.1f}%")
    for S, M in CAPRAZ:
        d = delta_A(S, M)
        print(f"     ANA {S}->{M}: {100 * d:+.1f}% ({len(kumeler[f'A {S}->{M}'])} govde)  -> "
              f"{'GECIYOR' if d > max(pa) else 'GECMIYOR'}")
    print("  C) Kobak ile birebir (ayni yil, 11 esik, en buyuk Delta):")
    pc = []
    for T in PLASEBO_YILLARI:
        d, c = delta_C(T)
        pc.append(d)
        print(f"     {T}: Delta = {100 * d:+.1f}% (esik {c}, {len(kumeler[f'C {T} <{c}'])} govde)")
    print(f"     plasebo en buyuk: {100 * max(pc):+.1f}%")
    for T in (2024, 2025):
        d, c = delta_C(T)
        print(f"     ANA {T}: {100 * d:+.1f}% (esik {c}, {len(kumeler[f'C {T} <{c}'])} govde)  -> "
              f"{'GECIYOR' if d > max(pc) else 'GECMIYOR'}")


if __name__ == "__main__":
    main()
