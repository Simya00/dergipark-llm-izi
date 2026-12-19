# Lee (2026) — özet (Claude, 2026-12-19; kaynak: PDF s. 1–24)

Bu dosya makale yazarken tek sayfalık başvuru içindir. Ayrıntı ve tablo
atıfları: `literatur.md` "Okuma kartı: Lee (2026) — TAM METİN, s. 1–24
(2026-12-19)". **Okunmadı:** s. 25–30 (kaynakça, ekler A–J).

## Künye ve statü
- Ahron Lee, *An LLM-Associated Register Shift in Korean Journal Abstracts: A
  Morphology-Aware Excess-Vocabulary Study of 398,296 Abstracts, 2018 to August
  2026, with an Article-Level Comparison of the English Abstracts of the Same
  Articles*. arXiv:2609.07447.
- Bağlı olduğu kurum PDF'te: **INTFRAME Research, Seoul**. Kurumun niteliği
  (şirket, bağımsız araştırma birimi vb.) **doğrulanmadı**; makaleden
  çıkarılamıyor.
- **Hakemsiz çalışma kâğıdı:** başlıkta "Working paper, version 8, 4 September
  2026", DOI 10.5281/zenodo.22303588. Yüklenen dosyanın adı "v1", belge
  başlığı "version 8" → **atıf yapılacak sürüm arXiv/Zenodo sayfasından
  teyit edilmeli.**
- §9 beyanı: metin ve kod bir yapay zekâ ajanıyla (Claude Code) yazılmış;
  yazar soruyu, yönlendirmeyi ve doğrulamayı yapmış, sayılar betikle metne
  işlenmiş. Bunu atıfta saklamak gerekmez, ama "hakemsiz" demek gerekir.

## Ne yapmış
- **Veri:** KCI (Kore Atıf Dizini) OAI-PMH, 398.296 Korece öz, 2.282 dergi,
  2018–Ağustos 2026; yıl başına en çok 40.000 öz. Dış karşılaştırma:
  Vietnamca (VJOL, 47.165 öz). Aynı makalelerin İngilizce özetleri (328.358).
- **Birim:** Kiwi ile kök + sözcük türü; Çince kökenli isim + yapma eki kökle
  birleşik; yan yana ikili kalıplar (bigram). Üslup/içerik ayrımı **elle
  değil**, sözcük türüyle (sade isim = içerik, gerisi = üslup).
- **Karşı-olgusal:** 2018–2022 en küçük kareler doğrusu, ileri uzatılıyor
  (Kobak'ın T−2 kuralı yerine; Kobak kuralı sağlamlık olarak §5.8'de).
- **Seçim/ölçüm ayrımı:** dergiler rastgele iki yarıya bölünüyor; kelime
  yarım A'da seçiliyor, B'de ölçülüyor.
- **Alt sınır:** (i) tek kelime (oran ≥ 1,5; en büyük tek fazlalık), (ii) küme
  (nadir lemmalar, taban payı %1–5, split-half). Dergi-kümeli bootstrap.
- **Plasebo:** ChatGPT öncesi hedef yıllarda aynı süreç; taban ufukla büyüyor.
- **Pozitif kontrol:** 2019 malzemesi, 5 model, 16 koşul (taslak, eşit
  uzunluk, düzenleme, yeniden yazma, çeviri); "yalnızca dilbilgisi düzeltme"
  koşulu yok.

## Ana bulgular (doğrulanmış sayılar)
| | 2023 | 2024 | 2025 | 2026 (Oca–Ağu) |
|---|---|---|---|---|
| Tek kelime alt sınırı (oran ≥ 1,5) | 0,1 | 3,5 | 10,5 | 16,1 |
| Küme alt sınırı (split-half) | işaretçi yok | 7,8 | 20,6 | 33,0 |
| Plasebo tabanı, tek kelime | 0,5 | 1,5 | 1,8 | 2,2 |
| Plasebo tabanı, küme | — | −0,8…1,8 | 0,6…2,2 | 2,1…2,9 |
| Aynı makalelerin İngilizce özeti, tek kelime | 3,3 | 13,2 | 23,1 | 34,3 |

