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
  dergipark: kural 4 (yontem.md §9.1 madde 4 ve 2026-12-26 ayrintilari): ortak isaretcilerin
             DergiPark'ta 2024/2025 asiri cikma orani, yakin-siklik eslestirmeli permutasyon p,
             Ü sartli oran, ters yon. -> sayim_dergipark.txt, sayim_dergipark_komsu.tsv
  k3       : kural 5: K3 (ceviri) Ü govde sikligi, Wilcoxon + Holm + etki buyuklugu, govde govde
             tablo, K3 ornegi ↔ disi karsilastirmasi. -> sayim_k3.txt, sayim_k3_govde.tsv
  k1k2     : kural 3. Her modelde, K1 ya da K2 isaretcisi olan govdeler icin, ayni
             200 ozette govde K1 cevabinda mi K2 cevabinda mi var: iki yonlu tam
             McNemar + ayri BH. -> sayim_k1k2.tsv

Kullanim (deney/ klasorunde):
  ../analiz/zemberek_env/bin/python3 sayim.py govdele
  python3 sayim.py isaretci
  python3 sayim.py k1k2
  python3 sayim.py dergipark      # analiz/siklik_tr_govde.tsv.gz ve etiket Excel'i gerekir
  python3 sayim.py k3
"""

import argparse
import gzip
import json
import bisect
import math
import random
import statistics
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
    aday = sorted(g for g in set(b) | set(c) if b[g] + c[g] >= EN_AZ_UYUMSUZ)   # sirali: calistirmalar arasi ayni sira
    p = [binom_ust(b[g], b[g] + c[g]) for g in aday]
    q = bh(p)
    satirlar = []
    for g, pi, qi in zip(aday, p, q):
        ana = qi < Q and b[g] >= EN_AZ_EKLENEN
        saglam = b[g] >= EN_AZ_EKLENEN and b[g] >= SAGLAM_KAT * c[g]
        satirlar.append(dict(govde=g, b=b[g], c=c[g], p=pi, q=qi, ana=ana, saglam=saglam))
    return len(ciftler), sorted(satirlar, key=lambda s: (s["q"], -s["b"], s["govde"]))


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
    # Uzunluk: McNemar'da "govde metinde var mi" olcusu metin uzadikca artar; oranlar raporlanir (betimleyici)
    for ad in [m + e for e in list(KOSULLAR.values()) + ["_ceviri"] for m in MODELLER]:
        r = [k[ad]["kelime"] / k["orijinal"]["kelime"] for k in govdeler.values() if ad in k and "orijinal" in k]
        if r:
            ozet.append(f"Uzunluk orani (cevap/orijinal, kelime) {ad}: n={len(r)}, medyan {statistics.median(r):.3f}, "
                        f"cevap daha uzun {sum(x > 1 for x in r)}/{len(r)}, >1,10: {sum(x > 1.10 for x in r)}, "
                        f"<0,90: {sum(x < 0.90 for x in r)}")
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


# ------------------------------------------------------------------
# 5) Ek istatistik yardimcilari (kural 4 ve 5; dis kutuphane gerekmez)
# ------------------------------------------------------------------
# Kayit: yontem.md §9.1 "Kural 4 ve 5 icin uygulama ayrintilari" (2026-12-26, hesaplamadan once).

KOMSU_SAYISI = 50          # yakin-siklik eslestirmesi: her isaretci icin en yakin 50 govde (Claude secimi, kullanici onayi)
CEKIM = 1000               # permutasyon sayisi (kural 4)
TOHUM = 20261226           # sabit tohum (Claude secimi)
TABAN_YILLARI = range(2018, 2022)
DAR_DILIM = 0.1            # saglamlik: log10 siklikta pencere genisligi (isaretci ortada)


def wilson(k, n, z=1.96):
    """Wilson %95 araligi (oran k/n)."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    m = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, m - h), min(1.0, m + h))


def oran_metni(k, n):
    """'14/21 (%66,7; Wilson %95: 45,4-82,8)' bicimi: ham sayi her zaman yaninda."""
    a, b = wilson(k, n)
    return f"{k}/{n} (%{100 * k / n:.1f}; Wilson %95: {100 * a:.1f}-{100 * b:.1f})" if n else f"{k}/{n}"


