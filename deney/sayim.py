#!/usr/bin/env python3
"""
Deney: Modellerin Ekledigi Govdelerin Sayimi (yontem.md 9.1, kurallar 1-3)
=========================================================================
Kurallar sayimdan ONCE onaylandi (kullanici, 2026-12-14; uygulama ayrintilari
2026-12-16). Bu dosya yalnizca kural 1-3'u uygular; DergiPark karsilastirmasi
(kural 4) ve K3 (kural 5) ayri adimlar.

Adimlar:
  govdele  : her metni (orijinal Turkce ozet + her model cevabi) Zemberek ile
             govdelere ayirir (DergiPark analiziyle AYNI fonksiyon: govde_siklik.ozet_coz).
             -> govdeler.json.gz   (Zemberek ortami gerekir; ~20-30 dk)
  isaretci : her model x kosul (K1, K2) icin, her govde:
               b = EKLENEN   (cevapta var, orijinalde yok olan cift sayisi)
               c = CIKARILAN (orijinalde var, cevapta yok olan cift sayisi)
             ANA KURAL (kural 1): tam (binom) McNemar, tek yonlu (b > c);
               teste girenler b + c >= 10; Benjamini-Hochberg q < 0,05 VE b >= 10.
             SAGLAMLIK: b >= 10 ve b >= 3 x c (eski kural); iki listenin ortusmesi.
             KALITE: Zemberek'in tanimadigi kelime orani (orijinal ve her model cevabi).
             NOT: rakam -> yazi ('8' -> 'sekiz') sayi kelimesini EKLENMIS gosterir.
             ORTAK (kural 2): K1'de iki modelde de isaretci olan govdeler.
             -> sayim_isaretci.tsv, sayim_ozet.txt
  k1k2     : kural 3. Her modelde, K1 ya da K2 isaretcisi olan govdeler icin, ayni
             200 ozette govde K1 cevabinda mi K2 cevabinda mi var: iki yonlu tam
             McNemar + ayri BH. -> sayim_k1k2.tsv

Kullanim (deney/ klasorunde):
  ../analiz/zemberek_env/bin/python3 sayim.py govdele
  python3 sayim.py isaretci
  python3 sayim.py k1k2
"""

import argparse
import gzip
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
DENEY = KLASOR / "deney_ornekleri.json"
GOVDELER = KLASOR / "govdeler.json.gz"
ANALIZ = Path(__file__).resolve().parent.parent / "analiz"   # govde_siklik.py burada

MODELLER = ["claude", "chatgpt"]
KOSULLAR = {"K1": "", "K2": "_notr"}          # alan adi = model + ek
EN_AZ_UYUMSUZ = 10        # BH ailesi: b + c >= 10 (yone bakmayan suzgec)
EN_AZ_EKLENEN = 10        # isaretci icin b >= 10 (kullanici: cok seyrek govdeleri elemek)
Q = 0.05                  # Benjamini-Hochberg yanlis kesif orani
SAGLAM_KAT = 3            # saglamlik: b >= 3 x c


# ------------------------------------------------------------------
# 1) Govdeleme (Zemberek)
# ------------------------------------------------------------------

def govdele(arg):
    sys.path.insert(0, str(ANALIZ))
    import logging
    logging.disable(logging.INFO)
    from zemberek import TurkishMorphology
    from govde_siklik import ozet_coz          # DergiPark analizindeki fonksiyonun aynisi
    morfoloji = TurkishMorphology.create_with_defaults()
    veri = json.loads(DENEY.read_text(encoding="utf-8"))
    alanlar = [m + ek for m in MODELLER for ek in list(KOSULLAR.values()) + ["_ceviri"]]
    sonuc, bas = {}, time.time()
    for i, o in enumerate(veri["ornekler"], 1):
        metinler = {"orijinal": o.get("ozet_tr") or ""}
        metinler.update({a: o["cevaplar"].get(a) or "" for a in alanlar})
        kayit = {}
        for ad, metin in metinler.items():
            if not metin.strip():
                continue
            _, _, _, ciftler, n, taninmayan = ozet_coz(morfoloji, metin)
            # govde -> kac kez gecti (K3'teki "1000 kelimede siklik" icin sayilar da saklanir)
            kayit[ad] = {"govde": dict(Counter(g for _, g in ciftler)), "kelime": n,
                         "taninmayan": taninmayan}
        sonuc[str(o["no"])] = kayit
        if i % 20 == 0:
            print(f"  {i}/{len(veri['ornekler'])} ornek ({time.time() - bas:.0f} sn)")
    with gzip.open(GOVDELER, "wt", encoding="utf-8") as f:
        json.dump(sonuc, f, ensure_ascii=False)
    print(f"-> {GOVDELER}")