- Korece: 2023'te hareket yok; artış 2024 ikinci yarısında başlıyor, 2025'te
  genlik iki katına çıkıyor, 2026 ikinci çeyrekte düzleşiyor. Plain fiiller
  (알아보다, 살펴보다, 도움이 되다) düşüyor.
- İngilizce özet bir yıl önde; Korece kayma, İngilizcesi işaretçisiz
  makalelerde de sürüyor ama daha düşük oranda (**çeviri yolu genel açıklama
  değil**).
- Karışım kestiricisi (Holzwarth vd.) aynı kurallarla: 2025 %41,9, 2026 %72,1;
  Lee bunu alt sınırın yerine koymuyor.
- Vietnamca: 2025'te işaret var, plasebo tabanını aşmıyor → "bulgu" değil.

## Lee'nin kendi uyarıları (bize de lazım)
- **"Taban, sınırladığı niceliği sıralamaz"** (§5.9): farklı derlemlerdeki
  alt sınırlar birbirinden büyük/küçük diye sıralanamaz; Kobak'ın %13,5'i de
  dahil.
- **A2 varsayımı:** fazlalık, modelin dokunmadığı yazımdan gelmiyor; modeli
  taklit eden insan ayırt edilemez (Yakura vd. 2024 ile ilgili, okunacak).
- **İşaretçi seçimi ön kayıtlı değil** (aynı derlemin önceki geçişi) → bizim
  ön kaydımız gerçek bir fark.
- Yalnızca özet; KCI akredite dergiler; tek biçimbilim çözümleyicisi.

## Bizim çalışmayla fark (katkı cümlesi için)
| | Lee | Bu çalışma |
|---|---|---|
| Dil / veri | Korece, KCI; Vietnamca ek | Türkçe, DergiPark (844.745 makale) |
| Birim | Kiwi kök + sözcük türü | Zemberek gövde (yapım ekleri dahil) |
| Üslup/içerik | sözcük türüyle | elle, kör, hoca etiketi esas |
| Karşı-olgusal | 2018–2022 doğrusal | Kobak T−2 / T−3 |
| Seçim–ölçüm | dergi yarıları | yıllar (A) + Kobak birebir (C) |
| Plasebo | 0,5–2,9 puan, ufukla | 2018–2022 komşu yıllar |
| Belirsizlik | dergi-kümeli bootstrap | **yok** (sınırlılık) |
| Ön kayıt | yok (kendisi söylüyor) | var (tarihli, git geçmişi) |
| Panel | ≥ 5 öz/dönem | ≥ 12 makale/yıl |
| Deney | 2019 malzeme, 5 model, 16 koşul | 2018–2021, 200 özet, 2 model, K1/K2/K3 |
| İngilizce özet | makale-düzeyi çiftleştirme | yıllık tablo; H-İng (1); iki dilli makale yok |

## Kıyas için not (karar bekliyor, `makale_iskelet.md` 5.3)
- Lee'nin kümesi **nadir** kelimeler (Q %15–39); bizim A'da q ≈ %85–92 →
  doğrudan kıyaslanamaz. Daha yakın aday: C (Kobak birebir).
- "Korece'den küçük ve daha geç" (§6.2.2) cümlesindeki "daha geç" iddiası Lee'nin
  zaman seyriyle desteklenmeyebilir (başlangıç yılı aynı görünüyor).
- Lee'nin tek kelime ölçüsü bizde hesaplanmadı (yeni analiz; kapsam donduruldu).

## Yapılacaklar
1. s. 25–30 (kaynakça, ekler) oku; no 23 Holzwarth ve no 24 Kiwi künyesini al.
2. Sürüm: arXiv/Zenodo sayfasından hangi sürüm olduğunu teyit et.
3. Kurum bilgisi (INTFRAME Research) istenirse web'de bak; kartta "doğrulanmadı".
4. Kıyas ölçüsü ve "daha geç" cümlesi için kullanıcı kararı.
