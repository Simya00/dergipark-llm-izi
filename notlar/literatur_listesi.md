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
| 1 | Lee (2026), *An LLM-Associated Register Shift in Korean Journal Abstracts: A Morphology-Aware Excess-Vocabulary Study, 2018–2026*, arXiv:2609.07447 | b | A | web araması (2026-10-24) | 2026-10-24 | bilinen | ikincil özet okundu (2026-12-04); **tam metin §3–§5.2 okundu (2026-12-07**, kart `literatur.md`); **s. 1–24 (özet–§9) okundu 2026-12-19** (kart `literatur.md`, alt sınır sayıları doğrulandı); s. 25–30 (kaynakça, ekler A–J) bekliyor; kaynakçadan no 23 (Holzwarth vd.) ve 24 (Kiwi) künyesi alınacak |
| 2 | Kobak, González-Márquez, Horvát, Lause (2025), *Delving into LLM-assisted writing in biomedical publications through excess vocabulary*, Science Advances 11(27); arXiv:2406.07016 | a | A | kaynak çalışma | 2026-10-24 | doğrulandı (arXiv v5, 03.07.2025; kodu 2026-11-11) | okundu 2026-12-04 (makine çevirisi, kaynakça listesi hariç; kart `literatur.md`) |

## Okuma planı — 2026-12-19 (kullanıcı beş makale okuyor)

| sıra | kaynak | liste no | neden |
|---|---|---|---|
| 1 | Lee (2026), s. 1–24 okundu; s. 25–30 kaldı | 1 | alt sınır sayıları; kart ve `lee_ozeti.md` yazıldı |
| 2 | Liang vd. (2024b), arXiv:2404.01268 | 10 | Giriş 1.2; dağılım düzeyi yaklaşım |
| 3 | Yakura vd. (2024), arXiv:2409.01754 | 26 | A2 varsayımı: insanlar LLM kelimelerini benimsiyor mu |
| 4 | Er & Çoğalmış (2024), IEEE ICMI | 6 | Giriş 1.3; DergiPark özetleriyle tek Türkçe dedektör çalışması |
| 5 | Gray (2024), arXiv:2403.16887 | 11 | Giriş 1.2; kelime sıklığıyla yaygınlık tahmini |

Yedek: Geng & Trotta (no 12), Padmakumar & He (no 38). Her biri için 3–4 satırlık
not kullanıcıdan gelince `literatur.md`'ye okuma kartı yazılır.

## Öncelik 2 — Lee ve Kobak'ın kaynakçasından seçilecekler