def ortalama_siralar(degerler):
    """Beraberlikte ortalama sira (1'den baslar) ve beraberlik grup boyutlari."""
    sira = sorted(range(len(degerler)), key=lambda i: degerler[i])
    r, grup, i = [0.0] * len(degerler), [], 0
    while i < len(sira):
        j = i
        while j + 1 < len(sira) and degerler[sira[j + 1]] == degerler[sira[i]]:
            j += 1
        for t in range(i, j + 1):
            r[sira[t]] = (i + j) / 2 + 1
        grup.append(j - i + 1)
        i = j + 1
    return r, grup


def wilcoxon(farklar):
    """Eslestirilmis isaretli siralar (iki yonlu, sifir farklar atilir, normal yaklasim,
    beraberlik duzeltmesi var, süreklilik duzeltmesi YOK = scipy.stats.wilcoxon(method='approx')).
    Doner: n (sifir olmayan), W+, W-, p, medyan fark (TUM farklarin), r = (W+ - W-)/(W+ + W-)."""
    farklar = [round(d, 9) for d in farklar]     # 1e-16'lik kayan nokta farklari beraberligi/sifiri bozmasin
    sifirsiz = [d for d in farklar if d != 0]
    n = len(sifirsiz)
    medyan = statistics.median(farklar) if farklar else float("nan")
    if n == 0:
        return dict(n=0, w_art=0.0, w_eksi=0.0, p=1.0, medyan=medyan, r=0.0)
    sira, grup = ortalama_siralar([abs(d) for d in sifirsiz])
    w_art = sum(r for r, d in zip(sira, sifirsiz) if d > 0)
    w_eksi = sum(r for r, d in zip(sira, sifirsiz) if d < 0)
    ort = n * (n + 1) / 4
    var = n * (n + 1) * (2 * n + 1) / 24 - sum(t ** 3 - t for t in grup) / 48
    z = (w_art - ort) / math.sqrt(var) if var > 0 else 0.0
    return dict(n=n, w_art=w_art, w_eksi=w_eksi, p=math.erfc(abs(z) / math.sqrt(2)),
                medyan=medyan, r=(w_art - w_eksi) / (w_art + w_eksi))


def mann_whitney(x, y):
    """Iki bagimsiz grup: iki yonlu, normal yaklasim, beraberlik ve süreklilik duzeltmeli
    (= scipy.stats.mannwhitneyu(method='asymptotic'))."""
    n1, n2 = len(x), len(y)
    sira, grup = ortalama_siralar(list(x) + list(y))
    u1 = sum(sira[:n1]) - n1 * (n1 + 1) / 2
    N = n1 + n2
    var = n1 * n2 / 12 * ((N + 1) - sum(t ** 3 - t for t in grup) / (N * (N - 1)))
    z = (abs(u1 - n1 * n2 / 2) - 0.5) / math.sqrt(var)
    return math.erfc(max(z, 0.0) / math.sqrt(2))


def holm(p_degerleri):
    """Holm-Bonferroni: her p icin duzeltilmis p (ayni sirada)."""
    m = len(p_degerleri)
    sira = sorted(range(m), key=lambda i: p_degerleri[i])
    sonuc, onceki = [0.0] * m, 0.0
    for k, i in enumerate(sira):
        onceki = max(onceki, min(1.0, (m - k) * p_degerleri[i]))
        sonuc[i] = onceki
    return sonuc


def permutasyon_ki_kare(grup_a, grup_b, tohum=TOHUM, n=10000):
    """Iki grubun kategorik (orn. yil) dagilimi ayni mi: ki-kare istatistigi, etiket permutasyonuyla p."""
    kat = sorted(set(grup_a) | set(grup_b))
    etiket = [0] * len(grup_a) + [1] * len(grup_b)
    deger = list(grup_a) + list(grup_b)

    def istatistik(et):
        top = 0.0
        for k in kat:
            o = [sum(1 for e, d in zip(et, deger) if e == g and d == k) for g in (0, 1)]
            for g in (0, 1):
                bek = (o[0] + o[1]) * et.count(g) / len(et)
                top += (o[g] - bek) ** 2 / bek if bek else 0.0
        return top
    gozlenen = istatistik(etiket)
    rng = random.Random(tohum)
    k = 0
    for _ in range(n):
        rng.shuffle(etiket)
        k += istatistik(etiket) >= gozlenen - 1e-12
    return (k + 1) / (n + 1)


