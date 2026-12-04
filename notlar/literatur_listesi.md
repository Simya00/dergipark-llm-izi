# Literatür Okuma Listesi

Başlangıç: 2026-12-04. Bulunan her kaynak buraya eklenir; okundukça "durum"
güncellenir. A düzeyindekilerin okuma kartı `literatur.md`'ye yazılır.
Eski kayıtlar silinmez; künyesi yanlış çıkan kaynak "geçersiz" diye işaretlenir.

**Düzey:** A = derin okuma (okuma kartı), B = hızlı okuma (özet + yöntem +
sonuç, 2–3 satır not), C = yalnızca alıntı. Düzeyler Claude'un önerisi;
kullanıcı onaylar.

**Konu:** a = aşırı kelime / dağılım temelli yöntemler; b = başka dillerde
aynı yöntem; c = yapay zekâ metni tespiti (dedektörler); d = Türkçe akademik
yazım, söz varlığı, kalıp ifadeler; e = Türkiye bağlamı, akademisyen görüşleri.

**Künye:** "doğrulandı" = tam metin ya da yayın sayfası görüldü;
"bilinen" = Claude'un bildiği bir çalışma ama künye henüz kaynaktan
kontrol edilmedi; "bulunmalı" = tanım var, künye yok; "tanınmadı" =
Claude bu çalışmayı tanımıyor, var olup olmadığı kontrol edilmeli.

**Not (2026-12-04):** 2. gruptaki kaynakların açıklamaları kullanıcının
yapıştırdığı, kaynağı belirtilmemiş bir metinden geliyor (büyük olasılıkla
başka bir yapay zekâ). Açıklamalar ve yıllar okunana kadar doğrulanmamış
sayılır; özellikle "tanınmadı" olanlar uydurma olabilir.

---

## Öncelik 1 — önce bunlar

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 1 | Lee (2026), *An LLM-Associated Register Shift in Korean Journal Abstracts: A Morphology-Aware Excess-Vocabulary Study, 2018–2026*, arXiv:2609.07447 | b | A | web araması (2026-10-24) | 2026-10-24 | bilinen | ikincil özet okundu (2026-12-04, kart `literatur.md`); tam metin bekleniyor |
| 2 | Kobak, González-Márquez, Horvát, Lause (2025), *Delving into LLM-assisted writing in biomedical publications through excess vocabulary*, Science Advances 11(27); arXiv:2406.07016 | a | A | kaynak çalışma | 2026-10-24 | bilinen (kodu okundu 2026-11-11; makale metni okunmadı) | okunacak |

## Öncelik 2 — Lee ve Kobak'ın kaynakçasından seçilecekler

Lee ve Kobak okunurken kaynakçalarındaki işimize yarayabilecek çalışmalar
buraya eklenir (hangi makalenin kaynakçasından geldiği "nereden" sütununa).

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 23 | Holzwarth vd., karışım modeli ile LLM yaygınlık tahmini (alt sınırın ötesinde) | a | A | Lee (2026) özeti | 2026-12-04 | bulunmalı (yıl, başlık) | okunacak |
| 24 | Kiwi (Korece biçimbilim çözümleyicisi) — yalnızca Türkçe karşılığı (Zemberek) yanında anmak için | e | C | Lee (2026) özeti | 2026-12-04 | bulunmalı | — |

## Öncelik 3 — sonra bunlar