Lee ve Kobak okunurken kaynakçalarındaki işimize yarayabilecek çalışmalar
buraya eklenir (hangi makalenin kaynakçasından geldiği "nereden" sütununa).

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 23 | Holzwarth vd., karışım modeli ile LLM yaygınlık tahmini (alt sınırın ötesinde) | a | A | Lee (2026) özeti | 2026-12-04 | bulunmalı (yıl, başlık) | okunacak — DİKKAT: Lee tam metni §3–5.2'de anılmıyor; Lee'nin senaryo hesabı kendi formülü (π = (P−Q)/(s−Q)); kaynakçada var mı kontrol edilecek |
| 25 | Tang, Chuang, Hu (2024b), LLM tarafından üretilen metni tespit etme bilimi, *Communications of the ACM* 67(4):50–59 | c | B | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 26 | Yakura vd., *Empirical evidence of Large Language Model's influence on human spoken communication*, arXiv:2409.01754 (v1 2024-09-03; v4 2026-07-16) — insanlar LLM kelimelerini kendi diline alıyor mu (sınırlılık) | a | B | Kobak kaynakçası | 2026-12-04 | özgün başlık ve sürümler arXiv özetinden (2026-12-20); atıf yılı/sürüm ve hakemli statü teyit edilecek | kullanıcı okudu ve özetledi 2026-12-20 (kart `literatur.md`); sürüm/statü teyidi kaldı |
| 27 | Astarita, Kruk, Reerink, Gómez (2024), astronomi yayınlarında ChatGPT kullanımı, arXiv:2406.17324 | a | B | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 28 | Liu & Bu (2024), makale yazımında yapay zekâ ile yazar profilleri ilişkisi (ön baskılar), arXiv:2404.15799 | a | B | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 29 | Cheng vd. (2024), yapay zekâ metni bilimsel yazıma sızdı mı? Ön baskı platformlarının geniş ölçekli analizi, bioRxiv 2024-03 | a | B | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 30 | Picazo-Sanchez & Ortiz-Martin (2024), ChatGPT'nin araştırmalar üzerindeki etkisi, *Applied Intelligence* 1–17 | c | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 31 | Akram (2024), arXiv gönderilerinde yapay zekâ metni (tespit aracıyla), arXiv:2403.13812 | c | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 32 | Lazebnik & Rosenfeld (2024), arXiv:2401.16807; Desaire vd. (2023), *Cell Reports Physical Science* 4(6) — LLM metni insan metninden ayırt edilebilir | c | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 33 | Van Noorden & Perkel (2023), Yapay zekâ ve bilim: 1.600 araştırmacının görüşleri, *Nature* 621(7980):672–675 | e | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 34 | Karlinsky & Kobak (2021), Dünya Ölüm Veri Seti ile aşırı ölüm, *eLife* 10:e69336 — yöntemin esin kaynağı | a | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 35 | Bochkarev, Solovyev, Wichmann (2014), sözcük evriminde evrenseller ve tarihsel rastlantılar, *J. R. Soc. Interface* 11(101):20140841 | a | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 36 | González-Márquez, Schmidt, Schmidt, Berens, Kobak (2024), biyomedikal araştırmaların manzarası, *Patterns* | a | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 37 | Kendall & Teixeira da Silva (2024), LLM'lerin bilimsel yayıncılıkta kötüye kullanımı: yazarlık, yağmacı yayıncılık, makale fabrikaları, *Learned Publishing* 37(1):55–62 — Türkiye bağlamı (YÖK yağmacı dergi kararı) ile ilişkili | e | B | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 38 | Padmakumar & He (2023), dil modelleriyle yazmak içerik çeşitliliğini azaltır mı?, arXiv:2309.05196 — "LLM mevcut kalıpları abartıyor" hipotezimizle ilişkili | a | B | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 39 | Berdejo-Espinola & Amano (2023), yapay zekâ araçları bilimde eşitliği artırabilir, *Science* 379(6636):991 — anadili İngilizce olmayan araştırmacılar | e | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 40 | Choudhury (2023), üretken yapay zekânın bir dil problemi var, *Nature Human Behaviour* 7(11):1802–1803 — İngilizce dışı diller | b | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 41 | Bizzoni vd. (2020), 250 yıllık İngiliz bilimsel yazımında dilsel çeşitlilik ve değişim, *Frontiers in AI* 3:73; Hall, Jurafsky, Manning (2008), konu modelleriyle fikirler tarihi, EMNLP — giriş: bilimsel yazım zamanla değişir | a | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 42 | Walters & Wilder (2023), ChatGPT'nin ürettiği kaynakçalarda uydurma ve hatalar, *Scientific Reports* 13:14045 | e | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 43 | Politika: Brainard (2023), *Science* 379(6634):740–741; Kaiser (2023), *Science* 381(6655):261; Thorp (2023), *Science*; Stokel-Walker (2023), *Nature* 613:620–621 | e | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 44 | Riskler (tartışma bölümü yazılırsa): Mittelstadt, Wachter, Russell (2023); Lindsay (2023); Nakadai, Nakawake, Shibasaki (2023) — üçü de *Nature Human Behaviour* 7(11) | e | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 45 | Brinkmann vd. (2023), Makine kültürü, *Nature Human Behaviour* 7(11):1855–1868 — Yakura (no 26) ile birlikte, insanların LLM dilini benimsemesi | e | C | Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | — |
| 24 | Kiwi (Korece biçimbilim çözümleyicisi) — yalnızca Türkçe karşılığı (Zemberek) yanında anmak için | e | C | Lee (2026) özeti | 2026-12-04 | bulunmalı (Lee kaynakçası [13]) | — |