def en_yakin_komsular(logf, sirali, hedef_govde, k, haric=()):
    """sirali: [(log10 siklik, govde)] artan. hedef_govde'nin log siklik degerine EN YAKIN k govdeyi
    (kendisi ve `haric` disinda) doner. Iki yone dogru genisleyen iki gosterici."""
    x = logf[hedef_govde]
    anahtarlar = [a for a, _ in sirali]
    sag = bisect.bisect_left(anahtarlar, x)
    sol = sag - 1
    secilen = []
    while len(secilen) < k and (sol >= 0 or sag < len(sirali)):
        sol_uzak = x - sirali[sol][0] if sol >= 0 else float("inf")
        sag_uzak = sirali[sag][0] - x if sag < len(sirali) else float("inf")
        if sol_uzak <= sag_uzak:
            aday, sol = sirali[sol][1], sol - 1
        else:
            aday, sag = sirali[sag][1], sag + 1
        if aday != hedef_govde and aday not in haric:
            secilen.append(aday)
    return secilen


def dar_dilim_komsular(logf, sirali, hedef_govde, haric=()):
    """Saglamlik: isaretciyi ORTALAYAN log10-siklik penceresindeki (toplam genislik DAR_DILIM, yani ±DAR_DILIM/2)
    tum govdeler. (Sabit kutu yerine pencere: kutu kenarindaki isaretcinin komsulari yarim kalmasin.)"""
    x = logf[hedef_govde]
    return [g for a, g in sirali if abs(a - x) <= DAR_DILIM / 2 + 1e-12 and g != hedef_govde and g not in haric]


def permutasyon_p(gozlenen, komsu_listeleri, olcu_kumesi, tohum=TOHUM, n=CEKIM):
    """Her hedefe kendi aday listesinden bir govde (bir cekimde ayni govde iki kez cekilmez);
    cekilenlerin kaci `olcu_kumesi`nde. p = (k + 1)/(n + 1), k = sayisi >= gozlenen olan cekim.
    Doner: (p, rastgele sayilarin ortalamasi)."""
    rng = random.Random(tohum)
    k, toplam = 0, 0
    for _ in range(n):
        kullanilan, sayi = set(), 0
        for adaylar in komsu_listeleri:
            uygun = [g for g in adaylar if g not in kullanilan] or adaylar
            g = rng.choice(uygun)
            kullanilan.add(g)
            sayi += g in olcu_kumesi
        toplam += sayi
        k += sayi >= gozlenen
    return (k + 1) / (n + 1), toplam / n


# ------------------------------------------------------------------
# 6) Kural 4: ortak isaretcilerin DergiPark ile ortusmesi
# ------------------------------------------------------------------

def isaretci_kumeleri():
    """sayim_isaretci.tsv -> (ortak 21, herhangi bir modelin K1 isaretcisi, HERHANGI bir kosul/modelde isaretci)."""
    satir = [l.rstrip("\n").split("\t") for l in open(KLASOR / "sayim_isaretci.tsv", encoding="utf-8")]
    b, satir = satir[0], satir[1:]
    i = {ad: b.index(ad) for ad in ("kosul", "govde", "ana_kural", "saglamlik_10_3", "ortak_K1")}
    ortak = {r[i["govde"]] for r in satir if r[i["ortak_K1"]] == "1"}
    k1 = {r[i["govde"]] for r in satir if r[i["kosul"]] == "K1" and r[i["ana_kural"]] == "1"}
    hepsi = {r[i["govde"]] for r in satir if r[i["ana_kural"]] == "1" or r[i["saglamlik_10_3"]] == "1"}
    return ortak, k1, hepsi


