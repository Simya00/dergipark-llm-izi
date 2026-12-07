#!/usr/bin/env python3
"""
LLM Yeniden Yazim Deneyi: Ornek Secimi
======================================
ChatGPT oncesi (varsayilan 2018-2021) DergiPark Turkce ozetlerinden rastgele
--adet tanesini secer ve deney_ornekleri.json'a yazar. Her ornekte modellerin
cevaplari icin bos alanlar vardir; deney_yapistir.py ile doldurulur.

Secim kurallari:
  - yil_guvenilir --yillar araliginda, ozet_tr --min/--max karakter arasinda
  - her dergiden en fazla 1 ozet (alan cesitliligi)
  - birlesik kelimesi (bosluk kaybi: "rakımlaragöre") >= 2 olan ozetler
    haric: modeller bosluklari duzeltir, bu da sahte bir "LLM degisikligi"
    gibi gorunur. (analiz/sozluk_tr.tsv.gz varsa kontrol edilir; yoksa uyari.)
  - metni gercekten Turkce olmayan ozetler haric (bazi dergiler Ingilizce
    abstract'i Turkce alanina girmis; model bunu "akademiklestirmek" yerine
    cevirir)
  - sabit tohum (--tohum): ayni komut ayni ornekleri secer

--degistir: Var olan deney_ornekleri.json'daki uygun OLMAYAN ornekleri (orn.
Turkce olmayan) kullanilmamis dergilerden yeni orneklerle degistirir; diger
orneklerin yapistirilmis cevaplari korunur, degisen orneklerin cevaplari
silinir (yeniden sorulmali).

--kosullar-ekle (2026-11-28): Var olan deney_ornekleri.json'a, CEVAPLARA
DOKUNMADAN, iki yeni kosulun komutlarini ("komutlar") ve her ornegin ayni
makaledeki INGILIZCE ozetini ("ozet_en"; yoksa bos) ekler. Komutlar bir kez
yazilir, sonra degistirilmez (dosyada varsa korunur).

Kullanim:
  python3 deney_hazirla.py --kosullar-ekle
  python3 deney_hazirla.py
  python3 deney_hazirla.py --adet 200 --modeller chatgpt,claude,gemini
  python3 deney_hazirla.py --degistir
"""

import argparse
import json
import random
import sys
from pathlib import Path

KLASOR = Path(__file__).resolve().parent
sys.path.insert(0, str(KLASOR.parent / "analiz"))
sys.path.insert(0, str(KLASOR.parent / "toplama"))
from kelime_siklik import birlesik_mi, kelime_listesi, sozluk  # noqa: E402
from oai_ayristir import dil_kesin, dil_tahmin  # noqa: E402

VARSAYILAN_GIRDI = KLASOR.parent / "toplama" / "makaleler.jsonl"
CIKTI = KLASOR / "deney_ornekleri.json"

KOMUT = ("Aşağıdaki akademik özeti, anlamını ve bulgularını değiştirmeden, akademik yazım "
         "diline uygun olacak şekilde yeniden düzenle. Sadece düzenlenmiş özeti yaz; başlık, "
         "açıklama veya not ekleme.\n\n")


# Ek kosullar (2026-11-28; dis degerlendirme onerisi, kullanici onayi): K2 ve ceviri.
# K2 (2026-12-07, kullanici metni): K1'in AYNISI, yalnizca "akademik" sozleri cikarildi ->
# kelimeler "akademik yap" isteginden mi, modelin kendisinden mi geliyor? (eski K2 "duzelt"
# -yalnizca yazim/noktalama- hic gonderilmeden bununla degistirildi)
KOMUT_NOTR = ("Aşağıdaki özeti, anlamını ve bulgularını değiştirmeden yeniden düzenle. Sadece "
              "düzenlenmiş özeti yaz; başlık, açıklama veya not ekleme.\n\n")
# K3 (2026-12-07, kullanici metni): "akademik" sozu cikarildi (K2 ile ayni mantik)
KOMUT_CEVIRI = ("Aşağıdaki İngilizce özeti Türkçeye çevir. Sadece çeviriyi yaz; başlık, "
                "açıklama veya not ekleme.\n\n")