Kobak'ın kaynakçasında olup listeye **alınmayanlar** (konumuzla ilgisi
zayıf; gerekirse geri alınır): Ahmed vd. 2023; Alvero vd. 2024; Bai vd. 2024;
Bender vd. 2021; Bird vd. 2009 (NLTK; biz kullanmıyoruz); Blevins & Mullen
2015 (cinsiyet tahmini); Borgeaud vd. 2022 ve Lewis vd. 2020 (RAG); Dworkin
vd. 2020; Gu vd. 2021; Heersmink 2024; İslam vd. 2021 ve Msemburi vd. 2023
(aşırı ölüm; benzetme anlatılırsa no 34 yeter); Ji vd. 2023, Zhang vd. 2023,
Tang vd. 2024a, Kim vd. 2024, Zheng & Zhan 2023 (halüsinasyon/özetleme);
McCoy vd. 2023; Navigli vd. 2023; Pedregosa vd. 2011 (scikit-learn; biz
kullanmıyoruz); Retraction Watch 2023; Van der Maaten & Hinton 2008 (t-SNE);
Van Veen vd. 2024; Zhang vd. 2024.

## Öncelik 3 — sonra bunlar

### Önceden listede olanlar (`literatur.md`, 2026-10-24)

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 3 | Koo, Kim, Kim (2026), *Language and Information* (Korece KCI özetleri) | b | A | web araması | 2026-10-24 | bulunmalı (başlık yok) | okunacak |
| 4 | Tübingen grubu, PubMed Central tam metinleri (Aralık 2025) | a | B | ikincil kaynak | 2026-10-24 | bulunmalı (asıl kaynak) | okunacak |
| 5 | arXiv:2602.03864 (2026), inşaat ve çevre mühendisliği yazımı, 25 yıl | a | B | web araması | 2026-10-24 | bulunmalı (yazar yok) | okunacak |
| 6 | Er & Çoğalmış (2024), *Determining Whether a Turkish Text is Produced by Artificial Intelligence or Human*, IEEE (ICMI 2024 PDF'ten teyit edilemedi) | c | B | web araması | 2026-10-24 | başlık ve yazarlar PDF'ten doğrulandı (2026-12-20); yayın yeri/yılı teyit edilecek | tam metin okundu 2026-12-20 (kart `literatur.md`) |
| 7 | İZÜ lisansüstü tezi, *Yapay Zekâ ile Üretilmiş Türkçe Bir Metni Tespit Etmek* (2. gruptaki "Er, İZÜ tezi" ile aynı olabilir; 6 ile ilişkisi kontrol edilecek) | c | B | web araması + kullanıcı | 2026-10-24 | bulunmalı (yazar, yıl) | okunacak |
| 8 | MDPI *Applied Sciences* 15(10):5541, Türkçe LSTM dedektörü | c | B | web araması | 2026-10-24 | bulunmalı (yazar, başlık) | okunacak |

### Kullanıcının eklediği (2026-12-04)

| no | kaynak | konu | düzey | nereden | eklenme | künye | durum |
|---|---|---|---|---|---|---|---|
| 9 | Liang vd. (2024a), *Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews*, ICML 2024 | a | A | kullanıcı + Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 10 | Liang vd. (2024b), *Mapping the Increasing Use of LLMs in Scientific Papers*, arXiv:2404.01268 | a | A | kullanıcı + Kobak kaynakçası | 2026-12-04 | özgün başlık ve künye PDF'ten alındı (2026-12-20, v1 1 Nisan 2024); hakemli statü teyit edilecek | ana metin s. 1–10 okundu 2026-12-20 (kart `literatur.md`); ekler s. 11–25 kaldı |
| 11 | Gray (2024), ChatGPT "contamination": bilimsel literatürde LLM yaygınlığı tahmini, arXiv:2403.16887 | a | B | kullanıcı + Kobak kaynakçası | 2026-12-04 | özgün başlık ve künye PDF'ten alındı (2026-12-20; v1 Mart 2024); hakemli statü teyit edilecek | tam metin okundu 2026-12-20 (kart `literatur.md`); istatistiksel doğrulama yok |
| 12 | Geng & Trotta (2024), *Is ChatGPT Transforming Academics' Writing Style?*, ICML 2024 Next Generation of AI Safety çalıştayı | a | B | kullanıcı + Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak) | okunacak |
| 13 | Sadasivan vd. (2023), *Can AI-Generated Text be Reliably Detected?* | c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 14 | Weber-Wulff vd. (2023), *Testing of detection tools for AI-generated text*, Int. J. for Educational Integrity | c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 15 | Liang vd. (2023), *GPT detectors are biased against non-native English writers*, Patterns | c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 16 | *Makalelerde Yapay Zekâ Varlığının Değerlendirilmesi* (DergiPark, 2026) | c | B | kullanıcı | 2026-12-04 | bulunmalı (yazar, dergi) | okunacak |
| 17 | Bergin (2026), *Söz Varlığı Unsurları Bağlamında Yapay Zekâ ve Öğrenci Metinleri* (DergiPark) | d | B | kullanıcı | 2026-12-04 | tanınmadı | okunacak |
| 18 | Akademisyenlerin yapay zekâ kullanımına ilişkin görüşleri (DergiPark çalışmaları) — **tek bir eser değil, konu**; somut 1–2 çalışma seçilmeli | e | B | kullanıcı | 2026-12-04 | bulunmalı | seçilecek |
| 19 | Akademik yazımda yapay zekâ / bilimsel yayınların yapay zekâ ile analizi (DergiPark incelemeleri) — **tek bir eser değil, konu**; somut 1–2 çalışma seçilmeli | e | C | kullanıcı | 2026-12-04 | bulunmalı | seçilecek |
| 20 | Antoun vd. (2023/2024), Fransızcada ChatGPT metni tespiti (*Towards a Robust Detection of Language Model Generated Text: Is ChatGPT that Easy to Detect?*); yıl kontrol edilecek | b/c | B | kullanıcı | 2026-12-04 | bilinen | okunacak |
| 21 | "MHEL-LLaMo" çok dilli değerlendirme (Fransızca, Almanca, İtalyanca, Fince, İsveççe) | b | B | kullanıcı | 2026-12-04 | **tanınmadı** | önce varlığı kontrol |
| 22 | Matsui (2024), PubMed kayıtlarında ChatGPT sonrası tıbbi yazımda bazı terimlerin değişimi, medRxiv 2024-05 | a | B | kullanıcı + Kobak kaynakçası | 2026-12-04 | künye Kobak kaynakçasından (başlık makine çevirisinden; özgün İngilizce başlık kaynaktan alınacak). **DİKKAT:** kullanıcının yapıştırdığı yapay zekâ metni bunu "Japonca akademik yazım" diye anlatıyordu; Kobak'ın kaynakçasına göre konu PubMed (İngilizce). O açıklama yanlıştı; "2026" sürümü bulunmadı | okunacak |

**Doğrulanmamış iddia (2. gruptaki metinden):** "Tokenizasyonun İngilizceye
göre ayarlanması diğer dillerde daha dar, tekrarlayıcı bir kelime havuzu
(lexical narrowing) yaratır." Kaynağı (20 ya da 21) okunmadan makalede
kullanılmaz.
