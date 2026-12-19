# Makale iskeleti — v4 TASLAK (Claude, 2026-12-17; alt başlıklar kullanıcı onayıyla işlendi)

v1 (12-04), v2 (12-16), v3 (12-17) git geçmişinde. v4 = v3 + tüm alt başlıklar.
İçeriği henüz olmayan alt başlıklar boş `[ ]` olarak durur; sonra bakılacak.

**Başlık (kullanıcı seçti, 11-14):** Kelimeleri Ayarlama Enstitüsü: DergiPark
Özetlerinde Büyük Dil Modeli İzleri. *Açık soru:* "İzleri" iddia taşıyor
(danışman_sorulari §4).

Durum: `[x]` sonuç/kayıt hazır, yalnızca yazılacak · `[~]` kısmen · `[ ]` henüz yok.
**Kaynak** = yazarken bakılacak dosya. **Kapsam donduruldu (12-16, `kapsam.md`):**
yeni koşul, model ya da sağlamlık analizi eklenmez; yeni fikir "Gelecek çalışma".
**Ü listesi kararı (kullanıcı, 12-14): hocanın kör etiketleri esas; ana sonuçlar bunlarla
hesaplandı.** Kullanıcı etiketleri yalnızca Ek B'de.

**Yazım sırası (Claude önerisi):** 2 Veri → 3 Yöntem → 4 Bulgular → 6 Sınırlılıklar;
en sonda 1 Giriş, 5 Tartışma, Özet, 7 Sonuç.

---

## Özet (TR / EN) — en son
- [ ] Sorun → veri → yöntem → ana sayı (A) + plasebo → deney → sınırlılık. 200 kelime.

## 1. Giriş — sonra (Lee'nin devamına ve deney sonuçlarına bağlı)
- [ ] 1.1 Akademik yazımda dil modelleri
- [ ] 1.2 Aşırı kelime yaklaşımı ve İngilizce bulgular (Kobak vd. 2025)
- [ ] 1.3 Türkçe literatür: dedektör çalışmaları (Er & Çoğalmış 2024 vb.); DergiPark genelinde dağılım ölçümü yok
- [~] 1.4 Boşluk ve katkı. Lee (2026) §3–5.2 okundu: Korece için biçimbilimli aşırı kelime, iki dilli kıyas, dergi paneli, plasebo, 16 koşullu pozitif kontrol → "eklemeli dilde ilk" ve "iki dilli ilk" geçersiz. **Lee hakemsiz çalışma kâğıdı (v8; INTFRAME Research, kurum niteliği doğrulanmadı; özet: `lee_ozeti.md`).** Bizim farkımız: Türkçe ve DergiPark'a özgü veri sorunları; **gerçek ön kayıt** (Lee işaretçileri önceki geçişte sabitlemiş, "ön kayıttan zayıf" diyor); elle iki işaretleyicili üslup/içerik ayrımı; yıl ayrımlı seçim–ölçüm (Lee dergi ayrımlı); Türkçe–Korece karşılaştırma. **Kaynak:** `literatur.md` Lee kartı
- [~] 1.4b **Konumlandırma (kullanıcı kararı 12-17; danışman önerisi: "Lee'nin Türkçe tekrarı" itirazına karşı):** makale bilinçli olarak **"ön kayıtlı, Türkçe karşılaştırma"** diye sunulur; katkı cümlesi açık yazılır (Türkçe + gerçek ön kayıt + elle üslup/içerik ayrımı + DergiPark veri sorunları + Lee ile doğrudan sayısal kıyas). **Kıyas cümlesi yazılmadan önce Lee'nin rakamları tam metinden doğrulanacak** (aşağıda 5.3 ve kullanıcı kararı bekleyen konular 8–9).
- [ ] 1.5 Araştırma soruları ve makalenin düzeni: (1) kelime kayması, (2) alt sınır, (3) modellerin yeniden yazımı bu kaymayı üretiyor mu, (4) İngilizce özetlerde fark (H-İng)

