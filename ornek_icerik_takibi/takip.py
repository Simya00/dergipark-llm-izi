"""Basit web sitesi içerik takip aracı (mülakat öncesi örnek çalışma).

Yaptığı 3 şey:
  1. ENVANTER : siteyi tarar, her sayfanın başlığını, kelime sayısını ve içerik parmak izini (hash) kaydeder.
  2. KIRIK LİNK: bağlantısı hata dönen (404, 500 ...) adresleri listeler.
  3. DEĞİŞİKLİK: önceki taramayla karşılaştırır -> yeni / silinen / değişen sayfalar.

Kullanım:
  python3 takip.py https://ornek.com --en-fazla 30
Her çalıştırmada `kayitlar/` klasörüne tarihli bir JSON yazar, son kayıtla kıyaslar.
"""
import argparse, hashlib, json, time, difflib
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urldefrag, urlparse

import requests
from bs4 import BeautifulSoup

KAYIT_KLASORU = Path(__file__).parent / "kayitlar"
UA = {"User-Agent": "icerik-takip-ornek/1.0 (egitim amacli)"}


def temiz_metin(html):
    """Menü, script, stil gibi gürültüyü atıp yalnızca okunur metni döndürür."""
    soup = BeautifulSoup(html, "html.parser")
    for etiket in soup(["script", "style", "nav", "footer", "header", "noscript"]):
        etiket.decompose()
    return soup.get_text("\n", strip=True)


def tara(baslangic, en_fazla, bekleme):
    """Aynı alan adındaki sayfaları genişlik öncelikli gezer."""
    alan = urlparse(baslangic).netloc
    sira, goruldu = [baslangic], {baslangic}
    sayfalar, kirik = {}, []
    while sira and len(sayfalar) < en_fazla:
        url = sira.pop(0)
        try:
            r = requests.get(url, headers=UA, timeout=20)
        except requests.RequestException as e:
            kirik.append({"url": url, "durum": f"HATA: {type(e).__name__}"})
            continue
        if r.status_code >= 400:
            kirik.append({"url": url, "durum": r.status_code})
            continue
        if "text/html" not in r.headers.get("Content-Type", ""):
            continue
        soup = BeautifulSoup(r.content, "html.parser")  # bayt ver: karakter kodunu BS kendisi bulsun
        metin = temiz_metin(r.content)
        sayfalar[url] = {
            "baslik": (soup.title.string or "").strip() if soup.title else "",
            "kelime": len(metin.split()),
            "hash": hashlib.sha256(metin.encode()).hexdigest(),
            "metin": metin,
        }
        for a in soup.find_all("a", href=True):
            hedef = urldefrag(urljoin(url, a["href"]))[0]
            if urlparse(hedef).scheme not in ("http", "https"):
                continue
            if urlparse(hedef).netloc == alan and hedef not in goruldu:
                goruldu.add(hedef)
                sira.append(hedef)
        time.sleep(bekleme)  # siteyi yormamak için bekle
    return sayfalar, kirik


def karsilastir(eski, yeni):
    yeni_urller = sorted(set(yeni) - set(eski))
    silinen = sorted(set(eski) - set(yeni))
    degisen = []
    for u in set(eski) & set(yeni):
        if eski[u]["hash"] != yeni[u]["hash"]:
            fark = list(difflib.unified_diff(
                eski[u]["metin"].splitlines(), yeni[u]["metin"].splitlines(),
                "eski", "yeni", lineterm="", n=0))
            degisen.append((u, [s for s in fark if s[:1] in "+-" and s[:3] not in ("+++", "---")]))
    return yeni_urller, silinen, sorted(degisen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--en-fazla", type=int, default=30)
    ap.add_argument("--bekleme", type=float, default=1.0, help="istekler arası saniye")
    a = ap.parse_args()

    KAYIT_KLASORU.mkdir(exist_ok=True)
    alan = urlparse(a.url).netloc.replace(":", "_")
    onceki = sorted(KAYIT_KLASORU.glob(f"{alan}_*.json"))
    eski = json.loads(onceki[-1].read_text())["sayfalar"] if onceki else None

    sayfalar, kirik = tara(a.url, a.en_fazla, a.bekleme)
    dosya = KAYIT_KLASORU / f"{alan}_{datetime.now():%Y%m%d_%H%M%S}.json"
    dosya.write_text(json.dumps({"sayfalar": sayfalar, "kirik": kirik}, ensure_ascii=False, indent=1))

    print(f"\n== ENVANTER ({len(sayfalar)} sayfa) ==")
    for u, s in sayfalar.items():
        print(f"{s['kelime']:>5} kelime | {s['baslik'][:40]:<40} | {u}")
    print(f"\n== KIRIK LİNK ({len(kirik)}) ==")
    for k in kirik:
        print(f"{k['durum']}  {k['url']}")
    print("\n== DEĞİŞİKLİK ==")
    if eski is None:
        print("İlk tarama: karşılaştıracak önceki kayıt yok. Bir sonraki çalıştırmada fark görünür.")
    else:
        yeni_u, silinen, degisen = karsilastir(eski, sayfalar)
        print(f"Yeni: {len(yeni_u)} | Silinen: {len(silinen)} | Değişen: {len(degisen)}")
        for u in yeni_u: print("  + YENİ    ", u)
        for u in silinen: print("  - SİLİNMİŞ", u)
        for u, fark in degisen:
            print("  ~ DEĞİŞTİ ", u)
            for s in fark[:6]: print("       ", s[:100])


if __name__ == "__main__":
    main()