# ------------------------------------------------------------------
# 2) Istatistik yardimcilari (dis kutuphane gerekmez)
# ------------------------------------------------------------------

def binom_ust(k, n):
    """P(X >= k), X ~ Binom(n, 0,5): tek yonlu tam McNemar p degeri."""
    return sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n


def binom_iki_yon(k, n):
    """Iki yonlu tam McNemar: kucuk kuyrugun iki kati (en fazla 1)."""
    return min(1.0, 2 * min(binom_ust(k, n), binom_ust(n - k, n)))


def bh(p_degerleri):
    """Benjamini-Hochberg: her p icin duzeltilmis q degeri (ayni sirada)."""
    m = len(p_degerleri)
    sira = sorted(range(m), key=lambda i: p_degerleri[i])
    q, en_kucuk = [0.0] * m, 1.0
    for derece in range(m, 0, -1):               # buyukten kucuge: q monoton kalsin
        i = sira[derece - 1]
        en_kucuk = min(en_kucuk, p_degerleri[i] * m / derece)
        q[i] = en_kucuk
    return q


# ------------------------------------------------------------------
# 3) Model isaretcileri (kural 1 ve 2)
# ------------------------------------------------------------------

def kumeler(govdeler, alan):
    """Her iki metni de olan ornekler icin (orijinal govde kumesi, cevap govde kumesi)."""
    return [(set(k["orijinal"]["govde"]), set(k[alan]["govde"]))
            for k in govdeler.values() if "orijinal" in k and alan in k]


def isaretci_tablosu(govdeler, alan):
    ciftler = kumeler(govdeler, alan)
    b, c = Counter(), Counter()
    for orj, cvp in ciftler:
        b.update(cvp - orj)       # eklenen
        c.update(orj - cvp)       # cikarilan
    aday = [g for g in set(b) | set(c) if b[g] + c[g] >= EN_AZ_UYUMSUZ]
    p = [binom_ust(b[g], b[g] + c[g]) for g in aday]
    q = bh(p)
    satirlar = []
    for g, pi, qi in zip(aday, p, q):
        ana = qi < Q and b[g] >= EN_AZ_EKLENEN
        saglam = b[g] >= EN_AZ_EKLENEN and b[g] >= SAGLAM_KAT * c[g]
        satirlar.append(dict(govde=g, b=b[g], c=c[g], p=pi, q=qi, ana=ana, saglam=saglam))
    return len(ciftler), sorted(satirlar, key=lambda s: (s["q"], -s["b"]))


def jaccard(a, b):
    return len(a & b) / len(a | b) if a | b else 1.0