def kosullar_ekle(arg):
    veri = json.loads(CIKTI.read_text(encoding="utf-8"))
    if "komutlar" not in veri:
        veri["komutlar"] = {"duzenle": veri["komut"], "notr": KOMUT_NOTR, "ceviri": KOMUT_CEVIRI}
    else:
        print("komutlar zaten var; degistirilmedi.")
    if "duzelt" in veri["komutlar"]:
        # eski K2: yalnizca HIC cevap yoksa yenisiyle degistirilir (gonderilmis bir komut degistirilmez)
        if any(k.endswith("_duzelt") and c.strip() for o in veri["ornekler"] for k, c in o["cevaplar"].items()):
            raise SystemExit("Eski K2 (duzelt) cevaplari var; komut degistirilmedi.")
        del veri["komutlar"]["duzelt"]
        veri["komutlar"]["notr"] = KOMUT_NOTR
        print("Eski K2 (duzelt, hic gonderilmemisti) -> yeni K2 (notr) ile degistirildi.")
    if veri["komutlar"].get("ceviri") != KOMUT_CEVIRI:
        # K3 metni degistiyse: yalnizca HIC ceviri cevabi yoksa guncellenir
        if any(k.endswith("_ceviri") and c.strip() for o in veri["ornekler"] for k, c in o["cevaplar"].items()):
            raise SystemExit("K3 (ceviri) cevaplari var; komut degistirilmedi.")
        veri["komutlar"]["ceviri"] = KOMUT_CEVIRI
        print("K3 (ceviri) komutu yeni metinle guncellendi (hic gonderilmemisti).")
    istenen = {o["oai_id"] for o in veri["ornekler"]}
    en = {}
    with open(arg.girdi, encoding="utf-8") as g:
        for satir in g:
            m = json.loads(satir)
            if m.get("oai_id") in istenen:
                en[m["oai_id"]] = m.get("ozet_en") or ""
    for o in veri["ornekler"]:
        if "ozet_en" not in o:
            o["ozet_en"] = en.get(o["oai_id"], "")
    gecici = CIKTI.with_suffix(".json.gecici")
    gecici.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    gecici.replace(CIKTI)
    var = sum(1 for o in veri["ornekler"] if o["ozet_en"].strip())
    print(f"komutlar: {', '.join(veri['komutlar'])}; Ingilizce ozeti olan ornek: {var}/{len(veri['ornekler'])} -> {CIKTI}")


# K3'ten cikarilanlar (kullanici, 2026-12-07): Ingilizce ozet KESIK (ornek_kontrol.py uyarisi,
# Claude ve kullanici gozle bakti). Ingilizce ozet SILINMEZ; yalnizca not dusulur, gonderme
# programlari K3'te bu ornekleri atlar. (184, 196: yalnizca son nokta eksik -> kaldi.)
K3_HARIC = {11: "kesik: cumle ortasinda bitiyor ('evaluated in terms')",
            25: "kesik: '(p' ile bitiyor (p<... isaretinde kesilmis olmali)",
            60: "kesik: '(p' ile bitiyor (p<... isaretinde kesilmis olmali)",
            100: "kesik: '(p' ile bitiyor (p<... isaretinde kesilmis olmali)",
            191: "kesik: '(p' ile bitiyor (p<... isaretinde kesilmis olmali)",
            193: "kesik: '(p' ile bitiyor (p<... isaretinde kesilmis olmali)"}


def k3_haric_isaretle(arg):
    veri = json.loads(CIKTI.read_text(encoding="utf-8"))
    for o in veri["ornekler"]:
        if o["no"] not in K3_HARIC:
            continue
        if any(k.endswith("_ceviri") and c.strip() for k, c in o["cevaplar"].items()):
            raise SystemExit(f"#{o['no']}: K3 cevabi zaten var; isaretlenmedi.")
        o["k3_haric"] = K3_HARIC[o["no"]]
        print(f"  #{o['no']} K3 disi | Ingilizce ozetin sonu: ...{(o.get('ozet_en') or '')[-40:]}")
    gecici = CIKTI.with_suffix(".json.gecici")
    gecici.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    gecici.replace(CIKTI)
    k3 = sum(1 for o in veri["ornekler"] if (o.get("ozet_en") or "").strip() and not o.get("k3_haric"))
    print(f"K3'e gidecek ornek: {k3} -> {CIKTI}")


def turkce_mi(oz):
    return dil_tahmin(oz) == "tr" and dil_kesin(oz) != "en"


def uygun_mu(oz, sz, arg):
    if not (arg.min <= len(oz) <= arg.max) or not turkce_mi(oz):
        return False
    return not (sz and sum(1 for w in kelime_listesi(oz, "tr", onarim=False) if birlesik_mi(w, sz)) >= 2)


def ornek(no, m, modeller):
    return {"no": no, "oai_id": m["oai_id"], "url": m.get("url"), "dergi_kodu": m["dergi_kodu"],
            "yil": m["yil_guvenilir"], "ozet_tr": m["ozet_tr"], "cevaplar": {model: "" for model in modeller}}


