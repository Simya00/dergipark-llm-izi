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

## Okunacaklar

- [ ] Lee (2026) tam metin — birimler (biçimbirim mi, kök mü, ek mi, n-gram mı?),
      işaretçi seçimi, sağlamlık testleri, sınırlılıklar.
- [x] Koo, Kim, Kim (2026): BULUNAMADI (2026-12-26; kullanıcı arama yaptı, Claude iki web araması yaptı: İngilizce ve Korece; yazar/dergi/"880 bin özet" eşleşmesi çıkmadı). Künye 24 Ekim'deki ilk taramadan, doğrulanmamış; makale yanlış hatırlanmış, başlığı farklı ya da hiç var olmamış olabilir. Makalede KULLANILMAYACAK; bulunursa eklenir.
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
- [x] Geng & Trotta (2024) okundu 2026-12-25 (kullanıcının yapıştırdığı metin; şekiller ve ekler yok) → okuma kartı aşağıda.
- [x] Liang vd. (2024) okundu 2026-12-26 (kullanıcının yapıştırdığı Türkçe çeviri, arXiv v1) → okuma kartı aşağıda.
- [ ] Gray (2024).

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


## Okuma kartı: Geng & Trotta (2024) — METİN YAPIŞTIRMADAN (şekiller ve ekler YOK) (2026-12-25)

**Künye (yapıştırılan metinden):** Geng, M. & Trotta, R. *Is ChatGPT Transforming
Academics' Writing Style?* arXiv:2404.08627 (yapıştırılan sürüm v2; bağlantılar
arxiv.org/html/2404.08627v2). Başka sürüm (kullanıcı yapıştırdı, 2026-12-25): OpenReview,
**NextGenAISafety 2024 (poster)**, "Published: 28 Jun 2024, Last Modified: 25 Jul
2024", CC BY 4.0, forum kimliği 0CfKpG94co, Submission 97. Çalıştay özeti
arXiv v2 özetinden KISA: "kelimeler sabit değil uyarlamalı, azalan kelimeler
dahil" cümlesi çalıştay özetinde YOK; yalnızca arXiv v2 metninde var. Azalan
kelime iddiası için arXiv sürümü (v2) atıf yapılmalı. Hakemli dergi yayını
olup olmadığı KONTROL EDİLMEDİ; çalıştay sürümü hakemli dergi sayılmaz
(çalıştay türü sayfada belirtilmemiş).

**Ne yapıyor:** Mayıs 2018–Ocak 2024 arası ~1 milyon arXiv özetinde (Kaggle
meta verisi; sürüm 161 ve ChatGPT öncesi son sürüm 105) kelime sıklığı
değişiminden "LLM etkisi" (η) tahmin eder. Dedektör değil, dağılım düzeyinde.
- Gözlem: 1 milyon özet, her biri 10.000 özetlik 100 döneme bölünür; bazı
  kelimeler (ör. "significant") 2023 başında fırlar; "is"/"are" 2023'te >%10
  düşer (azalan kelimeler de önemli).
- Benzetim: GPT-3.5'e "Revise the following sentences:" komutuyla ChatGPT öncesi
  (Nisan–Temmuz 2022) 10.000 özet düzelttirilir; her kelimenin değişim oranı
  r̂ = q̃/q − 1 alan (cs, math, astro, cond-mat) başına hesaplanır.
- Model: gözlenen sıklık = ChatGPT'siz sıklık + η · sıklık · r. ChatGPT'siz
  sıklık = ilk 10 dönemin ortalaması (sabit taban). η, en küçük kareler
  (OLS) ile bulunur: η̂ = Σ h·x / Σ x².
- Gürültü analizi: η̂ yukarı yanlıdır (η ≥ 0 olduğu için); yanlılığı azaltmak
  için q (sıklık), f* ve |r̂| büyük kelimeler tercih edilmeli; kelime seçimi
  uyarlamalı (iteratif). İlk 10.000 Google Ngram kelimesi dışarıda tutulmuş.
- Kalibrasyon/test: gerçek özetlere bilinen oranlarda (η = 0, 0,05 … 0,5)
  ChatGPT'li özet karıştırılır, en iyi kelime kümesi seçilir (11 küme); başka
  dönemde test edilir; farklı komutla ("Please rewrite … academic paper")
  test edilince tahminler çoğu kez yüksek çıkar (komuta duyarlılık).
- Bulgu: η ≈ 0, 2023'e kadar (güven verici); Aralık 2022'den sonra artış;
  bilgisayar bilimleri en son dönemde ~%35 (basit komut tabanına göre),
  matematik çok küçük, astro ve cond-mat ~%10–20.

