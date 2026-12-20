# Literatür

İlk tarama: 2026-10-24 (web araması; tam metinler henüz okunmadı).

## Doğrudan ilgili (aşırı kelime yöntemi)

| Çalışma | Ne yapmış | Bizimle ilişkisi |
|---|---|---|
| Kobak, González-Márquez, Horvát, Lause (2025), *Science Advances* 11(27): eadt3813; arXiv:2406.07016 | 15M+ PubMed özeti (2010–2024); 2024 özetlerinin en az %13,5'i LLM'li, bazı alt gruplarda %40 | Yöntemin kaynağı. Kod: [berenslab/llm-excess-vocab](https://github.com/berenslab/llm-excess-vocab) — parametreleri birebir karşılaştırmak için okunmalı |
| **Lee (2026), arXiv:2609.07447** — *An LLM-Associated Register Shift in Korean Journal Abstracts: A Morphology-Aware Excess-Vocabulary Study, 2018–2026* (hakemsiz ön baskı) | 398.296 KCI (Kore) özeti + 47.165 Vietnamca özet; **biçimbilime duyarlı** aşırı kelime; 2023'te değişim yok, 2024 sonunda başlıyor, 2025'te büyüyor, 2026 ortasında düzleşiyor; alt sınır ~%3,5 / %10,5 / %16,1 (2024–2026); konu kontrolleri etkiyi küçültüyor ama yok etmiyor; çeviri yolu açıklamıyor; **aynı makalelerin İngilizce özetlerinde etki ~1 yıl önce** | **En yakın çalışma.** Eklemeli dil + biçimbilim + iki dilli karşılaştırma + 2026'ya kadar zaman çizgisi → bizim "özgün" dediğimiz üç katkının üçü de Korece için yapılmış. Tam metin mutlaka okunmalı |
| Koo, Kim, Kim (2026), *Language and Information* | ~880 bin KCI beşeri/sosyal bilim özeti; 2024'ü 2021–2022'den tahmin; İngilizce özetlerde keskin artış, Korece özetlerde ılımlı | Korece için ikinci çalışma (veri 2024'te bitiyor) |
| arXiv:2602.03864 (2026) — inşaat ve çevre mühendisliği yazımı, 25 yıl | "enhance, offer, demonstrate" gibi kelimeler 2023'ten sonra eğilimden sapıyor; 2025'te %15,6–38,4 | Alan bazlı uygulama örneği |
| Tübingen grubu, PubMed Central tam metinleri (ikincil kaynaktan; doğrulanmadı) | Aralık 2025 tam metinlerinin %89'unda aşırı LLM kelimesi; İngilizce konuşmayan ülkelerde önce düşük, 2025'te yetişiyor | Doğrulanırsa "Türkiye gibi ülkeler" tartışması için önemli |

## Türkçe — dedektör yaklaşımı (bizden farklı)

- Er & Çoğalmış (2024), "Determining Whether a Turkish Text is Produced by
  Artificial Intelligence or Human", IEEE ICMI 2024 — DergiPark özetleri
  (ChatGPT öncesi insan metni) ile sınıflandırma.
- İZÜ tezi: "Yapay Zekâ ile Üretilmiş Türkçe Bir Metni Tespit Etmek" —
  DergiPark'tan 4 alanda 250'şer makale + ChatGPT-4 özetleri.
- MDPI *Applied Sciences* 15(10):5541 — Türkçe için LSTM dedektörü (%97 doğruluk).

Bunlar tek tek metni sınıflandırıyor (dedektör); hiçbiri DergiPark genelinde
yıllara göre yaygınlık ölçmüyor. Bizim yöntem dedektör gerektirmiyor ve
dağılım düzeyinde.

## Sonuç (ilk tarama)

- Türkçe özetlerde aşırı kelime yöntemiyle LLM yaygınlığını ölçen bir çalışma
  **bulunamadı** → "Türkçe için ilk" iddiası şimdilik geçerli.
- Ama "eklemeli dilde ilk" ve "iki dilli karşılaştırma ilk" iddiaları
  **geçersiz** (Lee 2026, Koo vd. 2026). Bunların üstüne katkı gerekiyor
  (bkz. `gunluk_ilerleme.md`, 2026-10-24).

## Okuma kartı: Kobak, González-Márquez, Horvát, Lause (2025) — TAM METİN (2026-12-04)

**Kaynak durumu:** arXiv:2406.07016v5 (03.07.2025, CC BY-SA 4.0), kullanıcının
yapıştırdığı makine çevirisi; kaynakça listesi yoktu. Çeviride hatalar var
("Hukuk Yüksek Lisansları (LLM)", "yüksek lisans tezleri (LLM)"); alıntı
yapılacak cümleler İngilizce özgün metinden alınmalı.

- **Soru:** LLM kullanımı bilimsel yazımda ne kadar yaygın, ve bu değişim
  önceki değişimlerle (ör. Covid) karşılaştırıldığında ne büyüklükte?
- **Veri:** PubMed 2025 başı anlık görüntüsü; 250–4.000 karakterlik
  eksiksiz İngilizce özetler; 2010–2024, 15,1 milyon öz.
- **Ön işleme:** 100'den fazla regex ile "kirletici" dizeler (telif,
  "how to cite", yazışma adresi…) silindi, 286.744 öz etkilendi; 3.514
  düzeltme/geri çekme bildirimi atıldı. Neden: bu dizeler belirli bir
  dergide belirli bir yıldan itibaren başlıyor ve aşırı kelime gibi görünüyor.
- **Kelime:** ikili (özette geçiyor mu); **en az 4 harfli**, yalnızca 26
  İngiliz harfi; çekimler ayrı kelime (delve / delves ayrı). Kök düzeyi
  yalnızca ek şekilde (WordNet lemmatizer).
- **Karşı-olgusal:** q = p(Y−2) + 2·max(p(Y−2) − p(Y−3), 0); 2023 bilerek
  kullanılmadı (LLM'den etkilenmiş olabilir). δ = p − q, r = p / q.
  Yalnızca hem Y hem Y−1'de p > 10⁻⁴ olan kelimeler. Yumuşatma (a+1)/(b+1).
- **Aşırı kelime kuralı:** δ > 0,01 veya sıklığa bağlı oran eşiği; eşikler
  "Covid öncesi yıllardaki kelimelerin çoğu altında kalacak şekilde"
  seçilmiş. 2013–2023 her yıl aynı analiz: 2013–2019'da δ > 0,01 olan hiç
  kelime yok; Covid yıllarında 2021'de 190 aşırı kelime; 2024'te 454.
- **Etiketleme:** 900 aşırı kelime alfabetik sırada, hangi yılda aşırı
  olduğu BİLİNMEDEN içerik/üslup ve sözcük türü olarak elle etiketlendi;
  şüphede yazarlar tartıştı; belirsiz olanlar etiketlenmedi. İçerik %51,3,
  üslup %45,2. 2024'teki 379 üslup kelimesinin %66'sı fiil, %14'ü sıfat;
  içerik kelimelerinin %79'u isim.
- **Alt sınır:** Δ_G = P_G − Q_G (en az bir işaretçi içeren öz oranı;
  bağımsızlık varsayımı yok). İKİ ayrı küme:
  - *Nadir küme:* 2024'ün üslup kelimeleri, 2024 sıklığı p < T olanlar;
    T taranıyor, en büyük Δ T = 0,02'de: 291 kelime, Δ_nadir = 0,136.
  - *Yaygın küme:* yüksek δ'lı üslup kelimelerinden Δ'yı en büyütecek
    şekilde ELLE ayarlanmış 10 kelime (across, additionally,
    comprehensive, crucial, enhancing, exhibited, insights, notably,
    particularly, within): Δ_yaygın = 0,134.
  - Nihai: iki kümenin ortalaması, Δ = 0,135 → "en az %13,5".
  - Karşılaştırma ölçeği: 2021'de covid, pandemic, coronavirus, sars
    kümesi Δ = 0,069 → LLM etkisi Covid'in en az iki katı.
- **Alt gruplar:** aynı iki küme bütün alt gruplarda (adil karşılaştırma
  için); alt grup yalnızca 2018–2023'ün her yılında ≥ 300 makalesi varsa.
  Hesaplamalı alanlar ≈ 0,20; İngiltere, Avustralya ≈ 0,05; Çin, Güney
  Kore, Tayvan ≈ 0,20; Sensors 0,25, Cureus 0,20, MDPI 0,21, Frontiers
  0,20; Nature/Science/Cell 0,07; Güney Kore + Sensors 0,34; Çin +
  hesaplamalı 0,41.
- **Sınırlılıklar (yazarların):** tek tek özeti belirleyemez; anadili
  İngilizce olanlar işaretçi kelimeleri silebilir (tespit edilemez kullanım);
  yayın süresi farkı alanlar arası farkı etkileyebilir; insanların LLM
  kelimelerini kendi yazılarına alması (Yakura vd. 2024) ile doğrudan LLM
  kullanımı ayrılamaz; modeller ayrılamaz.
- **Bizim uygulamamızla farkları (Claude değerlendirmesi, karar değil):**
  1. Bizim "C (Kobak ile birebir)" hesabımız yalnızca **nadir kümeyi**
     (eşik taraması, en büyük Δ) uyguluyor; Kobak'ın elle ayarlanan yaygın
     kümesi ve iki kümenin ortalaması yok. C şu haliyle "birebir" değil.
  2. Kobak en az **4 harfli** kelimeleri alıyor; biz en az 2 harf. Bu kural
     Türkçede "de, da, en, ve, bir" gibi kelimeleri dışarıda bırakırdı
     (bizdeki de/da/en tartışmasıyla ilgili).
  3. Kobak'ın kirletici dize temizliği ve Lee'nin yapılandırılmış öz başlığı
     temizliği bizde yok; 2018 aşırı kelimelerindeki "yöntem, amaç, bulgu"
     bununla ilgili olabilir.
  4. Kobak'ın etiketlemesi yıl bilgisi olmadan, alfabetik sırada; bizim
     ilk işaretleme de yıl bilgisi olmadan yapıldı mı, kontrol edilmeli.
     Şüphede yazarların tartışması, bizim hocayla ortak karar yolumuza
     dayanak olabilir.
  5. Kobak'ta plasebo olarak Δ hesabı yok; yerine bütün yıllarda aşırı
     kelime sayısı karşılaştırması var. Bizim plasebomuz bunun ötesinde.
  6. Covid karşılaştırması bizde de kolayca yapılabilir: 2021'de "covid,
     pandemi, koronavirüs" kümesinin Δ'sı; 2023 için "deprem".
- **Kaynakçasından alınanlar:** `literatur_listesi.md` no 25–36 (Matsui
  2024 de kaynakçada geçiyor → no 22).

## Okuma kartı: Lee (2026) — İKİNCİL ÖZETTEN (2026-12-04)

**Kaynak durumu:** Bu kart tam metinden DEĞİL, kullanıcının yapıştırdığı
birinci ağızdan yazılmış bir özetten ("bu tezde ben…") hazırlandı. Özet
(kullanıcının açıklaması, 2026-12-04: PDF bir yapay zekâya çevirtilip "tez
sunuyormuş gibi özetle" komutuyla özetletildi) bir yapay zekâ tarafından üretildi (metinde "sizin Türkçe
için LexiTR veya Zemberek ile yapacağınız" gibi bize hitap eden cümle var).
Sayılar ve ayrıntılar tam metin okunana kadar **doğrulanmamış** sayılır;
makalede bu karttan alıntı yapılmaz.

- **Soru:** Kobak vd.'nin aşırı kelime yöntemi eklemeli bir dile (Korece)
  nasıl uyarlanır; Korece özetlerde LLM izi ne zaman, ne kadar?
- **Veri:** KCI (OAI-PMH), 2018–Ağustos 2026, 2.282 dergi, 398.296 Korece
  öz; aynı makalelerin 328.358 İngilizce özeti; Vietnamca dış karşılaştırma
  (VJOL, 2019–2025, 47.165 öz). Dergi paneli: 2018–2022 ve 2023–2026'da
  düzenli yayın yapan 1.853 dergi; her yıl en fazla 40.000 öz.
- **Pozitif kontrol (bizim deneyin karşılığı):** 2019 özetleri; 5 model
  (gpt-4o-mini, gpt-5.6-luna, gpt-5.6-terra, Claude Sonnet 5, EXAONE 3.5
  7.8B), 16 koşul (sıfırdan yazma, eşit uzunlukta yazma, cilalama, yeniden
  yazma, çeviri); 1.437 Korece + 514 İngilizce üretilmiş öz.
- **Birim:** Kiwi ile kök + sözcük türü; isimden fiil/sıfat yapan yapım
  ekleri kökle kaynaştırılıyor ("yapı" ≠ "yapısal"); ikili kalıplar (bigram).
- **Üslup/içerik ayrımı:** ELLE DEĞİL, sözcük türüne göre: sade isimler
  içerik; fiil, sıfat, zarf, türemiş yapılar ve bigramlar üslup.
- **Temizlik:** yapılandırılmış öz başlıkları ("Amaç: Yöntem: …") regex ile
  analizden önce siliniyor.
- **Karşı-olgusal:** 2018–2022 doğrusal eğilimi 2023–2026'ya uzatılıyor
  (Kobak'ın iki yıllık eğiliminden farklı; ayrıntı tam metinde kontrol).
- **Seçim/ölçüm ayrımı:** dergiler rastgele iki yarıya bölünüyor; kelimeler
  A yarısında seçilip B yarısında ölçülüyor (split-half). Plasebo: hedef yıl
  2022 → gürültü tabanı %0,7–2,9.
- **Bulgular:** Korece özetlerde 2023'te değişim yok; artış 2024'ün ikinci
  yarısında başlıyor, 2025'te hızlanıyor, 2026 ortasında ~4 katta
  dengeleniyor. Aynı makalelerin İngilizce özetlerinde artış 2023'te.
  Alt sınır: tek kelime 2024 %3,5 / 2025 %10,5 / 2026 %16,1; 47 kelimelik
  set (split-half) %7,8 / %20,6 / %33,0. Karışım modeli (Holzwarth vd.)
  tahmini 2025 %41,9, 2026 %72,1. Sade fiiller düşüyor (yerine geçme;
  belge düzeyinde birlikte geçme testi z = −12,5). Model nesline göre
  kelime değişimi: 2024'te "katkıda bulunmak, vurgulamak, keşfetmek",
  2026'da "işaret etmek, aydınlatmak"; pozitif kontrolde eski modeller eski
  kelimeleri, yeni modeller yeni kelimeleri üretiyor. Çeviri izi (edilgen
  yapılar) artmıyor; İngilizce özetinde LLM kelimesi olmayan makalelerin
  Korece özetinde de kayma var → çeviri yolu açıklamıyor. Yalnızca
  "dilbilgisi cilası" bu kaymayı üretmiyor; sıfırdan yazma ya da yeniden
  yazma gerekiyor.
- **Bizimle ilişkisi (Claude değerlendirmesi):** Çalışmamızın neredeyse
  bütün bileşenleri Korece için yapılmış: eklemeli dil, kök düzeyi, iki
  dilli karşılaştırma, dergi paneli, plasebo, çok modelli pozitif kontrol,
  çeviri testi. Özgünlük Türkçe verisine, DergiPark'a özgü veri sorunlarının
  çözümüne, ön kayda ve Türkçe–Korece karşılaştırmasına dayanmalı.
  Yöntemimize etkisi olabilecek noktalar günlükte (2026-12-04) listelendi;
  hiçbiri karar değil.
- **Tam metinde kontrol edilecek:** karşı-olgusal formülü; split-half'in
  ayrıntısı (yıl başına mı?); "47 kelime" nasıl seçildi; plasebo nasıl
  kuruldu; sözcük türü kuralının elle kontrolü yapıldı mı; Holzwarth vd.
  karışım modelinin varsayımları; sınırlılıklar.

## Okuma kartı: Lee (2026) — TAM METİN §3–5.2 (2026-12-07)

Kaynak: kullanıcının yapıştırdığı İngilizce özgün metin (§3.1–§5.2 başı).
Bu bölümler için önceki "ikincil özet" kartının yerine geçer.

- **Veri (§3.1):** KCI OAI-PMH, Hangul içeren ≥80 karakter öz; 398.296
  kayıt, 2.282 dergi, 2018–Ağustos 2026; yıl başına üst sınır (40.000),
  ham sayılar yıllar arasında karşılaştırılmıyor. Aynı metne sahip 102 kayıt
  bırakılmış. Yanlılıklar açıkça yazılmış: akredite dergiler; öz, makalenin
  en cilalı kısmı → özdeki yaygınlık tam metindeki yaygınlık değil.
- **İngilizce:** küçük harfli kelime biçimleri, **≥3 harf**, kök bulma yok
  (bizim 2026-12-04 ≥3 tartışmasına dayanak: Kobak ≥4, Lee İngilizcede ≥3).
- **Pozitif kontrol (§3.3), 16 koşul, hep 2019 malzemesi:**
  - Taslak: 3 OpenAI modeli, 100 başlıktan, 300–400 karakter.
  - Eşit uzunluk: başlıktan 600–700 karakter (başka başlık örneği → uzunluk
    etkisi örnek farkından tam ayrılmıyor; yazarlar kendisi söylüyor).
  - Düzenleme (editing): gerçek 2019 özetini "içeriği değiştirmeden cilala"
    (polish without changing the content); çiftli.
  - Yeniden yazma: özgün öz "kaba taslak (초고)" diye verilip "gönderim
    standardına göre yeniden yaz; içerik ve bulgular kalsın, cümle yapısı
    ve ifadeler serbest". Yazarlara göre gerçek kullanıma en yakın koşul.
  - Çeviri: makalenin İngilizce özeti → "gönderim standardında Korece öz"
    (yalın çeviri DEĞİL; çeviri + cilalama).
  - Claude Sonnet 5: Claude Code CLI, araçsız, tek satırlık nötr sistem
    komutu, varsayılan örnekleme, düşünme kapalı; cilalanmış öz uzunluğu
    643 / özgün 630 karakter.
  - Yalnızca yazım/dil bilgisi düzeltme koşulu YOK.
  - Komut metinlerinin kendisi bu bölümde yok (ekte olabilir).
- **Birim (§4.1):** Kiwi; kök+etiket; Çince kökenli isim + yapma eki
  (하다) ve 적/화/성 ekleri kökle birleşik (Ek E'de kapalı hali); cümlecik
  içi bitişik ikililer. Üslup = sade cins isim dışındaki her şey; kaba
  olduğunu kendileri söylüyor.
- **Öz başlıkları (§4.2):** "목적: 방법: …" düzenli ifadeyle siliniyor;
  iki nokta olmadan yazılanlar kaçıyor ("목적 본 연구는") → elle hariç.
- **Panel (§4.3):** taban ve hedef döneminde ≥5 öz (gevşek); katı panel
  aynı sıralamayı vermiş.
- **Karşı-olgusal (§4.4):** 2018–2022 en küçük kareler doğrusu, sıfırda
  kesiliyor; oran paydasında taban (½ ortalama, 1/N). Kobak kuralı ve
  eğilimsiz model §5.8'de.
- **Belirsizlik (§4.5):** dergi kümeli bootstrap (dergiler yeniden
  örnekleniyor). İşaretçiler "aynı derlemin önceki bir geçişinde
  sabitlendi; bu ön kayıttan zayıftır" (yazarların kendi ifadesi → bizim
  ön kaydımız gerçek bir üstünlük).
- **Alt sınır (§4.7):** tek kelime en büyük δ (yıllar arası
  karşılaştırmada yalnızca r ≥ 1,5; sınırsız hali de veriliyor) ve
  split-half küme sınırı. "En büyük değer sıfır hipotezinde yukarı
  yanlıdır" → plasebo düzeyinin üstü anlamlı sayılıyor.
  **Tanımlama varsayımları:** A1 karşı-olgusal eğilim; A2 atfetme (fazlalık
  modelin dokunmadığı yazımdan gelmiyor; model üslubunu okuyup taklit
  eden insanı ayıramayız); A3 bir öz en fazla bir kez (tanım gereği). Bu
  yüzden "koşullu alt sınır" diyorlar.
  **Senaryo:** P = πs + (1−π)q → π = (P−Q)/(s−Q); s pozitif kontrolden
  koşul koşul ölçülüyor; yaygınlık TAHMİNİ olarak değil, komut ve modele
  bağlı senaryolar olarak sunuluyor.
- **Negatif kontrol (§5.1):** hedef 2022, taban 2018–2021: en büyük üslup
  fazlalığı 0,7 puan (oran 1,01); üç plasebo yılında en çok 1,4 puan.
- **Zaman seyri (§5.2):** 2023'te hareket yok (en büyük 1,0 puan, plasebo
  aralığında); 2024 ılımlı; 2025'te genlik ikiye katlanıyor; 2026'da ikinci
  grup zirvede, ilk grup (기여하다, 강조하다, 탐구하다) geri çekiliyor.
- **İkincil özetle karşılaştırma (yapay zekâ özetinin hataları):**
  - Özet "Holzwarth vd. karışım modeli tahmini %41,9 / %72,1" diyordu;
    metin bunu açıkça tahmin değil "senaryo" diye sunuyor ve bu bölümde
    Holzwarth'ı anmıyor (§5.10 okununca kesinleşecek).
  - Özet "yalnızca dil bilgisi cilası kaymayı üretmiyor" diyordu; Lee'de
    yalın dil bilgisi düzeltme koşulu yok, "editing" = içeriği değiştirmeden
    cilalama. Sonuç §5.6/§5.10'da kontrol edilecek.
  - Plasebo "%0,7–2,9": 0,7 ve ≤1,4 (1,5) doğrulandı; 2,9 §5.8'de
    (uzun ufuk) kontrol edilecek.

## Okuma kartı: Lee (2026) — TAM METİN, s. 1–24 (2026-12-19)

Kaynak: kullanıcının yüklediği PDF; başlıkta "Working paper, version 8,
4 September 2026", DOI 10.5281/zenodo.22303588, **hakemsiz**. Yazar Ahron Lee,
bağlı kurum **INTFRAME Research, Seoul** (kurumun niteliği — şirket vb. —
**doğrulanmadı**). Dosya adı "v1", belge başlığı "version 8" → atıf sürümü
arXiv/Zenodo'dan teyit edilecek. Özet: `lee_ozeti.md`. Okunan: s. 1–24
(özet–§9). **Okunmadı:** s. 25–30 (kaynakça, ekler A–J). Önceki iki kartın
yerine geçer; ikincil özetin alt sınır sayıları **doğrulandı** (özet + Tablo 9).
Sayfa/tablo atıfları PDF'e göre.

**Alt sınır, Korece (Tablo 9, Tablo 10, özet; yüzde puan):**

| Yıl (ufuk h) | Tek kelime, oran ≥ 1,5 | Küme (split-half) | Plasebo tabanı (tek kelime ≥1,5 / küme) |
|---|---|---|---|
| 2023 (h=1) | 0,1 | işaretçi yok | 0,5 / — |
| 2024 (h=2) | 3,5 [2,9–4,3] (기여하다) | 7,8 [6,7–9,0] (6 lemma) | 1,5 / −0,8…1,8 |
| 2025 (h=3) | 10,5 (특히); bootstrap 11,0 [9,4–12,5] | 20,6 [18,5–22,8] (38 lemma) | 1,8 / 0,6…2,2 |
| 2026 Oca–Ağu (h=4) | 16,1 (시사하다); bootstrap 15,9 [14,7–17,1] | 33,0 [30,8–35,4] (47 lemma) | 2,2 / 2,1…2,9 |

- **Plasebo tabanı ufukla büyüyor** (karşı-olgusal eğilimi ne kadar ileri uzatırsa o kadar): bu yüzden her yılın tabanı ayrı verilmiş.
- **Küme nasıl kuruluyor (§5.9, Tablo 11–12):** dergilerin yarısında (A) seçim, öbür yarısında (B) ölçüm; aday = oran ≥ 1,5, fazlalık ≥ 1 puan ve **taban dönemi payı çok düşük** (eşik A yarısında seçiliyor: 2024 < %5, 2025 < %2, 2026 < %1). Yani küme **nadir** lemmalardan oluşuyor; ölçülen Q (beklenen oran): 2024 %15,4, 2025 %39,1, 2026 %27,0.
- **Karşı-olgusal (§4.4):** 2018–2022 en küçük kareler doğrusu, ileriye uzatılıyor. Kobak kuralı ve eğilimsiz model §5.8'de aynı plasebo ızgarasında denenmiş (Tablo 10 sütunları; değerler tabloda, ufuk uzadıkça büyüyor).
- **Kobak %13,5'iyle ilgili Lee'nin kendi uyarısı (§5.9):** %13,5 de küme türü bir istatistik, ama başka derlemde, başka taban döneminde ve **seçim ölçümle aynı veride**; "iki taban da bir sınırdır ve sınırlar sınırladıkları nicelikleri sıralamaz"; karşılaştırmanın desteklediği tek şey, Korece 2026 tabanının İngilizce 2024 tabanının çok üstünde olması.
- **İngilizce özetler (§5.12):** aynı makalelerin İngilizce özetlerinde tek kelime sınırı 2024'te 13,2, 2025'te 23,1, 2026'da 34,3 puan (plasebo 1,1–1,6); 2023'te bile 3,3 (Korece'de 0). İngilizce taraf bir yıl önde. Çiftleştirme: Korece kayma, İngilizcesinde işaretçi olmayan makalelerde de sürüyor ama oran düşük (Korece oranın %30–66'sı).
- **Atıf varsayımları (§4.7, §6.3):** A1 karşı-olgusal eğilim, A2 fazlalık modelin dokunmadığı yazımdan gelmiyor (modeli taklit eden insan ayrılamaz), A3 bir öz bir kez. Sınır "koşullu alt sınır"; yaygınlık tahmini DEĞİL, senaryo.
- **Senaryo (§5.10, Tablo 13):** s duyarlılık; ima edilen pay π = (P−Q)/(s−Q): 2026 için komuta göre %58'den >%100'e; "dil cilası" tek başına kaymayı üretmiyor.
- **Karışım kestiricisi (§5.15; Holzwarth, González-Márquez, Kobak [2]):** aynı kurallarla 2025 %41,9, 2026 %72,1 (eşik ölçüm yarısında seçilirse %48,6 / %81,1); Lee bunu kendi alt sınırından ayrı, "kendi varsayımı altında ne kadar üstte" diye gösteriyor (§6.3); alt sınırın yerine koymuyor.
- **Çeviri yolu (§5.14):** çeviri izleri (에 의해, 것이다 …) artmıyor, azalıyor; çeviri yolu genel açıklama değil.
- **Üslup/içerik (§5.13):** üç dil modeli üslup/konu etiketlemiş, Fleiss κ = 0,24; "hepsi üslup dedi" alt kümesinde sınır 14,7 puan (33,0'dan); başlığı eşleştirilmiş özetlerle fark 34,1 (eşleşmeyen 34,0) → konu açıklamıyor.
- **Vietnamca (§5.7):** 2025'te kayıt var ama plasebo tabanını aşmıyor; "bulgu" değil, zayıf işaret.
- **Sınırlılıklar (§7):** yalnız özet; KCI akredite dergiler; tek biçimbilim çözümleyicisi; **işaretçi seçimi ön kayıtlı DEĞİL** (aynı derlemin önceki geçişi; kendisi "ön kayıttan zayıf" diyor).
- **Beyan (§9):** makale, Claude Code ajanıyla yazılmış (İngilizce metin ve kod ajanın, yazar Korece yönlendirme ve doğrulama yapmış; sayılar betikle metne işleniyor). Bu bir ön baskı; atıf yaparken "hakemsiz çalışma" denmeli.

**Bizim için çıkanlar (Claude değerlendirmesi, karar değil):**
1. Korece rakamları ("tek kelime %10,5 / küme %20,6, 2025") doğru; ama **A'mız Lee'nin kümesiyle aynı şey değil**: Lee'nin kümesi nadir kelimeler (taban payı %1–5), Q %15–39; bizim A'da taban sınırı %10 ve Q ≈ %85–92 → tavan 8–15 puan. Kıyas, Lee'nin kendi "tavan"/"sıralamaz" uyarısı altında yapılmalı.
2. **Daha benzer ölçüt:** bizim C (Kobak birebir) 2025'te +15,5 ↔ Lee küme 20,6; C 2024 +11,8 ↔ Lee 7,8. C iyimser (seçim=ölçüm), plasebosu +7,3; Lee'nin kümesi plaseboda 0,6–2,2.
3. **12-16'da önceden yazılan cümle ("Korece'den küçük ve daha geç")** iki ayrı iddia taşıyor; "daha geç" dayanaksız olabilir: Lee'de 2023 hareketsiz, başlangıç 2024 sonu; bizde A 2024 plaseboyu dar farkla geçiyor (+1,7 / +1,2; panelde +2,3 / +0,4), yani başlangıç yılı aynı görünüyor. Bizde 2023 için A hesaplanmadı.
4. İngilizce özetlerde Lee'nin bulgusu (daha erken, daha büyük) H-İng (1) ile aynı yönde; bizim ilk okumamız (δ>0,01 sayıları) "daha büyük" kısmını desteklemiyordu → farklı ölçü; ayrı raporlanacak.

## Okunacaklar

- [ ] Lee (2026) tam metin — birimler (biçimbirim mi, kök mü, ek mi, n-gram mı?),
      işaretçi seçimi, sağlamlık testleri, sınırlılıklar.
- [ ] Koo, Kim, Kim (2026).
- [x] Kobak vd. kodu okundu (2026-11-11, `berenslab/llm-excess-vocab`,
  `scripts/preprocess_and_count_utils.py` ve `01-process-baseline.ipynb`):
  - Özet uzunluğu filtresi: 250–4000 karakter arası özetler.
  - Kelime: sklearn `CountVectorizer(binary=True)`, yalnızca İngiliz alfabesi
    harfleri (`allowedWords`).
  - Sıklık yumuşatılmış: `(sayı + 1) / (toplam + 1)`; kelime hedef yılda VE
    bir önceki yılda sıklık ≥ 10⁻⁴ ise hesaba girer.
  - Karşı-olgusal: `p(T−2) + max((p(T−2) − p(T−3)) · 2, 0)` (bizimkiyle aynı).
  - **Aşırı kelime kuralı:** `δ > 0,01` VEYA
    `log10(r) > log10(2) − (log10(p) + 4) · log10(2)/4` (p = hedef yıl
    sıklığı). Yani eşik sıklığa göre değişir: p = 10⁻⁴ → r > 2;
    p = 10⁻³ → r > 1,68; p = 10⁻² → r > 1,41; p = 1 → r > 1.
  - 2013–2024 her yıl için uygulanmış → 900 farklı aşırı kelime, elle
    işaretlenmiş (`results/excess_words.csv`): içerik 462, üslup 407
    (üslup: 268 fiil, 53 sıfat, 43 isim, 23 zarf), karışık 27, diğer 4.
  - Lemmatize edilmiş sürüm de var (`excess-per-year-lemmatized`).
- [ ] Tübingen tam metin çalışması (asıl kaynak).
- [ ] Liang vd. (2024) dağılımsal tahmin; Gray (2024); Geng & Trotta (2024).

## Dil temizliği yöntemi için (tarama: 2026-10-31; arxiv.org erişimi kapalıydı, tam metinler okunmadı)

Aynı problemi (TR + EN öz aynı alanda yapışık) çözen çalışma bulunamadı.
Yöntemin parçaları için dayanak olabilecekler:

| Çalışma | Ne yapmış | Bizimle ilişkisi |
|---|---|---|
| Símonarson & Snæbjarnarson (2021), *Icelandic Parallel Abstracts Corpus*, arXiv:2108.05289 | Tezlerden İzlandaca–İngilizce özet çiftleri; özet sınırını bölüm başlıklarının eş anlamlıları ve uzunluk sınırlarıyla bulmuşlar; 7.845 çift | Başlık kelimesine göre bölme. İkincil kaynağa göre 100 çiftte elle %71 doğru (doğrulanmadı) |
| Dil bölütleme (language segmentation): SIGUL 2022 Korsikaca makalesi; CoSwID (HAL 03722821); US patent 9400787 | Belgeyi tek dilli parçalara ayırma; cümle puanları + dil değiştirme cezası, Viterbi | "Tek geçiş noktası" fikrinin literatürdeki adı |
| SciPar (LREC 2022); TURNA (ACL Findings 2024); "Sorting the Babble in Babel" (OpenAlex, arXiv:2502.03627) | Dil etiketine güvenmeyip fastText / langid ile yeniden kontrol; TURNA Türkçe akademik metni satır satır langid ile | Hakem "neden standart araç değil" diye sorabilir; fastText çapraz kontrolü bir seçenek |
| Rose, Herrmann, Erhardt (2025), *Cleaning English Abstracts of Scientific Publications*, arXiv:2512.24459 | Özetlerden başlık/telif vb. fazlalıkları silen spaCy modeli; 9.000 elle etiketli Scopus özeti; %98 doğru temizlik, %0 fazla silme; model Hugging Face'te | Elle doğrulama tasarımına benzer; yalnızca İngilizce |

Sonuç (2026-11-01): iki dilli alanlar analiz dışı bırakıldı (`yontem.md`
§4.4); bu kaynaklar yöntem bölümünde "denenen yaklaşımlar" için.

## Bağlam verisi: Türkiye'nin yayın sayısı (eklendi 2026-11-12)

- **TÜBİTAK, "Türkiye Kaynaklı Bilimsel Yayın Sayısı"** (PDF:
  https://tubitak.gov.tr/sites/default/files/2026-05/60_TR_bilimsel_yayin.pdf;
  kaynak: WoS-InCites, Mayıs 2026 itibarıyla güncel; belge türü: makale,
  derleme). Tam künye (hazırlayan birim, başlık) PDF'ten kontrol edilecek;
  sayılar kullanıcının paylaştığı grafikten.
- 2021: 49.677 · 2022: 49.091 · 2023: 49.303 · 2024: 52.611 (+%7) ·
  **2025: 65.693 (+%25)**.
- **Kullanım kararı (kullanıcı):** duruma göre, yalnızca bağlam olarak.
  "Yapay zekâ yayın üretimini hızlandırdı" denmeyecek; sansasyon yok. Olası
  başka nedenler (teşvik/doçentlik kuralları, WoS kapsamının genişlemesi,
  pandemi sonrası birikim) birlikte anılmalı. WoS ≠ DergiPark dergi kümesi.
- Kendi verimizde: DergiPark TR özet 2022: 46.568 → 2025: 54.181 (+%16).

## Mevzuat bağlamı (eklendi 2026-11-12)

- **7100 sayılı Kanun**, "Yükseköğretim Kanunu ile Bazı Kanun ve Kanun
  Hükmünde Kararnamelerde Değişiklik Yapılması Hakkında Kanun", kabul
  22.02.2018, **Resmî Gazete 6 Mart 2018, Sayı 30352** (yayımı tarihinde
  yürürlükte, md. 35). Kullanıcının yüklediği PDF'ten okundu.
  - md. 3 (2547 s.K. 11/b-6): doçentlik unvanı Üniversitelerarası Kurulca,
    jürilerin adayın yayın ve çalışmalarını değerlendirmesiyle verilir.
  - md. 5 (2547 s.K. 24): başvuru yılda iki kez; şart "yeterli sayı ve
    nitelikte özgün bilimsel yayın"; esaslar YÖK yönetmeliğiyle (ç bendi).
  - md. 1, 11 vd.: "yardımcı doçent" → "doktor öğretim üyesi".
  - TR Dizin / ulusal dergi şartı bu kanunda YOK → Doçentlik Yönetmeliği
    (2018) ve ÜAK doçentlik başvuru şartlarına bakılacak.
  - Kullanım: yalnızca bağlam ("2018'de doçentlik yayın değerlendirmesine
    bağlandı; aynı dönemde DergiPark'ta dergi sayısı hızla arttı, en çok
    yeni dergi 2018'de: 288"). Neden-sonuç iddiası yok.
- Not: kullanıcının paylaştığı kaynaksız bir metin (muhtemelen başka bir
  yapay zekâdan) 2019 için dört neden öne sürüyordu (doçentlik/teşvik,
  DergiPark altyapı/PDF, TR Dizin şartları, genişletilmiş özet). Yalnızca
  doçentlik değişikliği belgelendi; PDF/tam metin iddiası bizim analizle
  ilgisiz (yalnızca özet), özet uzunluğunda 2019 sıçraması yok. Test
  edilebilir fikirler: özel/ek sayı oranı (2019), "etik kurul" (2020+).
- **YÖK Genel Kurulu kararı, 07.03.2019 (yağmacı/şaibeli dergiler)** —
  kaynak: ÜAK Genel Sekreterlik yazısı, 23.09.2020, sayı
  23932784-204.01.01-E.8912, konu "Yağmacı/Şaibeli Dergiler hk."
  (kullanıcının paylaştığı metin, 2026-11-13; karar duyurusu:
  uak.gov.tr/duyuru/2019E_Duyuru_YÖK Kararı_140319.pdf, ağ engeli nedeniyle
  tarafımızdan açılmadı). İçerik: 07.03.2019 sonrası yayımlanan ve "kabulden
  sonra yayın için ücret isteyen" dergilerdeki makaleler doçentlik
  beyannamesinde kullanılamaz; başvuruda ücret alan, açık erişim ücreti
  isteyen abonelik dergileri ve ücretsiz dergiler kullanılabilir.
  - Olası ilişki (Claude değerlendirmesi): ücretsiz yerli dergilere (DergiPark)
    yönelmeyi artırmış olabilir → yazar/alan karışımı değişir. Zayıf yanları:
    karar Mart 2019, hakem süreci nedeniyle etki daha çok 2019 sonu–2020'de
    beklenir; ama 2020 hedef yılı (taban 2018) düşük (12/22/36). Kalıcı bir
    karışım değişimi 2020'de de aşırı kelime üretirdi. Uzun panel (sabit
    dergiler) de 2019'da yüksek. Kullanım: yalnızca bağlam; neden-sonuç yok.

## Okuma kartı: Yakura vd. (arXiv:2409.01754) — arXiv özeti + KULLANICININ OKUMA ÖZETİ (2026-12-20)

**Okuma durumu:** Makaleyi kullanıcı okudu; kart, kullanıcının yapıştırdığı
arXiv özeti ve kendi Türkçe özetine dayanır (Claude tam metni görmedi). "özet"
etiketli satırlar arXiv özetinden, "kullanıcı özeti" etiketli olanlar yalnızca
kullanıcının özetinden; sayılar makaleye girerken kullanıcı kendi okumasıyla
teyit eder.

- **Künye:** Yakura, Lopez-Lopez, Brinkmann, de la Serna, Kirfel, Gupta,
  Soraperra, Eisenmann, Wulff, Rahwan. "Empirical evidence of Large Language
  Model's influence on human spoken communication". arXiv:2409.01754 [cs.CY].
  Sürümler: v1 3 Eylül 2024, v2 30 Haziran 2025, v3 8 Temmuz 2025, **v4 16
  Temmuz 2026**. Hakemli yayın bilgisi yapıştırılan metinde YOK; statü
  teyit edilmeli. **Atıf yılı sorunu:** listede "2024" yazıyor (v1); yapıştırılan
  Türkçe özet "2026" diyor (v4). Hangi sürüme atıf yapılacağı ve içeriğin
  v1'den ne kadar değiştiği (v1 ile v4 arasında dosya 2,3 → 11,5 MB, içerik
  büyük olasılıkla genişledi) kontrol edilmeli; makalede sürüm ve tarih belirtilir.
- **Ana iddia (özet):** ChatGPT'nin tercih ettiği kelimeler (delve, showcase,
  boast, intricacies, meticulous) spontane insan konuşmasında ani arttı.
  824.634 podcast bölümü (737.083 saat), yazılı metne yakın olanlar elenerek;
  sentetik kontrol analizi artışı ChatGPT'nin çıkışına bağlıyor.
- **Deney (özet):** ön kayıtlı, N = 496; kısa sohbet botu etkileşimi sonrası
  katılımcılar botun kelimelerini benimsedi; dikkat dağıtıcı görevden sonra da
  sürdü; zorunlu seçimde de görüldü.
- **Sonuç (özet):** insanlar LLM'in sözcük seçimlerini içselleştiriyor; "dil
  homojenleşmesi" ve az sayıda sağlayıcının örtük kültürel etkisi kaygısı.
- **Kullanıcı özetinde olup arXiv özetinde olmayanlar:** kelime
  puanlaması için çeşitli insan metinlerinin (bilimsel özet, e-posta,
  kompozisyon, Wikipedia, podcast) GPT'ye yeniden yazdırılması ve log-odds
  oranı; 360.445 akademik YouTube konuşmasında doğrulama; "delve" gibi
  kelimelerin sonradan başlangıç düzeyinin altına düşmesi; zorunlu seçimde %63;
  katılımcıların %97'sinin yönlendirmeyi fark etmemesi; "yapay zekâ bizi
  etkiliyor mu değil, hangi kanallarla…" cümlesi.

**Bizim çalışma için (Claude değerlendirmesi, karar değil):**
1. **Asıl önemi sınırlılıkta:** Kobak vd. de bunu sınırlılık olarak anıyor.
   Aşırı kelime yöntemi "LLM kullanan yazar"ı değil, "LLM'in kelimelerini
   kendi diline almış yazar"ı da yakalar; bu ikisi ayrılamaz. Bizim "alt sınır
   LLM izi" ifademiz zaten "LLM ile ilişkili iz" diyor (§6.2.2); Yakura bu
   seçimi destekleyen bir kaynaktır (Sınırlılıklar 6.x, Tartışma).
2. **Etki yönü:** özet yalnızca "İngilizce konuşma" için; Türkçede benzer bir
   bulgu yok. "Aynı mekanizma Türkçede de var" demeyiz.
3. **Yöntem benzerliği sınırlı:** Yakura'nın kelime listesi LLM'e yeniden
   yazdırarak ve log-odds ile çıkıyor (ikincil özete göre); bizim deneyimizin
   K1/K2'sine benzer ama amaç farklı (onlar insana etkiyi, biz yazılı özetteki
   izi ölçüyor). Gerekirse 3.9 (deney) bölümünde "aday kelime çıkarma
   yöntemlerinden biri" olarak anılabilir; bunun için tam metin gerekir.
4. **Kullanılacak cümle (taslak, tam metinle teyit sonrası):** "Aşırı
   kelime yöntemi LLM kullanımını insan dilinin LLM kelimelerini benimsemesinden
   ayıramaz (Yakura vd.)."

**Yapılacak:** sürüm/statü teyidi (v1 mi v4 mü, hakemli yayın var mı); makaleye
sayı girecekse (%63, %97, 360.445) kullanıcı kendi okumasından teyit eder.

## Okuma kartı: Liang vd. (2024b) — arXiv:2404.01268v1, s. 1–10 (2026-12-20)

**Okuma durumu:** Claude ana metni (s. 1–10) okudu; ekler (s. 11–25: prompt'lar,
Ek C uygulama ayrıntıları, Ek G ilgili çalışmalar) OKUNMADI. Kullanıcı makaleyi
kendisi de okudu (12-19/20).

- **Künye:** Liang, Zhang, Wu, Lepp, Ji, Zhao, Cao, Liu, He, Huang, Yang, Potts,
  Manning, Zou (Stanford). "Mapping the Increasing Use of LLMs in Scientific
  Papers", arXiv:2404.01268 (v1, 1 Nisan 2024). Hakemli yayın bilgisi bu
  sürümde yok; statü teyit edilecek.
- **Veri:** 950.965 makale, Ocak 2020–Şubat 2024: arXiv 773.147, bioRxiv 161.280,
  Nature grubu (15 dergi) 16.538. Her kaynaktan ayda en çok 2.000 makale;
  özet ve giriş bölümü. Yalnızca İngilizce.
- **Yöntem ("dağılım düzeyinde LLM nicelleştirme", Liang vd. 2024a'dan):**
  derlem, insan ve LLM metni karışımı kabul edilir: D_α = (1−α)P + αQ. Amaç α'yı
  (LLM ile değişmiş metin oranı) en çok olabilirlikle (MLE) tahmin etmek. Birim
  **cümle**. İşaretçi listesi YOK: tüm sözcük dağarcığı kullanılıyor (sıfat,
  zarf, fiil alt kümeleri de iyi çalışıyor). Bireysel metin sınıflandırması
  yapılmıyor.
- **Referans derlem Q (iki aşama):** LLM'siz bilinen (2020 öncesi) paragraf →
  LLM ile ana hat özeti → LLM'e ana hattan tam paragraf yazdırma. "Aynı içerik
  insan yerine LLM yazsaydı" karşı-olgusal kontrolü. Model: GPT ailesi
  (ayrıntı ekte).
- **Doğrulama:** 2020 verisiyle eğitim, 2022-01-01 → 2022-11-29 (3.000 makale)
  üzerinde, α = %0–25 (5'er puan) bilinen karışımlarla sınama: hata her
  durumda %3,5'ten küçük. ChatGPT öncesi (Kasım 2022) tahmin: bilgisayar
  bilimi %2,3, elektrik-elektronik %2,9, matematik %2,4, Nature %3,1
  (yanlış pozitif tabanı).
- **Ana sonuçlar (Şubat 2024, özet):** bilgisayar bilimi %17,5 (giriş %15,5);
  EE/sistem %14,4 (%12,4); matematik %4,9 (%3,9); Nature grubu %6,3 (%4,3).
  Artış ChatGPT'den yaklaşık beş ay sonra başlıyor.
- **İlişkisel bulgular (yalnızca bilgisayar bilimi, korelasyon):** yılda ≥3 ön
  baskı atan ilk yazarlar %19,3 vs ≤2 olanlar %15,6; kalabalık araştırma
  alanları (en yakın komşuya uzaklık medyan altı) %22,2 vs %14,7; kısa makaleler
  (≤5.000 sözcük) %17,7 vs uzunlar %13,6.
- **Yazarların sınırlılıkları (s. 10):** yalnızca ChatGPT ele alınmış, başka
  LLM'ler var; çok dilli yazarların yanlış pozitifi tamamen dışlanmıyor; yazar
  nüfusu değişimi ve konu farkları tahmini etkileyebilir; ilişkiler nedensel değil.

**Araştırma soruları ve bulguları (s. 1–10; sayılar Şubat 2024, özet bölümü, LLM ile değiştirilmiş CÜMLE payı α):**

| Soru | Bulgu |
|---|---|
| S1. LLM kullanımı zamanla nasıl değişti, alanlara göre fark var mı? (§5.1) | Ocak 2020–Kasım 2022 düz (%2–3); ChatGPT'den (30 Kasım 2022) yaklaşık 5 ay sonra düzenli artış. En hızlı ve en yüksek: **bilgisayar bilimi %17,5** (giriş %15,5). Sonra elektrik-elektronik/sistem %14,4; istatistik ve bioRxiv ortalarda (ayrı sayılar yalnızca şekilde); fizik daha düşük; **matematik %4,9** ve **Nature grubu %6,3** en düşük. Girişlerde de aynı sıra, biraz düşük düzeyde. |
| S2. Yazarın ön baskı sıklığı ile LLM kullanımı ilişkili mi? (§5.2) | Evet, bilgisayar bilimi: yılda **≥3 ön baskı** atan ilk yazarlar **%19,3**, ≤2 atanlar **%15,6** (girişte %16,9 vs %13,7). Cs.CV, cs.LG, cs.CL alt alanlarının her birinde aynı. Yazarlar yorumu: rekabetçi, hızlı alanlarda yazımı hızlandırmak için kullanılıyor olabilir; makalelerin kabul edilip edilmediğine bakmıyorlar. |
| S3. Komşu makalelere çok benzeyen (kalabalık alan) makalelerde LLM payı daha mı yüksek? (§5.3) | Evet: en yakın komşusuna uzaklığı medyanın altında olanlarda **%22,2**, üstünde olanlarda **%14,7**. Yakınlık gömme vektörleriyle (OpenAI text-embedding-ada-002) ölçülmüş; üç alt alanda tutuyor. Yazarlar iki yön de olası sayıyor: LLM benzerliği artırıyor olabilir, ya da LLM kalabalık alanlarda daha çok kullanılıyor. |
| S4. Makale uzunluğu ile LLM payı? (§5.4) | **Kısa** makalelerde (≤5.000 sözcük, ek dahil) **%17,7**, uzunlarda **%13,6**. Cs.CV ve cs.LG'de tutuyor, cs.CL'de anlamlı fark yok (örnek küçük). Yorum: ek bölümü kalın, kapsamlı çalışmalarda LLM'e daha az güveniliyor olabilir; bunun için daha fazla araştırma gerek diyorlar. |

*Not:* S2–S4 yalnızca arXiv bilgisayar bilimi için ve **korelasyon**; yazarların kendi
sınırlılığı: konu gibi başka etkenler karıştırıcı olabilir (s. 10).

**Bizim çalışma için (Claude değerlendirmesi, karar değil):**
1. **Yöntem ailesi farklı:** Liang LLM'le üretilmiş referans derlemden α'yı nokta
   olarak tahmin ediyor; biz LLM'siz alt sınır (Kobak ailesi) kullanıyoruz.
   Birimleri de farklı (cümle payı ↔ en az bir işaretçi içeren özet payı); sayılar
   doğrudan kıyaslanmaz.
2. **Giriş 1.2:** "dağılım düzeyli tahmin" yöntem ailesinin temsilcisi olarak
   anılır; bizim tercihimizin gerekçesi: referans derlem belirli model ve
   prompt'a bağlı, Türkçe için doğrulanmamış; bizim alt sınırımız LLM'siz.
3. **Plasebo benzeri:** Liang'ın Kasım 2022 ölçümü (%2–3) yanlış pozitif tabanı
   olarak raporlanıyor; bizim plasebo kuralımız (§6.2.1) aynı mantığı yıllara
   yayıyor ve ön kayıtlı.
4. **Olası yan yöntem:** deney K1/K2 (200 özet, 2 model) Liang'ın referans derlem
   fikrine benziyor ama tam dağarcıklı bir karışım modeli için küçük. Önerilmedi;
   yalnızca "gelecek çalışma / sınırlılık" cümlesi.
5. **Dikkat:** Liang'ın sayıları İngilizce ve cümle düzeyinde; makalede
   "%17,5" gibi rakamlar yalnızca bağlam için, birim belirtilerek anılır.

**Yapılacak:** ekleri (özellikle prompt'lar ve Ek C) okumak; sürüm/statü teyidi
(v1 ↔ sonraki sürümler); Liang vd. (2024a) künyesi (yöntemin asıl kaynağı)
listeye eklenecek mi karar.

## Okuma kartı: Er & Çoğalmış (2024) — TAM METİN, 4 sayfa (2026-12-20)

- **Künye:** Rezzan Nisa Er, Kevser Nur Çoğalmış (İstanbul Sabahattin Zaim
  Üniversitesi, Bilgisayar Mühendisliği). "Determining Whether a Turkish Text is
  Produced by Artificial Intelligence or Human". IEEE kısa makale; PDF'te
  şablon yer tutucuları duruyor ("XXX-X-XXXX-XXXX-X/XX/$XX.00 ©20XX IEEE"),
  yıl/kongre adı PDF'te YOK. Listedeki "IEEE ICMI 2024" bilgisi PDF'ten
  teyit EDİLEMEDİ; künye makalenin yayımlandığı yerden doğrulanmalı.
- **Soru:** Bir Türkçe akademik özetin ChatGPT mi insan mı yazdığı ayırt edilebilir mi?
- **Veri:** DergiPark, **yalnızca bilgisayar mühendisliği**, **92 makale**, ChatGPT
  öncesi (Kasım 2022 öncesi) özetler = "insan". ChatGPT 3.5'e makale başlığı ve
  anahtar kelimeler verilip "Write an article summary with the title ... and
  keywords ..." isteniyor = "ai". **1941 satır** (978 insan, 963 ai). 92 makaleden
  1941 satır çıkması tutarsız; satırların ne olduğu (cümle mi, çoklu üretim mi)
  açıklanmıyor.
- **Yöntem:** TF-IDF + LSTM, ayrıca Çok terimli Naive Bayes; %80/%20 bölme.
  Sonuç: Naive Bayes %85,86; LSTM test doğruluğu en çok **%88,69** (epoch 50,
  batch 32). Aynı kod, İngilizce Kaggle veri setinde %99,5. Eğitim doğruluğu ~%99,4,
  val_loss artıyor (aşırı öğrenme belirtisi).
- **Sınırlılıklar (yazarlar):** ChatGPT'nin az değiştirilmiş hali ("fuzzy text")
  denenmedi; veri küçük; büyük veri seti ve ön işleme gelecek iş.
- **Kendi içinde sorunlar (Claude değerlendirmesi):** (1) Tek alan, 92 makale;
  eğitim ve test aynı makalelerden gelmiş olabilir (makale düzeyinde bölme
  belirtilmiyor) → sızıntı riski. (2) "ai" metni yalnızca başlık+anahtar
  kelimeden üretildi, gerçek kullanımı (insan yazar taslağını LLM'e düzelttirme)
  temsil etmiyor. (3) Hangi LLM ve istem biçimine bağlı; sonraki modellere
  genellenme sınanmadı. (4) Metinde "en çok doğruluk 0,8534" gibi çelişkili
  ifade var (Tablo I'de en yüksek 0,8869). (5) Veri seti yayımlanmamış görünüyor.
- **Bizim çalışma için (Claude değerlendirmesi, karar değil):**
  1. **Giriş 1.3:** "DergiPark özetleriyle yapılmış tek bilinen Türkçe dedektör
     çalışması, bilgisayar mühendisliğinde 92 makalelik bir veride %88,7
     doğruluk bildirmiştir; bireysel metin sınıflandırması yapar, DergiPark
     genelinde LLM izinin düzeyini ve zaman seyrini ölçmez." Bizim katkımızı
     (dağılım düzeyi, tüm alanlar, 2015–2025, ön kayıt) bununla ayırır.
  2. **Deneyimizle ilişki:** K1/K2 de LLM metni üretiyor, ama amacımız dedektör
     değil işaretçi seçimini sınamak; burada fark vurgulanabilir.
  3. Dedektör doğruluğu bizim ölçümümüze girdi olmaz; yalnızca bağlam.
  4. Kobak ve Lee'nin dedektör yaklaşımını neden seçmediği gerekçesinin
     (yanlış pozitif, dil/alan kayması, Liang vd. 2023) Türkçe örneği olarak
     kullanılabilir.
- **Yapılacak:** yayın yeri ve yılı teyidi (IEEE sayfası ya da kullanıcının eriştiği
  künye); 1.3 metninde sayıları (92 makale, 1941 satır, %88,7) birlikte ver.

## Okuma kartı: Gray (2024) — arXiv:2403.16887v1, TAM METİN, 12 sayfa (2026-12-20)

- **Künye:** Andrew Gray (UCL Library Services). "ChatGPT 'contamination':
  estimating the prevalence of LLMs in the scholarly literature",
  arXiv:2403.16887v1 (Mart 2024). Veri: Dimensions veritabanı (verisi UCL
  Research Data Repository, doi:10.5522/04/25471957). Hakemli yayın bilgisi yok.
- **Yöntem:** Liang vd.'nin (2024a) hakem raporları tablolarından en sık 12 sıfat
  ve 12 zarf alınıyor (örn. intricate, meticulous, commendable, meticulously);
  12 "nötr kontrol sözcüğü" (consider, blue, after, before...). Dimensions'ta
  **tam metin** aramasıyla, yalnızca "article" türü, yıla göre belgelerin yüzdesi;
  yılbaşı oranı normalleştirilmiş (2019–2023 grafik). Tüm makale sayısı taban
  (2015: ~3,4 milyon; 2023: ~5,3 milyon). Veri toplama 18–22 Mart 2024.
- **Bulgu (sayılar yazarın):** 2022→2023 on iki sıfat ortalama %33,7 arttı
  (intricate +%117, commendable +%83, meticulous +%59; meticulously +%137);
  kontrol sözcükleri ±%5 içinde. Güçlü dört işaretçiden en az birini içeren
  makaleler 2023'te %83,5 arttı (önceki yıllarda en çok %6,6).
- **"Aşırı makale" tahmini:** 2014–22 ortalama artış ve en büyük yıllık artış
  (~%5) temel alınarak 2023 için "beklenen" sayı hesaplanmış; gerçek sayı bunu
  **85.761 (%1,63)** ve **65.772 (%1,25)** (grup 4 ve 5); çoklu işaretçi grupları
  için 60.514 ve 65.735 (%1,15–1,25) aşıyor. Sonuç: "en az 60.000 makale (%1'in
  biraz üstü)". Özet "at least 60,000" diyor, gövde 60.000–85.000 aralığı veriyor.
- **Kullanım ve açıklama (yazarın):** yalnızca 767 makale (%0,1) LLM kullanımı
  bildirmiş; 2024 verisi eksik ama artış hızlanıyor; "model collapse" riski,
  üslup homojenleşmesi kaygısı.

**İstatistiksel doğrulama eksiği (kullanıcının gözlemi, kontrol edildi):**
1. **Hiç istatistik test, güven aralığı, hata çubuğu ya da bootstrap yok.**
   Yalnızca betimsel yüzdeler ve "yılda ±%5'ten fazla değişmedi" gibi göz kararı.
2. **Beklenen artış keyfî:** "en büyük yıllık artışı %5 al, %11 al" (grup 9–10 için
   %11) yazarın seçimi; Kobak'ın karşı-olgusal kuralı (T−2 ve eğilim) gibi
   biçimsel bir kural yok, duyarlılık analizi yok.
3. **Kontrol sözcükleri kanıt sayılmış:** 12 kelimeyle "2023 olağandışı değil"
   deniyor ama seçim ölçütü yalnızca "nötr"; sıklık dağılımı eşleştirilmemiş
   (kontroller işaretçilerden çok daha sık; işaretçilerin bir kısmı çok seyrek,
   "lucidly" ~1000 makale/yıl).
4. **Veri kaynağı karışıklığı:** tam metin indeksleme oranı yıllara göre değişebilir
   (yazar da bunu söylüyor, taban yalnızca tam metinli makalelerle yapılamadı);
   işaretçiler hakem raporlarından (Liang vd.) alınmış, makale özetlerinden değil;
   veritabanı sayıları zaman içinde güncellenebilir.
5. **Neden-sonuç dili:** "no other likely explanation" gibi ifadeler testsiz
   güçlü iddia. Yazar iddiayı "en az 60.000, kesin değil" diye sınırlıyor.
6. **Seçim:** kelimeleri Liang'ın tablolarından seçmiş, 2023 verisine bakmadan
   mı seçildiği belirtilmiyor.

**Bizim çalışma için (Claude değerlendirmesi, karar değil):**
1. **Giriş 1.2:** Gray, aşırı kelime yaklaşımının erken, yalnızca betimsel
   bir uygulaması; kelime listesi dışarıdan alınıyor, "beklenen" artış elle
   seçilmiş. Bizim katkımız bunun karşılığında: ön kayıtlı karşı-olgusal kural,
   plasebo yılları, ikinci bir (kör) etiketleme. Kısa, saygılı bir cümleyle
   ayrılır; eleştiri tonu yok.
2. **Gray'in tavan fikri:** "bir tavan/alt sınır" değil, "beklenenden fazla makale".
   Bizim A alt sınırı da "en az" demesi bakımından ona yakın; Gray'in %1,25–1,63'ü
   (tam metin, tüm alanlar, yalnızca ilk yıl) ile kıyas anlamsız, farklı birim.
3. **Kullanılabilir fikir:** çoklu işaretçi ("iki ya da daha çok işaretçi içeren
   makale") 2023'te tek işaretçiden çok daha keskin (grup 6: +%468). Bizde "en az
   bir işaretçi" Δ'sı var; "en az iki işaretçi" duyarlılığı yeni analiz olur,
   şimdilik gelecek iş olarak anılabilir. Karar kullanıcıda.
4. **Dikkat:** özette "en az 60.000" ve gövde "60.000–85.000" tutarsız;
   atıf yaparken gövdedeki aralık verilir.