def dergipark(arg):
    sys.path.insert(0, str(ANALIZ))
    from asiri_kullanim import asiri_hesapla, oku
    from alt_sinir_govde import VARSAYILAN_EXCEL, etiketleri_oku

    cikti = []
    def yaz(s=""):
        cikti.append(s); print(s)

    ortak, k1_herhangi, tum_isaretci = isaretci_kumeleri()
    etiket, _ = etiketleri_oku(arg.isaretleme or str(VARSAYILAN_EXCEL))
    uslup = {g for g, e in etiket.items() if e == "Ü"}
    belge, sayi = oku(arg.siklik)

    # DergiPark'ta 2024 / 2025'te ASIRI gövdeler (Kobak kurali; taban T-2; ana analizle ayni fonksiyon)
    asiri = {}
    for T in (2024, 2025):
        asiri[T] = {r["kelime"] for r in asiri_hesapla(belge, sayi, T - 2, T) if r["asiri"]}
    birlesim = asiri[2024] | asiri[2025]

    # Taban siklik: 2018-2021 ortalama ham ozet orani (log10 olcekte eslestirme)
    f_ham = {g: sum(s.get(y, 0) / belge[y] for y in TABAN_YILLARI) / len(TABAN_YILLARI) for g, s in sayi.items()}
    f = {g: v for g, v in f_ham.items() if v > 0 and g.replace(" ", "").isalpha()}
    logf = {g: math.log10(v) for g, v in f.items()}

    yaz(f"KURAL 4 (yontem.md §9.1 madde 4 + 2026-12-26 ayrintilari); siklik dosyasi: {Path(arg.siklik).name}")
    yaz(f"Tohum {TOHUM}, cekim {CEKIM}, komsu sayisi {KOMSU_SAYISI}, dar dilim genisligi {DAR_DILIM} (log10)")
    yaz(f"DergiPark'ta Kobak kuralina gore asiri gövde: 2024: {len(asiri[2024])}, 2025: {len(asiri[2025])}, "
        f"birlesim: {len(birlesim)}")
    olculen = sorted(g for g in ortak if g in f)
    yok = sorted(g for g in ortak if g not in sayi)                        # sayim dosyasinda hic yok
    sifir = sorted(g for g in ortak if g in sayi and f_ham.get(g, 0) == 0)  # 2018-2021'de hic gecmiyor ("taban sifir")
    diger = sorted(g for g in ortak if g in sayi and f_ham.get(g, 0) > 0 and g not in f)   # harf disi karakter
    yaz(f"Ortak isaretci: {len(ortak)}; eslestirmeye girebilen (2018-2021 sikligi > 0): {len(olculen)}"
        + (f"; DergiPark dosyasinda hic yok: {', '.join(yok)}" if yok else "")
        + (f"; taban sifir (2018-2021'de gecmiyor, log alinamaz, eslestirilemedi): {', '.join(sifir)}" if sifir else "")
        + (f"; harf disi karakter nedeniyle disarida: {', '.join(diger)}" if diger else ""))

    # --- ANA OLCU: ortak 21'den kaci 2024 ya da 2025'te asiri
    n = len(olculen)
    if n == 0:
        raise SystemExit("Ortak isaretcilerden hicbiri DergiPark siklik dosyasinda bulunamadi; dosya/adlari kontrol et.")
    k = sum(g in birlesim for g in olculen)
    yaz("\nANA OLCU (Ü sarti YOK): ortak isaretcilerden 2024 ya da 2025'te DergiPark'ta asiri olan")
    yaz(f"  Gozlenen: {oran_metni(k, n)}  [tek govde orani ~%{100 / n:.1f} oynatir]")
    yaz(f"    yalniz 2024: {oran_metni(sum(g in asiri[2024] for g in olculen), n)}; "
        f"yalniz 2025: {oran_metni(sum(g in asiri[2025] for g in olculen), n)} (betimleyici)")
    yaz("    asiri olanlar: " + ", ".join(g for g in olculen if g in birlesim))
    yaz("    asiri olmayanlar: " + ", ".join(g for g in olculen if g not in birlesim))
    sirali = sorted((logf[g], g) for g in logf if g not in tum_isaretci)
    komsu = {g: en_yakin_komsular(logf, sirali, g, KOMSU_SAYISI) for g in olculen}
    p, ort = permutasyon_p(k, [komsu[g] for g in olculen], birlesim)
    yaz(f"  Taban (yakin-siklik eslestirmesi, {KOMSU_SAYISI} komsu): rastgele eslesmede ortalama {ort:.2f}/{n} "
        f"asiri; gozlenen kadar ya da daha fazlasi: permutasyon p = {p:.4g}")
    dar = {g: dar_dilim_komsular(logf, sirali, g) for g in olculen}
    bos = [g for g in olculen if not dar[g]]
    kalan = [g for g in olculen if dar[g]]
    k_kalan = sum(g in birlesim for g in kalan)      # gozlenen de ayni (adayi olan) isaretcilere gore
    p2, ort2 = permutasyon_p(k_kalan, [dar[g] for g in kalan], birlesim)
    yaz(f"  SAGLAMLIK (log10 siklikta isaretciyi ortalayan {DAR_DILIM} genisliginde pencere; dilimdeki aday sayisi medyan "
        f"{statistics.median(len(dar[g]) for g in kalan) if kalan else 0:.0f}, en az {min((len(dar[g]) for g in kalan), default=0)}): "
        f"gozlenen {oran_metni(k_kalan, len(kalan))}; rastgelede ortalama {ort2:.2f}; p = {p2:.4g}"
        + (f"\n    [dilimde HIC aday olmayan, bu saglamlik analizinden cikarilan {len(bos)} isaretci: {', '.join(bos)}]" if bos else ""))

    # --- Dipnot: en sik isaretcilerin 50. komsusunun sikligi
    yaz("\nESLESTIRME SEFFAFLIGI (dipnot icin): isaretci sikligi ve 50 komsunun siklik araligi "
        "(2018-2021 ortalama ozet orani, en sik 8 isaretci)")
    satir = ["govde\tsiklik\tkomsu_en_dusuk\tkomsu_en_yuksek\tkomsu50_uzak\toran_uzak_komsu"]
    for g in sorted(olculen, key=lambda g: -f[g]):
        fk = [f[x] for x in komsu[g]]
        uzak = max(fk, key=lambda v: abs(math.log10(v) - logf[g]))
        oran = max(uzak / f[g], f[g] / uzak)
        satir.append(f"{g}\t{f[g]:.5f}\t{min(fk):.5f}\t{max(fk):.5f}\t{uzak:.5f}\t{oran:.2f}")
    for s in satir[:9]:
        yaz("  " + s.replace("\t", " | "))
    (KLASOR / "sayim_dergipark_komsu.tsv").write_text("\n".join(satir) + "\n", encoding="utf-8")
    yaz("  (tum 21 isaretci: sayim_dergipark_komsu.tsv; 'oran_uzak_komsu' = en uzak komsunun sikligi / isaretcininki "
        "(ya da tersi, >= 1); esik konmadi, sayilar makalede dipnota)")

    # --- IKINCI OLCU: Ü sartli
    yaz("\nIKINCI OLCU (Ü sartli; Ü etiketi yalniz aşırı gövdelerde oldugundan rastgele tabana karsi p HESAPLANMAZ):")
    yaz(f"  ortak isaretcilerden 2024 ya da 2025'te asiri VE hocanin Ü etiketli: "
        f"{oran_metni(sum(g in birlesim and g in uslup for g in olculen), n)}")

    # --- TERS YON
    u_art = sorted(g for g in uslup if g in birlesim and g in f)
    yaz(f"\nTERS YON: DergiPark'ta 2024/2025'te asiri artan Ü gövdeler: {len(u_art)} "
        f"(Ü toplam {len(uslup)}; bunlardan siklik verisinde olan ve asiri olan)")
    asiri_degil = sorted((logf[g], g) for g in logf if g not in birlesim)
    for ad, kume in (("ortak 21", ortak), ("iki modelden herhangi birinin K1 isaretcisi", k1_herhangi)):
        kg = sum(g in kume for g in u_art)
        kom = [en_yakin_komsular(logf, asiri_degil, g, KOMSU_SAYISI) for g in u_art]
        p, ort = permutasyon_p(kg, kom, kume)
        yaz(f"  {ad} ({len(kume)} gövde): {oran_metni(kg, len(u_art))}; esleşmiş asiri-olmayan gövdelerde "
            f"ortalama {ort:.2f}; p = {p:.4g}")
        yaz("    model isaretcisi olan Ü gövdeler: " + (", ".join(g for g in u_art if g in kume) or "-"))
    (KLASOR / "sayim_dergipark.txt").write_text("\n".join(cikti) + "\n", encoding="utf-8")
    print("-> sayim_dergipark.txt, sayim_dergipark_komsu.tsv")