def isaretci(arg):
    govdeler = json.load(gzip.open(GOVDELER, "rt", encoding="utf-8"))
    tum, ozet = [], []
    listeler = {}
    for kosul, ek in KOSULLAR.items():
        for model in MODELLER:
            alan = model + ek
            n, satirlar = isaretci_tablosu(govdeler, alan)
            ana = {s["govde"] for s in satirlar if s["ana"]}
            saglam = {s["govde"] for s in satirlar if s["saglam"]}
            listeler[(kosul, model)] = ana
            for s in satirlar:
                tum.append({"kosul": kosul, "model": model, **s})
            ozet.append(f"{kosul} {model}: {n} cift, teste giren {len(satirlar)} govde; "
                        f"ana kural {len(ana)}, saglamlik (10/3) {len(saglam)}, "
                        f"ortak {len(ana & saglam)} (Jaccard {jaccard(ana, saglam):.2f})")
    # Govdeleme kalitesi: Zemberek'in tanimadigi kelime orani, metin turune gore
    for ad in ["orijinal"] + [m + e for e in list(KOSULLAR.values()) + ["_ceviri"] for m in MODELLER]:
        kel = sum(k[ad]["kelime"] for k in govdeler.values() if ad in k)
        tan = sum(k[ad]["taninmayan"] for k in govdeler.values() if ad in k)
        ozet.append(f"Taninmayan kelime {ad}: {tan}/{kel}" + (f" = %{100 * tan / kel:.2f}" if kel else ""))
    ortak = listeler[("K1", "claude")] & listeler[("K1", "chatgpt")]
    ozet.append(f"ORTAK isaretci (K1, iki modelde de ana kural): {len(ortak)}")
    ozet.append("  " + ", ".join(sorted(ortak)))
    for model, diger in (("claude", "chatgpt"), ("chatgpt", "claude")):
        ozel = listeler[("K1", model)] - listeler[("K1", diger)]
        ozet.append(f"Yalnizca {model} (K1): {len(ozel)}: " + ", ".join(sorted(ozel)))
    with open(KLASOR / "sayim_isaretci.tsv", "w", encoding="utf-8") as f:
        f.write("kosul\tmodel\tgovde\teklenen_b\tcikarilan_c\tp\tq\tana_kural\tsaglamlik_10_3\tortak_K1\n")
        for s in tum:
            f.write(f"{s['kosul']}\t{s['model']}\t{s['govde']}\t{s['b']}\t{s['c']}\t{s['p']:.3g}\t"
                    f"{s['q']:.3g}\t{int(s['ana'])}\t{int(s['saglam'])}\t"
                    f"{int(s['kosul'] == 'K1' and s['govde'] in ortak)}\n")
    (KLASOR / "sayim_ozet.txt").write_text("\n".join(ozet) + "\n", encoding="utf-8")
    print("\n".join(ozet))
    print("-> sayim_isaretci.tsv, sayim_ozet.txt")


# ------------------------------------------------------------------
# 4) K1 <-> K2 dogrudan karsilastirma (kural 3)
# ------------------------------------------------------------------

def k1k2(arg):
    govdeler = json.load(gzip.open(GOVDELER, "rt", encoding="utf-8"))
    tablo = [l.rstrip("\n").split("\t") for l in open(KLASOR / "sayim_isaretci.tsv", encoding="utf-8")]
    baslik, tablo = tablo[0], tablo[1:]
    i_k, i_m, i_g, i_a = (baslik.index(x) for x in ("kosul", "model", "govde", "ana_kural"))
    cikti = ["model\tgovde\tyalniz_K1\tyalniz_K2\tp_iki_yon\tq\tanlamli\tyon"]
    for model in MODELLER:
        test = sorted({r[i_g] for r in tablo if r[i_m] == model and r[i_a] == "1"})
        a1, a2 = model + KOSULLAR["K1"], model + KOSULLAR["K2"]
        ornekler = [k for k in govdeler.values() if a1 in k and a2 in k]
        sonuc = []
        for g in test:
            n10 = sum(1 for k in ornekler if g in k[a1]["govde"] and g not in k[a2]["govde"])
            n01 = sum(1 for k in ornekler if g in k[a2]["govde"] and g not in k[a1]["govde"])
            p = binom_iki_yon(n10, n10 + n01) if n10 + n01 else 1.0
            sonuc.append((g, n10, n01, p))
        q = bh([s[3] for s in sonuc]) if sonuc else []
        anlamli = 0
        for (g, n10, n01, p), qi in sorted(zip(sonuc, q), key=lambda x: x[1]):
            yon = "K1 > K2" if n10 > n01 else ("K2 > K1" if n01 > n10 else "=")
            anlamli += qi < Q
            cikti.append(f"{model}\t{g}\t{n10}\t{n01}\t{p:.3g}\t{qi:.3g}\t{int(qi < Q)}\t{yon}")
        print(f"{model}: {len(ornekler)} ozet, test edilen {len(test)} govde, "
              f"K1-K2 farki anlamli {anlamli}")
    (KLASOR / "sayim_k1k2.tsv").write_text("\n".join(cikti) + "\n", encoding="utf-8")
    print("-> sayim_k1k2.tsv")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("komut", choices=["govdele", "isaretci", "k1k2"])
    arg = p.parse_args()
    {"govdele": govdele, "isaretci": isaretci, "k1k2": k1k2}[arg.komut](arg)


if __name__ == "__main__":
    main()