**Yazarların kendi uyarıları:** η bir "oran" değil, basit komuta göre göreli
bir etki; daha kesin komutlarla 1'i aşabilir. Tahmin ChatGPT benzetimine ve
tek komuta bağlı; başka LLM'ler ve kullanım biçimleri farklı olabilir. "LLM
üslubu" doğrudan kullanım olmadan, yazarın alışkanlıklarının LLM'den
etkilenmesiyle de çıkabilir (bizim A2 varsayımıyla aynı). Tartışmada: LLM'ler
ana dili İngilizce olmayanlara ve çeviriye (anadilden İngilizceye ya da tersi)
yardımcı olur.

**Bizim çalışmayla ilişki (öneri, karar değil):**
- Aynı aile (dağılım düzeyinde, aşırı/değişen kelime). Fark: onlar benzetimle
  η'yı doğrudan tahmin eder (daha iddialı, kalibrasyon ister); biz Kobak
  tarzı temkinli alt sınır + plasebo kullandık. Giriş'te ölçüm literatürü
  (Kobak, Liang, Geng & Trotta, Lee) olarak anılabilir.
- Komuta duyarlılık, deneyimizdeki K1/K2 farkını destekler (Claude'da
  "akademik" isteği çıkınca işaretçiler 36 → 11).
- Azalan kelimeler (is/are) önemli bulunmuş; biz yalnızca artanlara bakıyoruz
  → Sınırlılıklar'a: Türkçede azalan kelimeler incelenmedi.
- "ChatGPT öncesi η ≈ 0" kontrolü bizim plasebonun karşılığı; bizde plasebo
  dağılımı ±birkaç puan (−5,1…+1,2): farklı yöntem, farklı gürültü.
- Çeviri/ana dili İngilizce olmayanlar: H-İng ve K3/K4 bağlamında Giriş ve
  Tartışma'da dayanak olabilir (kendi bulgusu değil, tartışma cümlesi).
- Doğrulanmadı: şekillerdeki değerler, ek (A) tabloları, 100 dönem/20 dönem
  ayrıntıları ve formüllerin tam biçimi (yapıştırmada bozuk).

## Not: ilgisiz bulunan makale (2026-12-26)
Park, Lim, Huang, Jo, Chen, Park, arXiv:2608.27035 (Korece sözcük öbeği/constituency
ayrıştırma temsilleri, Penn Korean Treebank). Kullanıcı Koo araması sırasında bulup
yapıştırdı; LLM izi/aşırı kelime konusuyla ilgisi YOK, kaynak olarak kullanılmayacak.


## Okuma kartı: Liang vd. (2024) — YAPIŞTIRILAN TÜRKÇE ÇEVİRİDEN, arXiv v1 (2026-12-26)

**Künye:** Liang, W., Zhang, Y., Wu, Z., Lepp, H., Ji, W., Zhao, X., Cao, H., Liu, S.,
He, S., Huang, Z., Yang, D., Potts, C., Manning, C. D., Zou, J. Y. *Mapping the
Increasing Use of LLMs in Scientific Papers*, arXiv:2404.01268 (v1, Nisan 2024).
Web aramasının söylediğine göre COLM 2024'te yayımlanmış ve dergi sürümü
*Nature Human Behaviour* (2025) "Quantifying large language model usage in
scientific papers" başlığıyla çıkmış (arama özetinden; künye DOĞRULANMADI; atıf için
dergi sürümü tercih edilir, sayılar farklı olabilir).
**Kaynak durumu (2026-12-26 güncellendi):** önce Türkçe çeviri, sonra kullanıcı
ÖZGÜN İNGİLİZCE v1 HTML metnini de yapıştırdı; kart ikisiyle karşılaştırıldı.
Şekiller (1–7, 12–14) ve ekler yok. Yayımlanmış dergi sürümü (Nat Hum Behav 2025)
GÖRÜLMEDİ; sayıları ve künyeyi o sürümden kontrol et.