# ------------------------------------------------------------------
# 7) Kural 5: K3 (ceviri) - Ü govde sikligi; ornek temsil edilebilirligi
# ------------------------------------------------------------------

K3_KARSILASTIRMA = [("a", "orijinal", "yazarin Turkce ozeti"), ("b", "K2", "K2 (akademiksiz duzenleme)"),
                    ("c", "K1", "K1 (duzenleme)")]


def ornek_bilgisi(arg):
    yol = Path(arg.ornekler) if arg.ornekler else (DENEY if DENEY.exists() else
                                                    KLASOR / "kayit" / "deney_ornekleri_2026-12-14_tum_cevaplar.json")
    return {str(o["no"]): o for o in json.loads(yol.read_text(encoding="utf-8"))["ornekler"]}, yol


def k3(arg):
    sys.path.insert(0, str(ANALIZ))
    from alt_sinir_govde import VARSAYILAN_EXCEL, etiketleri_oku

    cikti = []
    def yaz(s=""):
        cikti.append(s); print(s)

    govdeler = json.load(gzip.open(GOVDELER, "rt", encoding="utf-8"))
    meta, yol = ornek_bilgisi(arg)
    etiket, _ = etiketleri_oku(arg.isaretleme or str(VARSAYILAN_EXCEL))
    uslup = {g for g, e in etiket.items() if e == "Ü"}
    alan = lambda model, kosul: {"orijinal": "orijinal", "K1": model, "K2": model + "_notr", "K3": model + "_ceviri"}[kosul]
    gerekli = {"orijinal"} | {alan(m, k) for m in MODELLER for k in ("K1", "K2", "K3")}
    # k3_haric notu olan (kesik vb.) ornekler K3'e girmez (yontem.md §9.1 elle kontrol tasarimi ile ayni kural)
    ornek = sorted(no for no, k in govdeler.items() if gerekli <= set(k) and not meta.get(no, {}).get("k3_haric"))
    yaz(f"KURAL 5 (yontem.md §9.1 madde 5 + 2026-12-26 ayrintilari); ornek bilgisi: {yol.name}")
    yaz(f"Ü gövde (hoca): {len(uslup)}; ortak ornek (orijinal + K1, K2, K3 iki modelde): {len(ornek)} / {len(govdeler)}"
        + ("" if len(ornek) == 122 else "   <-- BEKLENEN 122; neden farkli bakilmali!"))

    def siklik(no, ad):
        k = govdeler[no][ad]
        return 1000 * sum(c for g, c in k["govde"].items() if g in uslup) / k["kelime"]

    # --- Wilcoxon: 2 model x 3 karsilastirma
    satirlar = []
    for model in MODELLER:
        k3_deger = {no: siklik(no, alan(model, "K3")) for no in ornek}
        for kod, kosul, ad in K3_KARSILASTIRMA:
            diger = {no: siklik(no, alan(model, kosul)) for no in ornek}
            w = wilcoxon([k3_deger[no] - diger[no] for no in ornek])
            satirlar.append(dict(model=model, kod=kod, ad=ad, med_k3=statistics.median(k3_deger.values()),
                                 med_diger=statistics.median(diger.values()), **w))
    holm_p = holm([s["p"] for s in satirlar])
    yaz(f"\nÜ govde sikligi (1000 kelimede), K3 (ceviri) - karsilastirma; Wilcoxon iki yonlu, n={len(ornek)} cift; "
        f"{len(satirlar)} test -> Bonferroni esigi {0.05 / len(satirlar):.4f}; Holm duzeltmesi {len(satirlar)} test uzerinden")
    yaz(f"  {'model':8} {'karsilastirma':30} {'medyanK3':>9} {'medyan diger':>12} {'medyan fark':>11} "
        f"{'r':>6} {'W+':>8} {'W-':>8} {'n':>4} {'p(ham)':>9} {'p(Holm)':>9}")
    for s, hp in zip(satirlar, holm_p):
        s["holm"] = hp
        yaz(f"  {s['model']:8} {('K3 - ' + s['ad']):30} {s['med_k3']:9.1f} {s['med_diger']:12.1f} {s['medyan']:+11.1f} "
            f"{s['r']:+6.2f} {s['w_art']:8.0f} {s['w_eksi']:8.0f} {s['n']:4d} {s['p']:9.3g} {hp:9.3g}")
    yaz("  ('medyan fark' = ciftli farklarin medyani, iki medyanin farki DEGIL; r = (W+ - W-)/(W+ + W-); "
        "+ = K3'te daha fazla Ü gövde. Ana karsilastirmalar a ve b; c ek.)")

    # --- Govde govde tablo: etki birkac govdeden mi
    yaz("\nGÖVDE GÖVDE (Ü gövdeler; K3 - K2, 1000 kelimede, havuzlanmis):")
    satir = ["model\tgovde\tn_ozet_orijinal\tn_ozet_K1\tn_ozet_K2\tn_ozet_K3\tbin_orijinal\tbin_K1\tbin_K2\tbin_K3\tfark_K3_K2"]
    for model in MODELLER:
        kelime = {ad: sum(govdeler[no][ad]["kelime"] for no in ornek)
                  for ad in ("orijinal",) + tuple(alan(model, k) for k in ("K1", "K2", "K3"))}
        tablo = []
        for g in sorted(uslup):
            ozet_say, bin_ = [], []
            for kosul in ("orijinal", "K1", "K2", "K3"):
                ad = alan(model, kosul)
                ozet_say.append(sum(1 for no in ornek if g in govdeler[no][ad]["govde"]))
                bin_.append(1000 * sum(govdeler[no][ad]["govde"].get(g, 0) for no in ornek) / kelime[ad])
            if any(ozet_say):
                tablo.append((g, ozet_say, bin_, bin_[3] - bin_[2]))
        for g, o, b, d in tablo:
            satir.append(f"{model}\t{g}\t" + "\t".join(map(str, o)) + "\t" + "\t".join(f"{x:.3f}" for x in b) + f"\t{d:+.3f}")
        art = sorted((t for t in tablo if t[3] > 0), key=lambda t: -t[3])
        eksi = sorted((t for t in tablo if t[3] < 0), key=lambda t: t[3])
        topla = sum(t[3] for t in art)
        yaz(f"  {model}: net fark (K3 - K2) {sum(t[3] for t in tablo):+.2f}/1000; artan gövdelerin toplami {topla:+.2f}; "
            f"ilk 5 artanin payi %{100 * sum(t[3] for t in art[:5]) / topla if topla else 0:.0f}")
        yaz("    en cok artan: " + ", ".join(f"{t[0]} ({t[3]:+.2f})" for t in art[:8]))
        yaz("    en cok azalan: " + ", ".join(f"{t[0]} ({t[3]:+.2f})" for t in eksi[:8]))
    (KLASOR / "sayim_k3_govde.tsv").write_text("\n".join(satir) + "\n", encoding="utf-8")

    # --- Dislanan 78 ile kalan karsilastirmasi
    yaz("\nK3 ORNEGININ TEMSIL EDILEBILIRLIGI: kalan vs K3 disi (yontem.md §9.1 madde 3)")
    ornek_kumesi = set(ornek)
    dahil = [meta[no] for no in meta if no in ornek_kumesi]
    disi = [meta[no] for no in meta if no not in ornek_kumesi]
    def neden(o):
        if o.get("k3_haric"):
            return "K3 hariç: " + str(o["k3_haric"])[:40]
        if not (o.get("ozet_en") or "").strip():
            return "İngilizce özet yok"
        return "diğer (cevap eksik)"
    yaz(f"  n: kalan {len(dahil)}, disi {len(disi)}; nedenler: "
        + "; ".join(f"{a}: {b}" for a, b in Counter(neden(o) for o in disi).most_common()))
    uz = lambda os_: [len((o.get("ozet_tr") or "").split()) for o in os_]
    yaz(f"  Turkce ozet uzunlugu (kelime): kalan medyan {statistics.median(uz(dahil)):.0f}, "
        f"disi medyan {statistics.median(uz(disi)):.0f}; Mann-Whitney p = {mann_whitney(uz(dahil), uz(disi)):.3g}")
    yaz("  Yil dagilimi: kalan " + str(sorted(Counter(o["yil"] for o in dahil).items())) + "; disi "
        + str(sorted(Counter(o["yil"] for o in disi).items()))
        + f"; permutasyon ki-kare p = {permutasyon_ki_kare([o['yil'] for o in dahil], [o['yil'] for o in disi]):.3g}")
    d_dahil = Counter(o["dergi_kodu"] for o in dahil)
    d_disi = Counter(o["dergi_kodu"] for o in disi)
    yaz(f"  Dergi: kalan {len(d_dahil)} dergi (dergi basina en fazla {max(d_dahil.values())} ozet), "
        f"disi {len(d_disi)} dergi (en fazla {max(d_disi.values())}); iki grupta ortak dergi: {len(set(d_dahil) & set(d_disi))}")

    # --- K1/K2 isaretcileri yalniz kalan orneklerde
    yaz("\nK1/K2 ISARETCILERI (kural 1) yalniz K3 ornegi olan ozetlerde, 200'luk sonuc ile karsilastirma "
        "(ayni mutlak esik b >= 10: kucuk orneklemde daha siki):")
    ortak21, _, _ = isaretci_kumeleri()
    alt = {no: govdeler[no] for no in ornek}
    listeler = {}
    for kosul, ek in KOSULLAR.items():
        for model in MODELLER:
            _, tam = isaretci_tablosu(govdeler, model + ek)
            _, kisa = isaretci_tablosu(alt, model + ek)
            a_tam = {s["govde"] for s in tam if s["ana"]}
            a_kisa = {s["govde"] for s in kisa if s["ana"]}
            listeler[(kosul, model)] = a_kisa
            yaz(f"  {kosul} {model}: 200'de {len(a_tam)}, {len(ornek)}'de {len(a_kisa)}; ortak {len(a_tam & a_kisa)}; "
                f"Jaccard {jaccard(a_tam, a_kisa):.2f}")
    k = listeler[("K1", "claude")] & listeler[("K1", "chatgpt")]
    yaz(f"  K1 ortak isaretci {len(ornek)}'de: {len(k)}; 200'deki ortak 21'den korunan: {len(k & ortak21)}/{len(ortak21)}")
    (KLASOR / "sayim_k3.txt").write_text("\n".join(cikti) + "\n", encoding="utf-8")
    print("-> sayim_k3.txt, sayim_k3_govde.tsv")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("komut", choices=["govdele", "isaretci", "k1k2", "dergipark", "k3"])
    p.add_argument("--siklik", default=str(ANALIZ / "siklik_tr_govde.tsv.gz"), help="dergipark: DergiPark gövde sıklığı")
    p.add_argument("--isaretleme", help="dergipark/k3: Ü etiketleri (varsayılan: hoca kör etiketleri)")
    p.add_argument("--ornekler", help="k3: örnek bilgisi (varsayılan deney_ornekleri.json ya da kayit/ yedeği)")
    arg = p.parse_args()
    {"govdele": govdele, "isaretci": isaretci, "k1k2": k1k2, "dergipark": dergipark, "k3": k3}[arg.komut](arg)


if __name__ == "__main__":
    main()