## 2. Veri — önce
- [x] 2.1 Kaynak ve toplama (OAI-PMH; 844.745 makale, 3.124 dergi; 23–25 Ekim 2026). **Kaynak:** yontem §1
- [x] 2.2 Ayrıştırma ve metin temizliği (HTML, bozuk karakter, NFC, fazla noktalı i). **Kaynak:** §2, §4.5–4.6, §10.1
- [x] 2.3 Yayın yılı tanımı ve elle doğrulama (çevrim içi yıl; A %60,9 / B %68,5 tam yıl, ±1 yıl 72/73; arşiv kuralı). **Kaynak:** §3. **Yıl tanımı yöntem notunda hâlâ "kullanıcı onayı bekleniyor" (§3.4; karar dökümü #15).**
- [x] 2.4 Dil temizliği ve iki dilli alanların dışarıda bırakılması (kural tabanlı bölme %32 → yerel LLM %78 → ön kayıtlı eşik %98 tutmadı). **Kaynak:** §4
- [x] 2.5 Birleşik kelime onarımı (bölünen 143/146 %97,9; bölünmeyen 70/72). **Kaynak:** §5
- [x] 2.6 Veri dondurma ve son örneklem. **Kaynak:** §5.1
  - Öz dilleri TR 667.474 / EN 635.920; özsüz 46.540; yıl kaynağı: tarih 624.728, arşiv 173.496, aralık dışı 40.665, cilt-yıl 5.856
  - **Tablo 1** (tüm veri, TR özet, 2018→2025): 30.649 · 34.614 · 41.572 · 45.700 · 45.968 · 45.763 · 48.461 · 53.668. Kısa panel (710 dergi): 17.464 · 20.204 · 24.848 · 28.392 · 28.632 · 28.519 · 29.621 · 31.091
  - [ ] Tablo 1'e İngilizce özet sayıları ve panel dergi sayıları (`dergi_paneli.py`)
  - **Doğrulama özeti tablosu** (kullanıcının elle kontrolü, Wilson %95): dil etiketi düzeltme 45/50; bozuk karakter 73/73, 35/35, 71/71, 65/65; fazla noktalı i 62/62; birleşik kelime 143/146 ve 70/72; gövdeleme 73/73

## 3. Yöntem — önce
- [x] 3.1 Aşırı kelime yöntemi (Kobak vd. ile birebir: 250–4000 karakter, yumuşatma, aşırılık kuralı, karşı-olgusal T−2). **Kaynak:** §6, `literatur.md`. **Yorum notu:** 2025'in tabanı 2023 → sonuç "LLM'siz dünyaya göre" değil **"2022–2023 eğilimine göre fazlalık"**. Özet uzunluğu yılda 3–5 kelime artıyor (TR 2015: 130 → 2025: 178; ekte)
- [x] 3.2 Türkçe için gövde düzeyi (Zemberek); gerekçe; tekrarlanabilirlik farkı (42 gövde / 219 kayıt). **Kaynak:** §6.1
- [x] 3.3 Dergi paneli (≥12 makale/yıl; kısa 2021–25, uzun 2015–25; dış gerekçe TR Dizin). **Kaynak:** §7
- [x] 3.4 Ü/İ işaretleme: kılavuz, kör işaretleme, **hoca etiketleri esas**, kullanıcı etiketleri Ek'te (gerekçe ve makale metni §6.4'te); hocanın B/D etiketleri Ü sayılmaz; kappa 0,35. **Kaynak:** §6.4
- [x] 3.5 Kılavuz kontrol seti (Kobak etiketleriyle sınama; eşikler: içerik→Ü ≤ %30, kappa ≥ 0,6; hoca kappa 0,77). **Kaynak:** §6.3
- [x] 3.6 Alt sınır: A (çapraz seçim, ana), C (Kobak birebir, iyimser); X = %10 kuralı. **Kaynak:** §6.2
  - [ ] Tanımlama varsayımları A1 (karşı-olgusal doğru), A2 (fazlalık LLM'den), A3 (öz bir kez sayılır); **"koşullu alt sınır"** ifadesi (Lee §4.7). **Kaynak:** §6.2.3
- [x] 3.7 Plasebo kuralı ve sonucun yorum kuralı (hesaplamadan önce yazıldı, 12-16): A plasebo en büyüğünü geçerse "LLM ile ilişkili üslup izi var; Korece'den küçük ve daha geç" (hangi yılın geçtiği aynen yazılır); geçmezse "güvenilir iz bulunamadı ya da yöntemin duyarlılığının altında". **Kaynak:** §6.2.1, §6.2.2
  - [~] Sonradan eklenen duyarlılık (§6.5, 12-04, **sonuçlar görüldükten sonra**): 3 harften kısa gövdeler çıkarılınca A/C/plasebo; ana sonuç değişmez, "sonradan eklendi" notuyla. *Kapsam dondurmasıyla ilişkisi kullanıcı kararı bekliyor.*
- [~] 3.8 Ön kayıtlı aday listeler (TR, EN) ve İngilizce hipotezi H-İng. **Kaynak:** §8, §6.2
- [x] 3.9 LLM yeniden yazım deneyi: 2018–2021'den 200 özet (LLM öncesi); iki model (claude-sonnet-5-5, gpt-6.2-sol; ayar yok). **K1** "akademik" yeniden düzenle; **K2 = K1'den yalnızca "akademik" sözü çıkarılmış hali** (v1'deki "yalnız düzelt" değil, kullanıcı kararı 12-07); **K3** İngilizce → Türkçe, **yan deney** (122 örnek, 78'i dışarıda; yön gerçekçi değil). 19 örnek değiştirildi (13 İngilizce + 6 boşluk kaybı). Lee'nin pozitif kontrolüyle eşleme: K1 ≈ düzenleme–yeniden yazma arası. **Kaynak:** §9, §6.2.3
- [x] 3.10 Deney analizi: elle kalite kontrolü (kör A–D; S1/S2/S3), sayım kuralları (McNemar + BH; ortak işaretçi; K1↔K2; DergiPark karşılaştırması; K3). **Kaynak:** §9.1
- [ ] 3.11 Ön kayıt zaman çizelgesi (hangi karar sonuçtan önce/sonra): gövdede 1 paragraf, ayrıntı **Ek A** (`karar_dokumu.md`, 25 satır)

## 4. Bulgular — önce (4.2, 4.5, 4.8 hesap bekliyor)
- [~] 4.1 Yıllara göre aşırı kelime (Şekil 1). Gövde düzeyi, δ>0,01 sayısı 2018→2025: tüm veri 82 · 60 · 12 · 35 · 6 · 22 · 120 · 237; kısa panel 65 · 90 · 22 · 43 · 18 · 17 · 124 · 231. 2019 yüksek (klinik kelimeler)
- [ ] 4.2 İşaretçi gövdelerin niteliği: Ü/İ dağılımı ve örnekler. Hoca etiketleri: 379 gövde → Ü 241, İ 133, B 4, D 1. *Hoca etiketleriyle yıllık Ü/İ tablosu henüz çıkmadı.*
- [x] 4.3 Alt sınır tahmini (Tablo 2) ve plasebo; yorum 3.7'deki kurala göre. Plasebo dağılımı −%5,1…+%1,2: olumsuz yönde büyük sapmalar var (kural yalnızca en büyüğe bakıyor; yorumda belirtilmeli)
- [x] 4.4 Sağlamlık: kısa panel (Tablo 2'de); kullanıcı etiketleriyle sonuç Ek B'de
- [ ] 4.5 Ön kayıtlı aday listelerin sonucu (TR + EN). `liste_kontrol` / `alt_sinir` komutları bekliyor
- [~] 4.6 İngilizce özetler (H-İng). Kelime düzeyi δ>0,01 EN 2018→2025: 69 · 70 · 114 · 110 · 3 · 44 · 190 · 266 (TR: 56 · 43 · 10 · 25 · 5 · 7 · 103 · 215). İlk okuma: "daha büyük" desteklenmiyor (TR ×7,7, EN ×3,6), "daha erken" belirsiz; **yanlış çıkması da raporlanacak. Dil içi okuma kuralı sonuçlar görüldükten sonra onaylandı → makalede yazılacak.** Eksik: EN↔TR işaretçi oranı (H-İng 2)
- [x] 4.7 Deney: model çıktıları ve elle kalite kontrolü. 120 değerlendirme; anlam korunması katı %95 (Wilson 89,5–97,7), geniş %98,3; ekleme yok; 2 H ikisi bilgi çıkarma; çeviride 4 K. K1'de işaretçi claude 36, chatgpt 33, **ortak 21** (amaç, ardından, ayrıca, bulgu, incele, önem, sapta, sun, yürüt…); K2'de 11 / 21; K1↔K2 anlamlı fark claude 26/39, chatgpt 4/34; tanınmayan kelime %2,86–2,95 (çeviri %3,6). **Kaynak:** `deney/sayim_ozet.txt`, `elle_kontrol_sonuc_2026-12-16.txt`
- [ ] 4.8 Deney: modellerin eklediği gövdeler ↔ DergiPark artışı (kural 4, ters yön dahil) ve K3. *`sayim.py`'de henüz yok*

### Tablo 2 — alt sınır, % (hoca etiketleri; `analiz/alt_sinir_hoca_tum.txt`, `_kisa.txt`)

| | Tüm veri | Kısa panel | Plasebo en büyük (tüm / kısa) | Geçiyor mu? |
|---|---|---|---|---|
| A 2024 seçim → 2025 ölçüm (ana) | +5,1 | +5,7 | +1,2 / +0,4 | Evet |
| A 2025 seçim → 2024 ölçüm | +1,7 | +2,3 | +1,2 / +0,4 | Evet (tüm veride dar) |
| C 2024 (Kobak birebir, iyimser) | +11,8 | +10,7 | +7,3 / +7,5 | Evet (fark dar) |
| C 2025 (Kobak birebir, iyimser) | +15,5 | +15,4 | +7,3 / +7,5 | Evet |
| Ek B: kullanıcı etiketleriyle A (2025 / 2024) | +3,6 / +1,1 | — | — | Şeffaflık için Ek |

## 5. Tartışma — sonra
- [ ] 5.1 Ana bulgunun yorumu: alt sınır ne söyler, ne söylemez (tavan sorunu; A'nın küçüklüğü +%5,1 ↔ C +%15,5: C aynı yıl seçiminin plasebo yıllarında da +2…+7 üretiyor → A'nın ana ölçü olma gerekçesi)
- [ ] 5.2 Kobak vd. (%13,5) ile kıyas: ön kayıt (§6.2.1) C geçerse kıyasa izin veriyor; C geçti → "iyimser, farklı birim" etiketiyle yapılabilir. **Karar kullanıcıda**
- [~] 5.3 **Lee (2026) ile doğrudan kıyas** (konumlandırmanın merkezi) ve Koo vd. (2026); İngilizce ve Türkçe özetler.
  - Lee'nin tam metinden **doğrulanmış** zaman seyri (§5.2): 2023'te hareket yok (plasebo aralığında), 2024 ılımlı, 2025'te genlik ikiye katlanıyor; İngilizce özetlerde artış daha erken.
  - **Lee'nin alt sınır sayıları DOĞRULANDI (PDF, özet + Tablo 9/10, 12-19):** tek kelime (oran ≥ 1,5) 2024 %3,5 · 2025 %10,5 · 2026 %16,1; küme (split-half) %7,8 · %20,6 · %33,0; plasebo tabanı ufukla büyüyor (tek kelime 1,5 / 1,8 / 2,2; küme −0,8…2,9). Yani "Korecede 2025'te %10–20" doğru (10,5 tek kelime, 20,6 küme). Ayrıntı: `literatur.md` kart 12-19.
  - **Ama kıyas elmayla elma değil, Lee'nin kendi uyarısıyla:** "floors do not order the quantities they bound" (§5.9): Lee, Kobak'ın %13,5'ini bile bu yüzden sıralamıyor. Bizim kıyas cümlemiz de "alt sınırlar birbirinden büyüktür" değil, "aynı yöntem ailesiyle ölçülen iz, ölçülen düzeyde, şu kısıtlarla" biçiminde olmalı.
  - **Hangi ölçü hangisiyle:** Lee'nin *küme* sayısı (split-half) **nadir** lemmalardan kurulu (taban payı %1–5; seçim yarı dergide, ölçüm öbür yarıda; ölçülen Q %15–39). Bizim A'nın kümesi taban payı < %10 olan gövdelerden kurulu ve q ≈ %85–92 → A, Lee'nin kümesinin eşi değil. Daha yakın olan iki aday: (i) **C (Kobak birebir)**: 2025 +%15,5 ↔ Lee küme %20,6; 2024 +%11,8 ↔ Lee %7,8 (C iyimser: seçim=ölçüm, plasebosu +%7,3; Lee'nin kümesi plaseboda 0,6–2,2); (ii) Lee'nin *tek kelime* ölçüsü (en büyük tek δ, oran ≥ 1,5): bizde hesaplanmadı, yeni analiz olur (kapsam dondurulmuş → kullanıcı kararı).
  - **Tasarım farkları (kıyasın altına yazılmalı):** karşı-olgusal Lee 2018–2022 doğrusal eğilim ↔ bizde T−2/T−3 (2025'in tabanı 2023; Lee 2023'te hareket yok dediği için etki küçük olabilir, ama yönü aşağı); seçim–ölçüm Lee dergi ayrımlı ↔ bizde yıl ayrımlı; birim Lee kök+sözcük türü ↔ bizde Zemberek gövdesi; Ü/İ Lee sözcük türüyle ↔ bizde elle (hoca); veri KCI ↔ DergiPark.
  - **"Türkçe daha küçük" bulgusu ilginç değil, ölçüm tavanı olabilir:** A 2024→2025'te q = 0,852 → Δ en çok ~14,8 puan; 2025→2024'te q = 0,925 → en çok ~7,5 puan. Lee'nin kümesinde Q %15–39 olduğundan tavanı yok denecek kadar uzak. Küçük A, "Türkçede kullanım az" demek olmayabilir; bu fark ölçü bileşiminden geliyor olabilir (Lee'nin senaryo hesabı bu soruya bakıyor, 5.7). **C 2025'te +%15,5**: Korece aralığında; yani "Türkçe küçük" yalnızca A için doğru ve ölçü seçimine bağlı.
  - **12-16 önceden yazılmış yorum cümlesi ("Korece'den küçük ve daha geç", §6.2.2) iki iddia taşıyor ve "daha geç" Lee okununca zayıf görünüyor:** Lee'de 2023 hareketsiz, başlangıç 2024 sonu (2024 tek kelime 3,5 vs plasebo 1,5); bizde A 2024'te plaseboyu dar farkla geçiyor (+1,7 vs +1,2; panelde +2,3 vs +0,4), yani başlangıç yılı aynı görünüyor. Bizde 2023 için A hesaplanmadı. Kural (eşik, plasebo) değişmez; makalede cümle veriye uygun yazılır ve ön kayıtlı cümleden sapılıyorsa bu açıkça belirtilir. **Karar kullanıcıda.**
  - **Lee'nin İngilizce bulgusu H-İng (1) ile aynı yönde** (İngilizce özetlerde bir yıl önce başlıyor, daha büyük: tek kelime 13,2 / 23,1 / 34,3 vs Korece 3,5 / 10,5 / 16,1). Bizim ilk okumamız (δ>0,01 sayıları) "daha büyük"ü desteklemiyordu; ölçüler farklı → ayrı raporlanacak (4.6).