def degistir(arg, adaylar, sz):
    veri = json.loads(CIKTI.read_text(encoding="utf-8"))
    kullanilan = {o["dergi_kodu"] for o in veri["ornekler"]}
    rng = random.Random(arg.tohum + 1)
    yedek = sorted(set(adaylar) - kullanilan)
    rng.shuffle(yedek)
    degisen = 0
    for i, o in enumerate(veri["ornekler"]):
        if uygun_mu(o["ozet_tr"], sz, arg):
            continue
        if not yedek:
            raise SystemExit("Yedek dergi kalmadi.")
        d = yedek.pop()
        yeni = ornek(o["no"], rng.choice(sorted(adaylar[d], key=lambda x: x["oai_id"])), veri["modeller"])
        dolu = [m for m, c in o["cevaplar"].items() if c.strip()]
        print(f"  ornek {o['no']} ({o['dergi_kodu']}) degisti -> {d}"
              + (f"; silinen cevaplar: {', '.join(dolu)} (yeniden sorulmali)" if dolu else ""))
        veri["ornekler"][i] = yeni
        degisen += 1
    CIKTI.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{degisen} ornek degistirildi -> {CIKTI}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", default=str(VARSAYILAN_GIRDI))
    p.add_argument("--adet", type=int, default=200)
    p.add_argument("--yillar", default="2018-2021")
    p.add_argument("--min", type=int, default=400, help="En kisa ozet (karakter)")
    p.add_argument("--max", type=int, default=1500, help="En uzun ozet (karakter)")
    p.add_argument("--modeller", default="chatgpt,claude,gemini")
    p.add_argument("--tohum", type=int, default=20261024)
    p.add_argument("--uzerine-yaz", action="store_true", help="Var olan deney dosyasinin uzerine yaz")
    p.add_argument("--degistir", action="store_true", help="Var olan dosyadaki uygun olmayan ornekleri degistir")
    p.add_argument("--kosullar-ekle", action="store_true", help="yeni kosullarin komutlari ve Ingilizce ozetler")
    p.add_argument("--k3-haric", action="store_true", help="Ingilizce ozeti kesik ornekleri K3 disi isaretle")
    arg = p.parse_args()
    if arg.k3_haric:
        k3_haric_isaretle(arg)
        return
    if arg.kosullar_ekle:
        kosullar_ekle(arg)
        return

    if CIKTI.exists() and not (arg.uzerine_yaz or arg.degistir):
        raise SystemExit(f"{CIKTI.name} zaten var (icinde yapistirilmis cevaplar olabilir). "
                         f"Gercekten yeniden olusturmak icin --uzerine-yaz ekleyin.")
    bas, son = map(int, arg.yillar.split("-"))
    sz = sozluk("tr")
    if not sz:
        print("UYARI: analiz/sozluk_tr.tsv.gz yok; birlesik kelime kontrolu yapilamiyor. "
              "Once: cd ../analiz && python3 birlesik_kelime.py sozluk --dil tr", file=sys.stderr)

    adaylar = {}  # dergi -> ozetler
    with open(arg.girdi, encoding="utf-8") as g:
        for satir in g:
            m = json.loads(satir)
            oz = m.get("ozet_tr")
            if not oz or not (bas <= (m.get("yil_guvenilir") or 0) <= son) or not uygun_mu(oz, sz, arg):
                continue
            adaylar.setdefault(m["dergi_kodu"], []).append(m)

    if arg.degistir:
        degistir(arg, adaylar, sz)
        return

    rng = random.Random(arg.tohum)
    dergiler = sorted(adaylar)
    rng.shuffle(dergiler)
    if len(dergiler) < arg.adet:
        raise SystemExit(f"Yalnizca {len(dergiler)} dergiden uygun ozet var; --adet'i dusurun.")
    modeller = [m.strip() for m in arg.modeller.split(",") if m.strip()]
    ornekler = []
    for i, d in enumerate(dergiler[:arg.adet], 1):
        ornekler.append(ornek(i, rng.choice(sorted(adaylar[d], key=lambda x: x["oai_id"])), modeller))

    veri = {"aciklama": "LLM yeniden yazim deneyi. Her ornek icin komut + ozet modele verilir, "
                        "cevap deney_yapistir.py ile ilgili alana yazilir.",
            "komut": KOMUT, "modeller": modeller, "tohum": arg.tohum, "yillar": arg.yillar,
            "ornekler": ornekler}
    CIKTI.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(adaylar)} dergiden uygun ozet bulundu; {len(ornekler)} ornek secildi -> {CIKTI}")
    yil_say = {}
    for o in ornekler:
        yil_say[o["yil"]] = yil_say.get(o["yil"], 0) + 1
    print("Yillara gore:", dict(sorted(yil_say.items())))


if __name__ == "__main__":
    main()