### Önceden listede olanlar (`literatur.md`, 2026-10-24)

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 3 | Koo, Kim, Kim (2026), *Language and Information* (Korece KCI özetleri) | b | A | web araması | 2026-10-24 | bulunmalı (başlık yok) | okunacak |
| 4 | Tübingen grubu, PubMed Central tam metinleri (Aralık 2025) | a | B | ikincil kaynak | 2026-10-24 | bulunmalı (asıl kaynak) | okunacak |
| 5 | arXiv:2602.03864 (2026), inşaat ve çevre mühendisliği yazımı, 25 yıl | a | B | web araması | 2026-10-24 | bulunmalı (yazar yok) | okunacak |
| 6 | Er & Çoğalmış (2024), *Determining Whether a Turkish Text is Produced by Artificial Intelligence or Human*, IEEE ICMI 2024 | c | B | web araması | 2026-10-24 | bilinen | okunacak |
| 7 | İZÜ lisansüstü tezi, *Yapay Zekâ ile Üretilmiş Türkçe Bir Metni Tespit Etmek* (2. gruptaki "Er, İZÜ tezi" ile aynı olabilir; 6 ile ilişkisi kontrol edilecek) | c | B | web araması + kullanıcı | 2026-10-24 | bulunmalı (yazar, yıl) | okunacak |
| 8 | MDPI *Applied Sciences* 15(10):5541, Türkçe LSTM dedektörü | c | B | web araması | 2026-10-24 | bulunmalı (yazar, başlık) | okunacak |

### Kullanıcının eklediği (2026-12-04)

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 9 | Liang vd. (2024a), hakem raporlarında LLM kullanımı (*Monitoring AI-Modified Content at Scale*, ICML 2024) | a | A | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 10 | Liang vd. (2024b), bilimsel makalelerde LLM kullanımı (*Mapping the Increasing Use of LLMs in Scientific Papers*) | a | A | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 11 | Gray (2024), "ChatGPT contamination": bilimsel literatürde LLM yaygınlığı tahmini | a | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 12 | Geng & Trotta (2024), *Is ChatGPT Transforming Academics' Writing Style?* (arXiv özetleri) | a | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 13 | Sadasivan vd. (2023), *Can AI-Generated Text be Reliably Detected?* | c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 14 | Weber-Wulff vd. (2023), *Testing of detection tools for AI-generated text*, Int. J. for Educational Integrity | c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 15 | Liang vd. (2023), *GPT detectors are biased against non-native English writers*, Patterns | c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 16 | *Makalelerde Yapay Zekâ Varlığının Değerlendirilmesi* (DergiPark, 2026) | c | B | kullanıcı | 2026-12-04 | bulunmalı (yazar, dergi) | okunacak |
| 17 | Bergin (2026), *Söz Varlığı Unsurları Bağlamında Yapay Zekâ ve Öğrenci Metinleri* (DergiPark) | d | B | kullanıcı | 2026-12-04 | tanınmadı | okunacak |
| 18 | Akademisyenlerin yapay zekâ kullanımına ilişkin görüşleri (DergiPark çalışmaları) — **tek bir eser değil, konu**; somut 1–2 çalışma seçilmeli | e | B | kullanıcı | 2026-12-04 | bulunmalı | seçilecek |
| 19 | Akademik yazımda yapay zekâ / bilimsel yayınların yapay zekâ ile analizi (DergiPark incelemeleri) — **tek bir eser değil, konu**; somut 1–2 çalışma seçilmeli | e | C | kullanıcı | 2026-12-04 | bulunmalı | seçilecek |
| 20 | Antoun vd. (2023/2024), Fransızcada ChatGPT metni tespiti (*Towards a Robust Detection of Language Model Generated Text: Is ChatGPT that Easy to Detect?*); yıl kontrol edilecek | b/c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 21 | "MHEL-LLaMo" çok dilli değerlendirme (Fransızca, Almanca, İtalyanca, Fince, İsveççe) | b | B | kullanıcı | 2026-12-04 | **tanınmadı** | önce varlığı kontrol |
| 22 | Matsui (2024 / 2026), Japonca akademik yazımda LLM tercihleri ve kalıp ifadeler | b | B | kullanıcı | 2026-12-04 | **tanınmadı** | önce varlığı kontrol |

**Doğrulanmamış iddia (2. gruptaki metinden):** "Tokenizasyonun İngilizceye
göre ayarlanması diğer dillerde daha dar, tekrarlayıcı bir kelime havuzu
(lexical narrowing) yaratır." Kaynağı (20 ya da 21) okunmadan makalede
kullanılmaz.