- [ ] 5.4 Deney bulgularının anlamı (4.7–4.8 bitince)
- [ ] 5.5 2019 örneği: klinik kelimeler, içerik değişimi (Test 1/2 yapılacak mı: hocaya soru §1)
- [ ] 5.6 Bağlam (yalnızca bağlam): TÜBİTAK sayıları, 7100 s. Kanun, YÖK 07.03.2019 — neden-sonuç yok
- [ ] 5.7 Sonraki çalışmalar (kapsam dışı kalanlar: ek düzeyi, n-gram, Gemini, bootstrap, tek kelime sınırı, senaryo hesabı π = (P−Q)/(s−Q), 2019 testleri, alan analizi)

## 6. Sınırlılıklar — önce
- [~] 6.1 Yayın yılı ve veri kapsamı
  - Arşiv kuralı ("≥3 cilt", Claude'un seçimi; doğruluk %60,9): dışlama taban yıllarında çok (2018 ~%15, 2019 ~%17, 2024 ~%3) → dergi bileşimi kayabilir; **C plasebosunun 2018'de yüksek (+%7,3) çıkmasıyla ilişkili olabilir** (ölçülmedi). Kısa panel sağlamlık satırı
  - Çevrim içi yıl ≠ künye yılı (%68,5 tam; yanlışlar künye = +1); 2026 verisi analizde yok
  - yontem §10 (8 madde): OCR, mojibake, kalan işaretler, EN birleşik onarımı kapalı, iki dilli alanlar dışarıda, üç parçalı yapışmalar, "ÖZ…" başlık silme (~%0,02), büyük harfli Türkçe küçültme (%0,4–0,9)
  - Tekrarlanabilirlik: Zemberek eşit puanlı çözümlerde farklı (binde birden az; δ>0,01 tablosu birebir aynı)
- [~] 6.2 Ölçüm: doygunluk ve plasebo düzeyi. A'da q ≈ 0,85–0,92 (p − q küçük bir farkın farkı); C plasebosu yüksek; plasebo dağılımında negatif sapmalar; A2 varsayımı (model üslubunu taklit eden insan ayırt edilemez)
- [~] 6.3 Etiketleme: ilk kör kappa 0,35; kılavuz sonradan yazıldı (koşul farkı); hoca etiketi esas, tek işaretleyici; kontrol setinde hoca kappa 0,77; kullanıcının İngilizce düzeyi (sözlük serbest)
- [~] 6.4 Sonradan/karışık verilen kararlar (#5, #7, #11, #12, #18, #19, #24 ve §6.5): karar dökümü
- [~] 6.5 Deney: iki model; 2026 modelleri ≠ 2023–2024; API ≠ web arayüzü; K2'de "yalnız düzelt" ölçülmedi; K3 küçük (122), yön gerçekçi değil; örnekler Ekim ayrıştırmasından
- [ ] 6.6 Neden-sonuç iddiası yok (yazarların izi silmesi, yayın sayısı artışı, başka açıklamalar)

## 7. Sonuç
- [ ] 3–4 cümle

## Ekler
Ek A karar dökümü · Ek B kullanıcı etiketleriyle A + kappa · Ek C Kobak kontrol seti · Ek D uzun panel · Ek E deney elle kontrol ayrıntısı · Ek F yapay zekâ asistanı kullanım beyanı (danışman_sorulari §6)

## Yazmadan önce kullanıcı kararı bekleyen konular
1. **Makale dili ve hedef dergi** (hocayla 15 dk; danışman değerlendirmesi de "dergi seçilsin" dedi).
2. **Yıl tanımı onayı** (§3.4, karar dökümü #15).
3. **Kobak %13,5 ile kıyas** yapılsın mı (5.2).
4. **Başlıktaki "İzleri"** (danışman_sorulari §4).
5. **Kapsam dondurma ↔ §6.5:** duyarlılık analizi (sonuç görüldükten sonra eklenmiş, karar dökümünde karşılığı yok) ana metne mi Ek'e mi.
6. **2026 verisi** bu makaleye girsin mi; 2019 Test 1/2; mevzuat bağlamı; birleştirme listesi kurulmasın onayı; yapay zekâ kullanım beyanı biçimi.
7. **"Ön kayıtlı Türkçe karşılaştırma" konumlandırması (12-17):** Lee'nin sayıları PDF'ten doğrulandı (12-19). Karar bekleyenler: (a) kıyas hangi ölçüyle yapılacak (C ↔ Lee küme; A ile doğrudan kıyas yapılmayacak mı), (b) Lee'nin tek kelime ölçüsü bizde hesaplansın mı (yeni analiz, kapsam dondurulmuş), (c) ön kayıtlı yorum cümlesindeki "daha geç" ifadesi (5.3).
8. `kapsam.md` gövdesi eski ("ortak karar bekliyor", "üç etiket setiyle sağlamlık"); başka oturumun dosyası, dokunulmadı.

*Kapanan:* de/da/al gibi sık gövdeler: hoca D vermiş, D Ü sayılmaz (karar 12-16) → A'nın işaretçi listesinde yok (çıktıdan doğrulandı). C'de süzgeç olmadığı için orada etkisi ayrıca bakılabilir (çıktı listesi sayı veriyor, gövde adı vermiyor).

## Kaynaklar — durum (ayrıntı: `literatur.md`, `literatur_listesi.md`)
| Kaynak | Yer | Durum |
|---|---|---|
| Kobak vd. (2025), *Sci. Adv.* | Giriş, Yöntem, Tartışma | Kod ve tam metin okundu (12-04) |
| Lee (2026), arXiv:2609.07447 (hakemsiz, v8) | 1.4, 3.6, 3.9, 5.3 | s. 1–24 okundu (12-19); s. 25–30 (kaynakça, ekler) bekliyor |
| Koo, Kim, Kim (2026) | 5.3 | Okunmadı |
| Liang vd. (2024); Gray (2024); Geng & Trotta (2024) | 1.2 | Okunmadı |
| Tübingen PMC tam metin | 5.3 | Asıl kaynak bulunmadı → doğrulanamazsa çıkar |
| Er & Çoğalmış (2024); İZÜ tezi; MDPI *Appl. Sci.* 15(10):5541 | 1.3 | Künye var, okunmadı |
| Zemberek (Akın & Akın 2007); Cohen (1960); Wilson (1927); McNemar; Benjamini–Hochberg | 3.2, 3.4, 3.10 | Künye eklenecek |
| TÜBİTAK, 7100 s. K., YÖK 07.03.2019 | 5.6 | Künye `literatur.md`'de |
| arXiv:2602.03864 | 1.2 | Okunmadı |