**Ne yapıyor:** Ocak 2020–Şubat 2024 arası 950.965 makalede (arXiv 773.147, bioRxiv
161.280, Nature portföyü 15 dergi 16.538; ayda 2.000'e kadar rastgele örnek) LLM ile
"önemli ölçüde değiştirilmiş" cümle oranını (α) popülasyon düzeyinde tahmin eder.
- Yöntem (dağılımsal LLM nicelleştirme, Liang vd. 2024 önceki çalışmadan): insan ve
  LLM-değiştirilmiş belgelerin kelime-varlığı olasılıkları p_t ve q_t belirli bir
  kelime listesi için tahmin edilir; gözlenen metinler için α, karışım dağılımının
  log-olabilirliğini maksimize ederek (MLE) bulunur. Birim: cümle.
- İki uzantı: (1) gerçekçi LLM metni: insan paragrafı → LLM özetler/ana hat → LLM
  ana hattan tam paragraf yazar (karşı-olgusal, "taslak yazıp LLM'e genişlettirme"
  simülasyonu); (2) tahminde tüm kelime dağarcığı (sıfat, zarf, fiil hepsi iyi).
- Doğrulama: ChatGPT öncesi 3.000 makale (1 Ocak–29 Kasım 2022), α = %0…%25
  sentetik karışımlar, zamansal kayma altında tahmin hatası her durumda < %3,5.
- Model 2020 verisiyle kurulur, 2021'den itibaren çıkarım; özet ve giriş için
  ayrı modeller.

**Bulgular (çeviriden):** Şubat 2024'te α: bilgisayar bilimi özet %17,5 (giriş
%15,3 / %15,5, iki yerde farklı), elektrik mühendisliği ve sistem bilimi özet %14,4,
matematik özet %4,9, Nature portföyü özet %6,3. Kasım 2022 (ChatGPT'den önce)
α: bilgisayar %2,3, EESS %2,9, matematik %2,4, Nature %3,1 → yöntemin yanlış pozitif
tabanı. Korelasyonlar: ≥3 ön baskılı ilk yazar %19,3 vs ≤2 %15,6 (bilgisayar özet);
en yakın komşuya daha benzer makaleler %22,2 vs %14,7; kısa makaleler %17,7 vs uzun
%13,6 (cs.CL'de fark yok). ChatGPT'den yaklaşık beş ay sonra keskin artış.
**Tutarsız sayılar ÖZGÜN v1 METNİNDE de var (çeviri hatası değil):** Giriş bölümü:
giriş α bilgisayar %15,3, matematik %3,5, Nature %6,4; Bölüm 5.1: bilgisayar %15,5,
matematik %3,9, Nature %4,3. Özet α sayıları iki yerde tutarlı (bilgisayar %17,5,
matematik %4,9, Nature %6,3). Makalede GİRİŞ α'sı verilecekse dergi sürümünden
kontrol edilmeli; özet α sayıları güvenle kullanılabilir (v1'de tutarlı).

**Yazarların yorumu/sınırlılıkları:** bilgisayar bilimlerinin yüksek oranı, alana
aşinalık ve erişim ile hızlı yayın baskısıyla kısmen açıklanabilir; korelasyonlar
nedensel değil; ChatGPT odaklı, başka LLM'ler var; yazar popülasyonu ya da dil
kullanımındaki değişimler tahmini etkileyebilir; çok dilli yazarların metinleri
2022 doğrulamasında yanlış pozitifi düşük tutmuş.

**Bizim çalışmayla ilişki (öneri, karar değil):**
- Aynı aile, farklı tahmin edici: bizde Kobak tarzı temkinli ALT SINIR + plasebo;
  onlarda tüm kelime dağarcığıyla MLE nokta tahmini (kalibrasyon ve doğrulama
  ister). Giriş'te ölçüm literatürü olarak anılabilir.
- Yöntemin "yanlış pozitif tabanı" (Kasım 2022: %2,3–3,1; doğrulama hatası < %3,5)
  bizim plaseboya karşılık gelir: yöntemler gürültü tabanını ölçer. Bizim plasebo
  A en büyük +1,2, C +7,3 puan.
- Alan farkı: bilgisayar/EESS en yüksek, matematik/Nature en düşük (arXiv/bioRxiv
  verisi). Kullanıcının "teknolojiyle iç içe olmayan alanlarda artış geç olabilir"
  hipotezini DESTEKLEYEN tutarlı bir kanıt; nedensel değil, yazarlar da kısmen
  aşinalık/erişimle açıklıyor. Tartışma/ikinci makale (alan analizi) için dayanak.
- Gecikme: ChatGPT'den ~5 ay sonra keskin artış (bizde veri yıl düzeyinde); yazım
  gecikmesi tartışmasına dayanak olabilir (kendi bulgumuz değil).
- İki aşamalı üretim (özetle → genişlet) bizim K1/K2 "düzenle" komutundan farklı:
  K1/K2 düzenleme; sıfırdan/ana hattan üretim sınanmadı → Sınırlılıklar'a.
- Dil: yalnız İngilizce, arXiv/bioRxiv/Nature; Türkçe yok. Çok dilli yazarlar için
  dilsel ayrımcılık tartışması H-İng için Giriş/Tartışma dayanağı olabilir.
