# Günlük İlerleme Günlüğü

Bu dosya, her çalışma günü sonunda o gün yapılanların kısa özetini tutmak
için. Amaç: makaleyi yazarken "o gün ne yapmıştım, neden öyle karar
vermiştim" diye geriye dönüp bakabilmek.

**Nasıl kullanılır:** Her gün çalışmanın sonunda, en alta yeni bir
`## YYYY-AA-GG` başlığı ile o günün özeti eklenir (ne yapıldı, hangi kararlar
alındı, bir sonraki adım ne). Eskiye dönüp düzenleme yapılmaz, sadece
eklenir; böylece kronolojik bir kayıt oluşur.

---

## 2026-10-23 — 2026-10-24 — Fikir, veri toplama altyapısı, tüm DergiPark toplaması

### Fikir ve kapsam
- Kaynak çalışma: Kobak, González-Márquez, Horvát, Lause (2025), Science
  Advances (arXiv:2406.07016). PubMed'de 15M+ özet; ChatGPT sonrası "delve,
  underscores, showcasing" gibi üslup kelimelerinin beklenenden fazla artışı;
  2024 özetlerinin **en az %13,5**'i LLM ile işlenmiş. Eğitilmiş dedektör
  yok; "fazla ölüm" analizine benzer karşı-olgusal yöntem. Alt sınır olmasının
  bir nedeni: bazı yazarlar bu kelimeleri fark edip siliyor.
- Plan: Aynı yöntemi DergiPark'taki Türkçe özlere uygulamak. Özgün katkılar:
  - Eklemeli Türkçe için kelime yerine kök, n-gram ve ek düzeyinde analiz.
  - Aynı makalenin TR özü ve EN abstract'ı arasında iki dilli karşılaştırma.
  - 2025–2026'da işaretçi kelimelerde olası düşüş (izleri silme).
- **Öncelik:** Ana analiz Türkçe özler. EN abstract'lar yöntemin bu veride
  çalıştığını doğrulamak için (bilinen İngilizce işaretçiler), iki dilli
  karşılaştırma ek bulgu.
- SIU 2027'ye bu değil, başka bir çalışma gönderilecek. Bu çalışma için yayın
  yeri (dergi/konferans) sonra belirlenecek.

### Hocanın görüşü
- "Aynısını uygulayabiliriz. Osmangazi'nin yayınlarına da bak, orada
  tanıdığımız var. Eski dergilere istek gönderebiliriz, makaleleri toplu
  paylaşsınlar diye."
- Karar: Veri önce DergiPark'tan; ESOGÜ ve eski dergilerden gelecek veri
  sonra eklenecek. Hakeme ilk gönderilen / reddedilen makaleler (etik kurul
  gerektirir) şimdilik yok.
- ESOGÜ dergi listesi ve iki e-posta taslağı: `notlar/veri_plani.md`.

### Repo
- Tez reposundan (TR-LLM-Analiz) ayrı repo açıldı: `Simya00/dergipark-llm-izi`
  (private). Claude GitHub uygulamasına bu repo için erişim verildi.

### Veri toplama betikleri (`toplama/`)
- `oai_topla.py`: DergiPark'ın açık OAI-PMH arayüzünden
  (`https://dergipark.org.tr/api/public/oai/`) toplu üstveri indirir. İzin
  gerekmez. Ham XML sayfaları `ham/` altına sıkıştırılmış kaydedilir;
  kesilirse kaldığı yerden devam eder (`durum.json`).
- `oai_ayristir.py`: Ham sayfaları `makaleler.jsonl`'e çevirir (başlık, TR öz,
  EN abstract, yıl, dergi, cilt/sayı) ve özet tablo basar.
- Neden Hugging Face'teki hazır veri seti (`musapeker/dergipark-tr-en-abstracts`)
  değil: hangi alanları/filtreleri kullandığı doğrulanamadı; kendi düzeltmelerimizi
  uygulayabilmek ve makalede tekrarlanabilirlik için kendi toplamamız. O veri
  setinin açıklamasındaki ~843 bin kayıt sadece toplamın tahmini için kullanıldı.

### Gerçek veride öğrenilenler ve düzeltmeler
- **Arayüz:** Sayfa başına 100 kayıt; toplam sayı verilmiyor. `ListSets` en
  fazla 100 dergi döndürüyor (devam yok) ama set adı = dergi kısa adı
  (`ogummf` gibi), doğrudan istenebiliyor. Tüm kayıtların datestamp'i
  yenilenmiş; tarih süzgeci işe yaramıyor. Gönderilme tarihi OAI'de yok.
  Desteklenen formatlar: `oai_dc`, `oai_mods`, `oai_etdms`, `oai_marc`.
- **Metin temizliği:** HTML kaçışları (`TBMM&#039;nin`) çözülüyor; dil
  etiketleri `tr-TR`/`en-US` → `tr`/`en`; dergi URL'den çıkarılıyor
  (`dergi_kodu`).
- **EN abstract:** Mülkiye'nin eski makalelerinde EN abstract yok (sayfada da
  yok, dergiye özgü). ESOGÜ Mühendislik'te 100 makalenin 97'sinde TR+EN var
  → iki dilli karşılaştırma mümkün. 2019 öncesi EN abstract'lar OAI'de büyük
  ölçüde eksik → EN/iki dilli taban en erken 2020–2022.
- **ESOGÜ pilotu** (`ogummf`, `ogusbd`, `esoguifd`, `esogutd`): 1.871 makale.
- **Arşiv tarihi sorunu:** Dergiler DergiPark'a geçerken eski sayıları toplu
  yüklemiş; `dc:date` yükleme tarihi. Sayfadan kontrol: `ogusbd` Cilt 10
  gerçekte 2009 (görünen 2014); `ogummf` Cilt 10 gerçekte 1997 (görünen 2017).
  Cilt'ten yıl tahmini `ogummf`'de tutmadı → arşiv makalelerine yıl
  uydurulmuyor: aynı gün ≥3 farklı cilt yüklenmişse toplu yükleme sayılıyor,
  bu makaleler `arsiv: true`, `yil_guvenilir: null`. **Analizde
  `yil_guvenilir` kullanılır.**
- **Yılla numaralanan ciltler** (`bmj`: "Vol. 2014"): arşiv kuralı bunları
  tamamen atıyordu; artık cilt yıl gibiyse yayın yılı olarak kullanılıyor
  (`yil_kaynagi: cilt_yil`). 1990–2027 dışı yıllar (1902, 2068) geçersiz.
- **Sunucu sorunları:**
  - HTTP 429 (çok hızlı): bekleme uyarlanır hale getirildi; toplama
    `--bekleme 3` ile çalıştırılıyor.
  - Sayfa 1317'de bozuk XML (kontrol karakteri vb.) → onarım eklendi; o
    sayfada okunamayan 4 kayıt atlandı.
  - HTTP 500 ile ~2 dk kesinti → toplama durdu; deneme sayısı 6 → 12
    (~40 dk bekler). Yeniden başlatınca devam etti (geçici kesintiymiş).
- **Bellek:** Ayrıştırıcı iki geçişli yapıldı (100 bin sahte kayıtta ~86 MB).
- **Disk tahmini:** `ham/` birkaç yüz MB, `makaleler.jsonl` 2–3 GB.

### Ara sonuç (142 bin makale, ~%17)
- 2016–2025 arası her yıl güvenilir yıllı 6–7 bin makale. Makalelerin ~%35'i
  arşiv olarak dışarıda; 2019 sonrası kayıp %10–20, 2023 sonrası ~0.
- Not: `ausbf` neredeyse tamamen arşiv sayılıyor (ilk güvenilir yıl 2019);
  kural burada fazla temkinli olabilir. Sabit dergi paneliyle kontrol edilecek.

### Analiz kodu (`analiz/`) — kelime biçimi düzeyi
- `kelime_siklik.py`: Her kelimenin her yıl kaç özette geçtiği.
- `asiri_kullanim.py`: Karşı-olgusal `q_T = p_2022 + (T−2022)·max(p_2022 − p_2021, 0)`,
  fark ve kat; aday kelime listesi.
- `alt_sinir.py`: İşaretçilerle `L ≥ (p − q)/(1 − q)`.
- Sahte veriyle doğrulandı (gerçek LLM oranı 2023: %5, 2024: %15, 2025: %20,
  2026: %22): 6 işaretçinin 5'i en üstte; alt sınır %4,6 / %13,7 / %17,0 /
  %20,2 (gerçeğin altında, beklendiği gibi).
- Türkçe küçültme: "COVID" gibi kısaltmalar "covıd" olmuyor.

### Kelime grupları ve hazır liste
- Türkçede iz büyük ihtimalle kalıp ifadelerde ("önemli bir rol
  oynamaktadır", "ışık tutmaktadır"): tek kelimeler sıradan, grup olarak
  LLM'e özgü. → `kelime_siklik.py --n 2/3/4` ile kelime grupları eklendi
  (cümle/yan cümle sınırını aşmaz; bellek için parçalı sayım).
- Hazır liste kontrolü eklendi (`liste_kontrol.py`): veriye bakmadan önce
  yazılan aday ifadeler doğrudan test ediliyor. Başlangıç listeleri:
  `analiz/aday_liste_tr.txt` (Türkçe tahminler), `analiz/aday_liste_en.txt`
  (Kobak vd. kelimeleri; makalenin ek listesiyle karşılaştırılacak).
  Veriden keşif + hazır liste birlikte kullanılacak.
- Sahte veri testi: gizlenen kalıplar 16–23 kat çıktı, içlerindeki yaygın
  kelimeler artmamış göründü (sadece kelimeye bakmak izi kaçırırdı).

### Literatür taraması (ilk) — ayrıntı: `notlar/literatur.md`
- Türkçe özetlerde aşırı kelime yöntemiyle LLM yaygınlığı ölçen çalışma
  bulunamadı ("Türkçe için ilk" şimdilik geçerli). Türkçede sadece dedektör
  çalışmaları var (Er & Çoğalmış 2024 vb.).
- **Kritik:** Lee (2026, arXiv:2609.07447) Korece için biçimbilime duyarlı
  aşırı kelime analizi + aynı makalelerin İngilizce özetleriyle karşılaştırma
  + 2018–2026 zaman çizgisi yapmış. Koo, Kim, Kim (2026) de Korece. → Bizim
  "eklemeli dil" ve "iki dilli" katkılarımız tek başına özgün değil.
- Üstüne katılabilecekler (aday): Korece ile karşılaştırma (aynı tür LLM
  tercihleri diller arası aktarılıyor mu?), kalıp ifade (n-gram) düzeyinde
  alt sınır, ek düzeyi (-mektedir/-iyor, edilgen), DergiPark arşiv tarihi
  sorununun yöntemsel çözümü, alanlara/üniversitelere göre kırılım, birden
  çok LLM ile (Türkçe yerel modeller dahil) doğrulama deneyi, 2025–2026
  düşüş/düzleşme. Lee (2026) tam metni okunduktan sonra kesinleşecek.

### Ek (suffix) düzeyi analiz — ertelendi
- Fikir: Tez çalışmasındaki (TR-LLM-Analiz) "LLM'in en çok kullandığı ekler"
  analizini buraya bağlamak. İki parça: (1) eski DergiPark özetlerini
  LLM'lere yeniden yazdırıp orijinalle ek yoğunluğunu karşılaştırmak (LLM ek
  profili), (2) DergiPark'ta eklerin yıllara göre beklenenden fazla artıp
  artmadığı (Kobak hesabı eklere).
- Zemberek hızı ~600 kelime biçimi/sn → tüm özetler için önbellekle ~1–2 saat.
- **Karar:** Şimdilik ertelendi. Ek profili tek bir modelden çıkarılırsa
  güvenilir sayılmaz; birden çok LLM'den (ör. Llama, Gemma, Qwen + ChatGPT,
  Claude, Gemini) alınıp birleştirilmeli (ortak ve modele özgü ekler ayrı).
- Ama DergiPark tarafı (eklerin yıllara göre değişimi) modelden bağımsız →
  şimdi yapılıyor: `analiz/ek_siklik.py` (ek ve ek zinciri sıklığı + 100
  kelimede yoğunluk; Kobak hesabı `asiri_kullanim.py` ile). Sahte veride
  "-mAktAdIr" artışı ~11 kat, edilgen "-Il+mAktAdIr" ayrı zincir olarak
  bulundu. LLM ek profili deneyi (çok modelli) hâlâ ertelendi.

### Toplama tamamlandı — son tablo
- **8.468 sayfa, 844.745 makale, 3.124 dergi.**
- Güvenilir yıllı makale: 2021: 57.347, 2022: 58.172, 2023: 58.416,
  2024: 60.547, 2025: 65.057, 2026 (kısmi): 22.149. TR öz yılda 48–56 bin,
  EN abstract 46–63 bin, TR+EN 36–53 bin.
- Yıl kaynağı: tarih 624.728, arşiv 173.496, aralık dışı 40.665, cilt-yıl 5.856.
- Bazı dergiler tamamen arşiv sayıldı (`aott`, `politeknik`, `opus`: muhtemelen
  yakın zamanda toplu yeniden yüklenmiş) ya da geç başlıyor (`gazimmfd` 2023,
  `pajes` 2022, `kefdergi` 2021).
- → **Dergi karışımı sorunu:** geç katılan dergiler tabanda yok, hedef yılda
  var; LLM olmadan sahte "artış" üretebilir. Çözüm: `analiz/dergi_paneli.py`
  (2021–2025 her yıl ≥5 makale) + tüm analiz betiklerine `--dergiler`. Sahte
  veride sahte artış (133 kat) panelde sıfıra indi. Ana sonuçlar hem tüm
  veride hem panelde raporlanacak.

### Birleşik kelime sorunu
- Örnek özetlerde (incelemeyi kullanıcı yaptı) çok sayıda boşluğu kaybolmuş
  kelime: "küçükmeyve", "rakımlaragöre", "yaşamımızınayrılmaz",
  "arızadankaynaklanan", "biryandan" (muhtemelen PDF'ten kopyalama).
  Zemberek'i ve kelime sayımını bozar; oran yıllara göre farklıysa sahte
  artış üretebilir.
- Çözüm: `analiz/birlesik_kelime.py` (veriden sözlük + yıllık oran raporu);
  `kelime_listesi()` sözlük varsa birleşik kelimeleri otomatik bölüyor
  (parçalar ≥30 özet; kelime <3 özet veya parçadan ≥20 kat seyrek).
  10 gerçek örneğin hepsi doğru bölündü, sağlam kelimeler bölünmedi.

### Aday liste üzerine (kullanıcı)
- Liste eksik görünüyor. 2025–2026 makalelerini okuyup eklemek "veriye
  bakmış" olur → öneri: 2019 özetlerini birkaç LLM'e yeniden yazdırıp
  eklenen ifadeleri toplamak. Mevcut liste git'te tarihli ("ön kayıtlı");
  sonradan eklenenler ayrı dosyada (`aday_liste_tr_ek.txt`) raporlanacak.
- Kullanıcı gözlemi: "bir parçası haline gelmiştir", "göre
  değerlendirilmiştir", "nedeniyle" gibi klasik kalıplar LLM öncesi de çok
  yaygın. → Yöntem "beklenenden fazla artış"a baktığı için bunlar elenir;
  ayrıca **kontrol listesi** olarak kullanılacak (artmamalı; azalıyorsa LLM
  geleneksel kalıpların yerini alıyor olabilir). `aday_liste_tr_kontrol.txt`
  kullanıcının katkısıyla hazırlanacak.

### İlk LLM yeniden yazım denemesi (kullanıcı)
- 3 DergiPark özeti ChatGPT'ye "akademik dile uygun
  yeniden düzenle" komutuyla verildi. Eklenen ifadeler →
  `analiz/aday_liste_tr_llm.txt` (orijinal aday liste değişmedi).
- Gözlemler:
  - Eklenenlerin çoğu geleneksel Türk akademik kalıbı ("elde edilen
    bulgular", "çalışma kapsamında", "ortaya koymuştur"). İngilizcede
    "delve" gibi yeni kelimeler gelirken Türkçede LLM'in mevcut kalıpları
    abartıyor olabileceği hipotezi → iz daha zayıf, alt sınır daha düşük
    çıkabilir; kontrol listesi daha da önemli.
  - Ek düzeyi aday: "-ebilmektedir" (Able+Prog2+A3sg+Cop: "sunabilmektedir",
    "etkileyebilmektedir").
  - İmla adayı: şapkalı yazım ("hâline"; orijinalde "haline"). Kelime
    seçiminden bağımsız bir işaret olabilir.
- Sınırlılık: tek model, tek komut, 3 özet. Gemini/Claude/yerel modellerle
  ve nötr komutla tekrarlanacak.

### LLM yeniden yazım deneyi (200 özet × 3 model) — kurulum
- Kullanıcı kararı: 3 özet yetmez; 2018–2021'den rastgele 200 özet,
  ChatGPT + Claude + Gemini'ye aynı komutla verilecek, cevaplar elle
  yapıştırılacak.
- `deney/deney_hazirla.py`: seçim (her dergiden ≤1, 400–1500 karakter,
  birleşik kelimeli özetler hariç, sabit tohum 20261024) →
  `deney/deney_ornekleri.json` (model cevapları boş).
- `deney/deney_yapistir.py <model>`: sırayla komut + özeti gösterir, cevap
  terminale yapıştırılıp `###` ile kaydedilir (elle JSON düzenleme hatası
  olmasın diye). Kurallar: aynı komut, sık sık yeni sohbet, hafıza kapalı,
  model sürümleri not edilecek.
- Bu deney hem ortak LLM işaretçilerini (kelime/kalıp/imla) hem ertelenen
  çok modelli ek profilini verecek.
- Kullanıcı önerisi: Claude Pro'ya tüm dosyayı tek seferde vermek. Karar:
  üç modele de **aynı** 10'arlı JSON paketleriyle sorulacak (`--paket 10`;
  model başına ~20 yapıştırma). Gerekçe: koşullar modeller arasında aynı
  olmalı; tek seferde toplu işte kısaltma/benzeşme olur ve çıktı sınırına
  takılır. Claude cevapları claude.ai'dan; kod asistanı hipotezi bildiği
  için üretmiyor.

### Durum (2026-10-24 sonu)
- Toplama ve ayrıştırma bitti; analiz çalıştırılmaya hazır (önce sözlük).

## 2026-10-25 — Deney başladı; yanlış dil etiketleri

- Kullanıcı ChatGPT ile ilk paketi denedi. Sorunlar ve düzeltmeler:
  - ChatGPT cevabı ekrandan seçilip kopyalanınca köşeli parantezler `\[ \]`
    geliyor; `###` metnin sonunda aynı satırda kalabiliyor → yapıştırma
    yardımcısı ikisini de kabul ediyor.
  - **9. örnek İngilizceydi** ama DergiPark'ta Türkçe öz olarak etiketliydi
    (Irak telekomünikasyon makalesi); ChatGPT akademikleştirmek yerine
    çevirdi. → Bazı dergiler İngilizce abstract'ı Türkçe alanına (ya da
    tersini) girmiş.
- Düzeltmeler:
  - `toplama/oai_ayristir.py`: etiket ile metnin dili açıkça çelişiyorsa
    (`dil_kesin`: ≥5 işlev kelimesi, 3 kat baskın, Türkçe harf kontrolü)
    metnin diline göre düzeltiliyor (`dil_kaynagi: etiket_duzeltildi`).
    Karışık/kısa metinlerde etikete dokunulmuyor. → `makaleler.jsonl`
    yeniden üretilmeli.
  - `deney/deney_hazirla.py`: Türkçe olmayan özetler seçilmiyor;
    `--degistir` var olan dosyadaki uygun olmayan örnekleri yenileriyle
    değiştiriyor (diğer cevaplar korunuyor).
- Kullanıcı: önce kaç özetin yanlış etiketli olduğunu ölçmek, ayrıca aynı
  alanda iki özet (TR + EN) olan kayıtları tespit etmek gerekiyor; adım
  adım. → `toplama/dil_kontrol.py`: cümle düzeyinde dil tespiti, hiçbir şeyi
  değiştirmeden sayar (yanlış etiket / iki dilli / belirsiz), yıllara ve
  dergilere göre dağılım, örnekler, `dil_sorunlari.tsv`. Sonuca göre
  çıkarma/bölme kararı verilecek.
- **Dil kontrolü sonucu (temizlik öncesi):** TR etiketli 674.199 özün
  %3,17'si (21.345) İngilizce, %1,38'i (9.334) iki dilli; EN etiketli
  626.547 özün %1,96'sı (12.264) Türkçe, %0,72'si (4.508) iki dilli.
  TR→EN yanlış etiket yıllara göre sabit (2017'den beri ~1.300–1.600/yıl,
  ~%3) → sonuçları çarpıtmaz, gürültü. İki dilli alanlar azalıyor
  (2016: 1.017 → 2025: 58). Örneklerde ek sorunlar: PDF'ten bozuk
  kodlamayla kopyalanmış metin ("^ŝŶĂŶ 'ƺůŚĂŶ͛ŦŶ", Türkçe sanılmıştı),
  Almanca özetler, başta "Özet"/"Abstract" başlıkları.
- **Temizlik (`oai_ayristir.py`):** bozuk metin atılır (harflerin >%20'si
  alfabe dışı); cümlelerin ≥%80'i diğer dildeyse etiket düzeltilir; iki
  dilli alan bölünür (TR cümleler TR öze, EN cümleler EN abstract'a); başka
  dildeki metin ("diğer") ayrılır; "Özet"/"Abstract" başlığı atılır
  ("Özetle", "Özellikle" korunur). `dil_kontrol.py` artık temizlik
  sayılarını ve temizlik SONRASI kalan sorunları gösteriyor. Sahte testte
  temizlik sonrası kalan sorun sıfır. → `makaleler.jsonl` yeniden üretilmeli.

### Çalışma şekli değişti
- Kullanıcı: "Kodun doğru olduğunu nasıl bileceğim? Anlatmam lazım, yoksa
  bu benim değil senin çalışman olur." → Üç karar:
  1. Kod birlikte okunacak; her seferinde kod sohbette gösterilip satır
     satır açıklanacak (ilk olarak dil temizliği kodu okundu).
  2. Yeni kural/eşik eklemeden önce anlatılacak, kararı kullanıcı verecek.
  3. Her adım `notlar/yontem.md`'ye (eşik + gerekçe + doğrulama durumu).
- Kurallar repo köküne `CLAUDE.md` olarak yazıldı (sonraki oturumlar da uysun).
- Eşiklerin çoğunun Claude'un seçimi olduğu ve elle doğrulanmadığı yöntem
  notunda açıkça belirtildi; dil temizliği için elle kontrol planlanıyor.

### Dil temizliğinin elle doğrulanması — kurulum
- Kullanıcı onayıyla: kategori başına 50 örnek. `toplama/dil_dogrulama.py
  ornekle` → `dil_dogrulama.tsv` (E/H sütunu), `hesapla` → doğruluk + %95
  Wilson aralığı. "Dokunulmadı" kategorisi kaçırılan sorunlar için.

- TSV dosyası uzun metinler yüzünden okunamıyordu → `dil_dogrulama.py
  incele`: örnekleri terminalde tek tek, satırlara bölünmüş gösterir, cevabı
  kaydeder. Ölçek kullanıcıya önerildi: E / K (kısmen) / H; hesaplama hem
  "sadece E" hem "E+K" doğruluğunu veriyor.

- Kullanıcı terminal incelemesini de anlamadı; amaç (özetin dili hakkında
  kodun kararını doğrulamak) sade dille yeniden anlatıldı. İsteği üzerine
  Excel: `dil_dogrulama.py excel` → `dil_dogrulama.xlsx` (sade soru,
  tıklanabilir link, satırlara bölünmüş metin, E/K/H açılır listesi);
  `hesapla` Excel'i doğrudan okuyor.

### Sınır hatalarını azaltma — kararlar (kod yarın)
- Doğrulama örneklerinde iki dilli bölmede sınır hataları görüldü: TR ve
  EN öz arasında nokta/boşluk yok ("…osteopontin AbstractOligodendrogliomas
  are…"), "Keywords:" satırı yanlış tarafa gidiyor, "LaryngealSquamous",
  "RampantCariesLaringealskuamoz" gibi yapışmalar.
- Kullanıcının gözlemleri ve önerileri:
  - Dergiler önce bir dili sonra diğerini yazıyor → **tek geçiş noktası**
    aranabilir (başlık kelimeleri "Abstract/Özet/Keywords/Anahtar Kelimeler"
    ipucu; yoksa en iyi tek kesim noktası).
  - **Anahtar kelime bölümleri özetten atılsın** (konu listesi, üslupla
    ilgisi yok; DergiPark zaten `dc:subject`'te veriyor). Önerilen bitiş:
    nokta / sonraki başlık kelimesi / en fazla 20 kelime. (Tüm özetlerden mi
    yoksa sadece iki dillilerden mi: Claude tüm özetleri önerdi; kesin karar
    bekliyor.)
  - Birleşik kelime onarımı neden çalışmadı sorusu: onarım analiz
    aşamasında ve sadece TR+TR yapışmalar için; dil temizliği ondan önce
    çalışıyor; sözlük de henüz oluşturulmadı. "Laringealskuamoz" = iki
    Türkçe tıp terimi ("Laringeal skuamoz").
  - Büyük harf kuralı (küçük→BÜYÜK harf geçişinde böl) için kullanıcı:
    "istisna listesi yerine **sözlük** daha mantıklı." → **Karar:** ortasında
    büyük harf olan kelime YALNIZCA (a) kendisi verimizde nadirse (<5 öz)
    ve (b) iki parçası da TR/EN sözlükte varsa (≥3 öz) bölünür
    ("LaryngealSquamous" bölünür; "DergiPark", "pH", "McDonald" korunur).
    Elle istisna listesi yedek olarak kalır.
  - **Kısaltma sözlüğü** de yapılacak (Dr., Prof., Doç., vb., vd., örn., s.,
    et al., e.g., i.e. …): bu kısaltmalardan sonraki nokta cümle sonu
    sayılmaz; noktadan sonra büyük harf geliyorsa araya boşluk eklenir.
- Eşikler (5 / 3, 20 kelime) Claude'un önerisi; kullanıcı yaklaşımı onayladı,
  eşiklere yarın son kez bakılacak.

### Kullanıcının kararları (aynı gün, sonradan)
- **Anahtar kelime bölümü SİLİNMEYECEK**; yalnızca dil tespitinde
  görmezden gelinecek (dil kararını etkilemesin). Bölmede başlığına göre
  ilgili tarafa gidecek ("Anahtar Kelimeler" → TR, "Keywords" → EN).
  (Claude'un yorumu; kullanıcı teyidi bekleniyor.)
- **Tek geçiş noktası:** kullanıcı ne olduğunu sordu, sade anlatıldı
  (bütün olası kesim noktalarını deneyip "solu bir dil, sağı diğer dil"e en
  iyi uyanı seçmek; başlık kelimeleri öncelikli kesim noktası). Ekleme
  kararı kullanıcıda.
- **Excel doğrulaması iki kez:** düzeltmelerden ÖNCE ve SONRA, aynı
  örneklerde.
- **Kelime ayırma da doğrulanacak:** birleşik kelime onarımı ve büyük harf
  bölmesi için ayrı Excel sayfası (orijinal / bölünmüş / özetten kesit /
  link, E-K-H).

### Git: yanlışlıkla eklenen dosyalar (2026-10-27)
- Kullanıcının yerel commit'ine deneme/sonuç dosyaları girmişti (küçük;
  GitHub'a gitmedi). İşaretlenmiş `dil_dogrulama.xlsx` ise `.gitignore`
  yüzünden girmemişti. → Commit `git reset --mixed HEAD~1` ile geri alındı;
  `.gitignore` düzeltildi: deneme ve `sonuc_*.txt` çıktıları dışarıda,
  elle girilen araştırma verisi (`dil_dogrulama.xlsx`,
  `deney/deney_ornekleri.json`) bilerek repoda tutulacak.

### Dil temizliği 1. doğrulama sonucu (kullanıcı işaretledi)
- Etiket düzeltme %90 (45/50), iki dilli bölme **%32** (16/50), bozuk
  %100, diğer dil %98, dokunulmadı %100. Ayrıntı: `notlar/yontem.md` §4.3.
- İki dilli bölme hataları sınırda → planlanan düzeltmeler doğrulandı.
- Kullanıcı notları: bozuk sayılanların çoğu Arapça/Yunanca; bazı özetler
  "Amaç: … Yöntem: …" biçiminde (yapılandırılmış özet, özetin kendisi);
  birkaçında "özet eksik/yarım gibi" notu → link üzerinden kontrol edilecek;
  #39 Fransızca metin "diğer dil" kategorisinde H işaretlenmiş (E olmalı
  mı, kullanıcıya soruldu).

### HTML etiket hatası (kullanıcının doğrulamasından)
- "Özet yarım kalmış" notları: #30 metni "(sırasıyla p" diye kesik; makale
  sayfasında "(p <0.001, …)" devam ediyor. Sebep: HTML temizliği
  `r"<[^>]+>"` istatistikteki "<" ile ">" arasını siliyordu. → Yalnızca
  bilinen HTML etiketleri silinecek şekilde düzeltildi; eski kuralın kaç
  özette kayba yol açtığı ayrıştırma raporunda sayılıyor. Kullanıcı
  `oai_ayristir.py`'yi yeniden çalıştırmalı.
- Kullanıcı kontrolleri: #39 → E (Fransızca, "diğer dil" doğru; Excel'de
  düzeltildi), #40/#41/#94 sorun yok (#41'deki bozuk semboller makalenin
  matematik ifadeleri, sitede de öyle). Linkler LibreOffice'te açılmadı
  (Ctrl+tık gerekiyor); sonraki Excel'de adres metin olarak da yazılacak.

### Durum özeti (kullanıcıyla)
- Dil temizliğinde tek ciddi sorun: iki dilli alanların **bölünmesi** (%32
  doğru). **Tespit** iyi (yanlış bölünenlerin hemen hepsi gerçekten iki
  dilli). "Bende Türkçe, sitede İngilizce" farkı linkteki `/en/` yüzünden
  (veri hatası değil). İki dilli alanlar TR özlerin ~%1,4'ü ve azalıyor.
- Karar yolu: önce bölme düzeltmeleri → aynı 50 örnekte yeniden ölçüm;
  doğruluk ~%85–90'ı geçmezse iki dilli alanlar analizden çıkarılır. Her
  durumda "iki dilliler hariç" sağlamlık analizi yapılacak.

### HTML düzeltmesiyle yeniden ayrıştırma (kullanıcı çalıştırdı)
- Eski HTML kuralıyla metin kaybı olan öz: **7.376** (düzeltildi).
- Temizlik: etiket düzeltildi 32.264, iki dilli bölündü 27.502 parça,
  bozuk 7.870, diğer dil 3.230. Türkçe öz 667.475, İngilizce 635.918.

### Bir sonraki adım (yarın)
1. Kullanıcı: `git pull` + `toplama/oai_ayristir.py` (HTML düzeltmesiyle);
   raporun sonundaki "Eski HTML kuraliyla metin kaybi" sayısı yöntem notuna.
2. Bölme düzeltmeleri (önce anlat, sonra kodu sohbette göster): başlık
   kelimelerinde bölme ("Abstract", "Keywords", "Özet", "Anahtar
   Kelimeler"), anahtar kelimeler dil kararında görmezden gelinsin, tek
   geçiş noktası, kısaltma sözlüğü, sözlüğe dayalı büyük harf bölmesi,
   noktadan sonra boşluk. Sözlükler: `analiz/birlesik_kelime.py sozluk
   --dil tr` ve `--dil en` (kullanıcının bilgisayarında).
3. Aynı 50 iki dilli örnekte yeniden doğrulama (yeni Excel: Türkçe metne
   `/tr/` linki, adres ayrıca düz metin); kelime ayırma doğrulaması için
   ayrı sayfa.
4. Sonra: deney (ChatGPT/Claude/Gemini), ilk liste kontrolleri, dergi paneli.
5. Bekleyenler: geleneksel kalıplar kontrol listesi, Lee (2026) PDF'i,
   ESOGÜ e-postası.

## 2026-10-31 — İki dilli bölme için yerel LLM pilotu

### Literatür taraması (dil temizliği yöntemi)
- Aynı problemi (TR + EN öz aynı alanda yapışık) çözen çalışma bulunamadı.
  Yakın olanlar: Icelandic Parallel Abstracts Corpus (2021; başlık eş
  anlamlılarıyla özet sınırı), "dil bölütleme" (language segmentation;
  geçiş cezalı Viterbi), SciPar / TURNA / OpenAlex çalışması (fastText,
  langid ile dil kontrolü), Rose vd. (2025; özet temizliği, 9.000 elle
  etiketli özet). arxiv.org bu oturumda erişime kapalıydı; tam metinler
  okunmadı. `literatur.md`'ye eklenmesi kullanıcı onayı bekliyor.

### Karar: iki dilli alanları yerel LLM bölsün (kullanıcı)
- Kullanıcı önerisi: metni doğrudan modele verip ikiye böldürmek, 100
  örnekte denemek, doğruluk yüksekse tümüne uygulamak.
- Claude'un eklediği güvence: modelin parçaları orijinalle harf harf
  karşılaştırılır, kabul edilirse orijinalden kesilir (veriye LLM metni
  girmez). Kullanıcı itiraz etmedi.
- Kararlar: ayar seti (eski 50 örnek) / test seti (yeni 100) ayrı; eşik
  **98/100**; işaretleme yalnızca D/Y (kısmen yok); kontrolleri kullanıcı
  yapacak. Bilgisayar: RTX 5060 Laptop 8 GB (16 değil), 32 GB RAM; Ollama'da
  gemma4:latest, llama3.1:latest (llama3.2 kullanıcı tercih etmiyor).
- Kod: `oai_ayristir.py` iki dilli alanların orijinalini `orijinal_metin`
  olarak saklıyor (bölme kuralı değişmedi); yeni `toplama/llm_bol.py`
  (ornekle / calistir / excel / hesapla). Sahte veri ve sahte modelle test
  edildi; gerçek modelle henüz çalıştırılmadı.

### Bir sonraki adım
1. Kullanıcı: `git pull`, `oai_ayristir.py` yeniden, `llm_bol.py ornekle`.
2. Ayar setinde iki model (`calistir --set ayar`), hız ve red oranları;
   gerekirse komut düzeltilir; model seçilir.
3. Test seti → Excel → kullanıcı D/Y → `hesapla`; eşik 98/100.

### Düzeltme (aynı gün): modelin "emin" alanı kaldırıldı
- Kullanıcı: "Modele yetki vermeyelim, sadece ayırsın; doğruluğu ben
  belirleyeceğim." → Komuttan 4. kural ve JSON'dan `emin` alanı çıkarıldı.
  Tek dil döndürse bile sonuç Excel'e gider, kullanıcı işaretler. Harf harf
  kontrol (teknik güvence) kaldı.

### Ayar seti, ilk çalıştırma (kullanıcı, 52 alan)
- gemma4:latest: 43 kabul / 9 metni değiştirdi (%83 harf kontrolünden
  geçti), ~6 sn/alan. llama3.1:latest: 20 kabul / 32 değiştirdi, ~15 sn/alan
  (bir örnekte 375 sn). → gemma4 açık ara önde; llama3.1 elendi (öneri).
- Tahmini tüm veri süresi (gemma4): ~27.500 × 6 sn ≈ 46 saat (Claude'un
  hesabı; birkaç gece).
- `llm_bol.py farklar` eklendi: reddedilenlerde modelin neyi değiştirdiğini
  kelime düzeyinde gösterir (komutu düzeltmeden önce sebebi görmek için).

### v1 reddlerinin sebepleri ve komut v2 (kullanıcı: "bir deneme daha")
- gemma4 v1'in 9 reddi: 3 düzeltme (#52 "ABSRACT"→"ABSTRACT", #19 büyük
  harf, #29 kelimeyi bozan "düzeltme"), 4 silme (#5, #11, #17: alan içindeki
  makale başlıkları / "Turkish Başlık:"; #26 "Abstract" kelimesi), 2 bozuk
  karakter temizliği (#28 `\'` → `'`, #42 PDF tirelemesi `¬`).
- v2 komutuna iki kural eklendi (düzeltme yapma; hiçbir şeyi silme). v1
  kodda ve dosyalarda korunuyor.
- Önerilen ama bu denemeye girmeyen: `oai_ayristir.py`'de `\'` ve `¬`
  temizliği (kelime sıklığını da etkiliyor) — karar bekliyor.

### v2 sonucu ve sonraki yol (kullanıcı onayı: "senin dediğin gibi")
- gemma4 v2: 46/52 kabul (v1: 43). Düzelenler #11, #17, #19, #52; kalanlar
  #5, #26 (silme), #28, #42 (bozuk karakter), #29 ve yeni #23 (kopyalama
  hatası).
- Kullanıcı ücretsiz API'yi (daha güçlü model) sordu. Claude'un önerisi
  kabul edildi: önce yerel Gemma ile v3 (yalnızca sınırı sordurmak), sonra
  D/Y işaretleme; Gemma yetersizse ayar setinde Groq/Gemini karşılaştırması
  (ücretsiz sınırlar pilot için yeterli; tüm veri için haftalar sürer,
  tekrarlanabilirlik zayıf).
- Bozuk karakterler: modele değil kurala bırakıldı. Önce
  `karakter_kontrol.py` ile sayım + örnek (metne dokunmaz); kullanıcı
  "hepsini nasıl kontrol edeceğim" diye sordu → hepsi değil, tür başına 10
  rastgele örnek.

### v3 sonucu (ayar seti, gemma4)
- **51/52 kabul**, ~1,4 sn/alan (v2: 46/52, ~6 sn). Tek red #52: orijinalde
  yazım hatası "ABSRACTObjective", model "ABSTRACTObjective" yazdı →
  bulunamadı (doğru davranış: kod uydurma bir yerden kesmedi).
- Tüm iki dilli alanlar için tahmini süre: ~27.500 × 1,4 sn ≈ 11 saat (bir gece).
- Kabul ≠ doğru: sıradaki adım ayar setinin D/Y işaretlenmesi.

### v3 ayar seti elle doğrulama (kullanıcı, D/Y)
- Kabul edilen 51'den işaretlenen 50: **39 D / 11 Y → %78** (%95: 64,8–87,2).
  Tümünde (red = yanlış) 39/52 = %75. Eşik (98) çok uzakta.
- Kullanıcı notları: işaretlenmeyen 1 alanda aslında tek dil vardı (kural
  iki dilli sanmış: tespit hatası, bölme değil). 2 makale ikişer kez geçiyor
  (aynı makalede TR ve EN etiketli iki iki dilli alan → ayar 52, 50 değil).
- `llm_bol.py yanlislar` eklendi: Y ve boş satırlarda kesimin iki yanını
  gösterir (sebepleri görmek için; metne dokunmaz).
- Açık öneriler (karar bekliyor): test setinde aynı makalenin aynı metinli
  alanları bir kez sayılsın; "tek dil" çıkan alan nasıl işaretlensin.

### v3 hatalarının sebepleri ve v4 (kullanıcı: "deneyelim")
- Kullanıcı #15, #16, #18'i açtı: EN özün sonunda "Turkish Başlık: …
  Anahtar Kelimeler: …" (TR–EN–TR). 12 hata: başlık yanlış tarafta 5, çift
  dil geçişi 4, aslında tek dil 3.
- Ayrıca görüldü: `p&amp;lt; 0.01` — çok katmanlı HTML kaçışı iki kez
  çözmekle gitmiyor ("amp", "lt" sahte kelime). Öneri: değişmeyene kadar
  çöz (en fazla 5) — karar bekliyor, bozuk karakter kuralıyla birlikte.
- Kod: v4 (parça listesi), `tek_dil` kontrolü, testte tekrar ayıklama,
  `excel --onceki v3` (bölmesi v3 ile aynı satırların cevabını aktarır,
  yalnızca değişenler işaretlenir). Sahte veriyle test edildi.

## 2026-11-01 — v4 sonucu ve karar noktası

### v4 (ayar seti, gemma4)
- 27 kabul, **22 bulunamadı**, 3 tek_dil; ~8,5 sn/alan. İşaretlenenlerde
  20/27 D (%74); tümünde 20/52 (%38). → v3'ten (51 kabul, 39/50 D) belirgin
  kötü. Parça listesi istemek modeli zorladı: her parçanın başlangıcı
  aynen bulunmalı, biri bile değişirse alanın tamamı reddediliyor.
- Claude'un önerisi: LLM bölmesini burada bırakıp önceden kararlaştırılan
  yedek plana geçmek (iki dilli alanlar analiz dışı); gerekçe yöntem notunda.
  Karar kullanıcıda.

### Karar: iki dilli alanlar analiz dışı (kullanıcı: "çıkaralım, gerekirse sonradan ekleriz")
- `oai_ayristir.py`: `ilk_oz` iki dilli parçaları seçmiyor; parçalar
  `ozler`de kalıyor. Raporda yeni satır: iki dilli alan yüzünden özeti
  analiz dışı kalan makale (TR / EN). Sahte kayıtlarla test edildi.
- `llm_bol.py` ve sonuç dosyaları kayıt için repoda kalıyor (makalede
  raporlanacak doğruluklar buradan).
- Kullanıcı: `oai_ayristir.py`'yi yeniden çalıştırmalı; rapordaki yeni
  sayılar yöntem notuna girecek.
- Sırada: bozuk karakter temizliği (`karakter_kontrol.xlsx` işaretlenince)
  + çok katmanlı HTML kaçışı; sonra deney / aday listeler / dergi paneli.

### Oturum özeti (2026-10-31 / 11-01)
**İki dilli alanların bölünmesi — sonuç tablosu (ayar seti, 52 alan):**

| Yöntem | Kontrolden geçen | Elle doğru (D) | Süre/alan |
|---|---|---|---|
| Kural (1. doğrulama, 50 örnek) | — | 16/50 (%32) | — |
| gemma4 v1 (metni kopyala) | 43/52 | işaretlenmedi | ~6 sn |
| llama3.1 v1 | 20/52 | işaretlenmedi | ~15 sn |
| gemma4 v2 (+ düzeltme yapma, silme) | 46/52 | işaretlenmedi | ~6 sn |
| gemma4 v3 (yalnızca sınırın ilk 8 kelimesi) | 51/52 | **39/50 (%78)** | ~1,4 sn |
| gemma4 v4 (tüm parçaların listesi) | 27/52 | 20/27 (%74) | ~8,5 sn |

- v3 hataları: ikinci özün başlığı yanlış tarafta 5, TR–EN–TR (ör. bmj:
  "Turkish Başlık: … Anahtar Kelimeler: …") 4, aslında tek dil 3.
- Eşik %98 (veriden önce, kullanıcı). Test setine geçilmedi → **iki dilli
  alanlar analiz dışı** (ön kayıtlı yedek plan).

**Yeni / değişen dosyalar:**
- `toplama/llm_bol.py` — ornekle / calistir / farklar / excel (`--onceki`)
  / yanlislar / hesapla; komut sürümleri v1–v4 kodda korunuyor.
- `toplama/karakter_kontrol.py` — bozuk karakter sayımı + 70 örneklik
  Excel (metne dokunmaz).
- `toplama/oai_ayristir.py` — `orijinal_metin` saklanıyor; iki dilli
  parçalar `ozet_tr`/`ozet_en` olarak seçilmiyor; raporda sayılıyor.

**Bozuk karakter sayımı (1.314.493 öz):** görünmez tire 4.359 öz (%0,33),
diğer `\` 3.702 (%0,28; muhtemelen LaTeX, dokunulmayacak), `harf¬harf`
1.819 (%0,14), `\'` 1.770 (%0,13), `¬` diğer 138, `\"` 83, `harf¬ harf` 35.
Analizin kelime ayırıcısı bunları kelimeyi bölen işaret sayıyor
("bu¬lunmaktadır" → "bu" + "lunmaktadır"). Ayrıca çok katmanlı HTML
kaçışı (`p&amp;lt; 0.01`) görüldü.

**Kullanıcıda bekleyenler:**
1. `oai_ayristir.py`'yi yeniden çalıştırmak; rapordaki "iki dilli alan
   yüzünden özeti analiz dışı kalan makale" sayısı yöntem notuna.
2. `karakter_kontrol.xlsx` (70 satır) D/Y.

**Sıradaki adımlar:**
1. Bozuk karakter + çok katmanlı HTML kaçışı kuralı (`temiz()`), Excel
   sonucuna göre; kod önce sohbette gösterilecek.
2. LLM yeniden yazım deneyi (ChatGPT/Claude/Gemini), aday listelerin ilk
   kontrolleri, dergi paneli.
3. Bekleyenler (eskiden): geleneksel kalıplar kontrol listesi, Lee (2026)
   tam metni, ESOGÜ e-postası, sözlüğe dayalı büyük harf bölmesi ve
   kısaltma sözlüğü (iki dilli bölme kalktığı için öncelik düştü; birleşik
   kelime onarımı için hâlâ gerekli olabilir).

### Bozuk karakter temizliğinin gerekçesi (kullanıcı sordu) ve ölçümün genişletilmesi
- Gerekçe: analizin kelime kuralı (`[^\W\d_]+`) görünmez tireyi ve `¬`'yı
  kelime sınırı sayıyor ("bu¬lunmaktadır" → "bu" + "lunmaktadır");
  `&amp;lt;` "amp", "lt" sahte kelimeleri üretiyor. Asıl risk: bozukluk
  yıllara göre değişirse kelime sıklığında sahte eğilim.
- Düzeltme (Claude): `\'` kelime sayımını DEĞİŞTİRMİYOR (normal kesme
  işareti de kelimeyi böler); yalnızca ek çözümlemesi / deney için, öncelik
  düşük. Öncelik: görünmez tire, harf¬harf; sonra HTML kalıntısı.
- `karakter_kontrol.py`'ye eklendi: yıllara göre tablo (10.000 özde kaç
  özde) ve `html_kalinti` türü (değişmeyene kadar çözülür). Excel varsa
  yalnızca sayım yapılır; yeni tür Excel'in sonuna eklenir (ilk 70 örnek
  aynı kalır, aynı tohum).

### Bozuk karakterler — yıllara göre sonuç (kullanıcı çalıştırdı)
- HTML kalıntısı da yaygın: 4.035 öz (%0,31). Görünmez tire ve HTML
  kalıntısı eski yıllarda yoğun, 2020 sonrası neredeyse sıfır (tablo:
  `yontem.md` §4.5). → Sahte eğilim riski gerçek; temizlik gerekli.
- Excel 80 satırla yeniden oluşturuldu (70 + 10 HTML kalıntısı); kullanıcı
  işaretleyecek, sonra kural yazılacak.

### Bozuk karakter doğrulaması: örnek sayısı (kullanıcı)
- Kullanıcı: "Tür başına 10 örnek az; her grup için %95 doğruluk olacak
  şekilde ayrılsın." → n = 73 (hepsi doğruysa %95 alt sınır %95,0).
  `karakter_kontrol.py`: varsayılan 73, `--hesapla` (tür başına D/Y,
  doğruluk, Wilson aralığı). Dil sütunu ve Türkçe karakterli ekran çıktısı
  önerileri kullanıcı tarafından istenmedi.
- Kullanıcıya Excel'in nasıl okunacağı `teachers\'` örneğiyle anlatıldı;
  İngilizce örneklerin neden olduğu soruldu (EN özler de analizde).

### Yarın (kaldığımız yer)
1. Kullanıcı: `git pull`; `karakter_kontrol.py --uzerine-yaz` (73'er örnek,
   ~546 satır) → işaretleme → `--hesapla` çıktısı.
2. Kullanıcı: `oai_ayristir.py` yeniden (iki dilli alanlar analiz dışı) →
   rapordaki "iki dilli alan yüzünden özeti analiz dışı kalan makale" sayısı.
3. Claude: doğrulama sonucuna göre `temiz()`'e karakter kuralı (görünmez
   tire, harf¬harf, HTML kalıntısı, `\'`); kod önce sohbette.
4. Sonra: LLM deneyi, aday listeler, dergi paneli.

## 2026-11-03 — Bozuk karakter doğrulaması: sadeleştirme

- Kullanıcı 73'er örnekli Excel'i (546 satır) oluşturdu, işaretlemeye
  başladı. Gözlemler: `bag\'in` sitede de aynı (hata DergiPark kaydında);
  Excel her özetten yalnızca ilk işareti gösteriyor (gerçek kural hepsini
  düzeltir — açıklandı); `Schr\"{o}dinger`, `Szeg\"{o}` LaTeX harf kodu,
  düzeltme bozuyor → Y.
- Claude: `\'` / `\"` kelime sayımını değiştirmiyor (tablo ile gösterildi).
- **Karar (kullanıcı):** "Sadece harfleri alacağız, bu düzeltmeyle zaman
  kaybetmeyelim, tamamen silin, plana sadık kalalım." → `karakter_kontrol.py`
  türleri 4'e indi (görünmez tire, harf¬harf, harf¬ harf, HTML kalıntısı);
  mevcut Excel'den çıkarılan türlerin satırları siliniyor, diğer işaretler
  korunuyor (sahte Excel ile test edildi). İşaretlenecek: 254 satır.

### Bozuk karakter doğrulaması sonucu ve kural
- `--hesapla`: 244 işaretli satırın hepsi D (görünmez tire 73/73, harf¬ harf
  35/35, HTML 71/71 + 2 boş, harf¬harf 65/65 + 8 boş). Boşların sebebi
  kullanıcıya soruldu.
- Kural `temiz()`'e yazıldı (HTML değişmeyene kadar, görünmez tire,
  harf¬harf); örneklerle test edildi (`¬p`, `\'`, LaTeX, `p&lt;0,05`
  korunuyor). Kullanıcı `oai_ayristir.py`'yi yeniden çalıştıracak; sonra
  `karakter_kontrol.py` ile kalan sayılar kontrol edilecek.
- **Kullanıcı bir sorun buldu (aynı gün):** `öğretme[görünmez tire]öğrenme
  süreci` → kural `öğretmeöğrenme` yapıyor. Burada görünmez tire gerçek bir
  kısa çizginin yerine geçmiş (birleşik terim "öğretme-öğrenme"); silmek iki
  kelimeyi birleştiriyor. Düzeltmeden önce kelime kuralı zaten doğru
  sayıyordu (`öğretme`, `öğrenme`). Kullanıcı satırı "d" işaretlemişti →
  Y olmalı. Görünmez tire satırları bu gözle yeniden gözden geçirilecek;
  sayıya göre karar (kabul / sözlüğe dayalı kural). Kullanıcı karar
  verilene kadar `oai_ayristir.py`'yi çalıştırmayacak.
- **Gözden geçirme sonrası `--hesapla` (kullanıcı):** harf¬harf 73/73
  (%95,0–100), harf¬ harf 35/35 (tamamı), görünmez tire **72/73** (%98,6;
  %95: 92,6–99,8; tek Y: `öğretme[görünmez tire]öğrenme` birleşik terim),
  HTML kalıntısı 71/71 (2 boş). Claude'un önerisi: görünmez tire kuralı
  olduğu gibi kalsın, sınır makalede raporlansın (karar kullanıcıda).
- Yan bulgular (plan dışı, yalnızca not): kodlama bozukluğu
  (`2008â"2009`, uzun tire yerine), OCR bozuk metin ("Kitap Oç :ana
  bölümden nle'ydana ııe! mi}tir"); eski bozuk metin kuralına takılmıyor
  (Latin harfli). Sıklık ileride ölçülebilir.
- Kullanıcı: "Ya daha çok varsa?" → (Claude) 1/73 için %95 üst sınır %7,4;
  en kötü durumda ~320 öz (%0,02). Kullanıcı ek kontrol istedi: **yalnızca
  Türkçe özlerden** görünmez tire seti. `karakter_kontrol.py`'ye `--dil`,
  `--tur`, `--haric` (ilk Excel'deki makaleler tekrar alınmaz) ve
  "birleşen parçalar" sütunu (`öğretme | öğrenme → öğretmeöğrenme`)
  eklendi; çıktı ayrı dosya `karakter_kontrol_tr.xlsx` (73 örnek).

### Türkçe görünmez tire seti (kullanıcı işaretledi, `karakter_kontrol_tr.xlsx`)
- 73 Türkçe örnek: 68 D, 3 Y, 2 boş. Claude'un satır satır incelemesi:
  - **İki ayrı kelimenin birleşmesi (öğretme-öğrenme türü): 0/73.**
  - **Görünmez tire + boşluk: 8/73 (~%11)** — `BELİRTİ[gt] LEN`, `tem[gt]
    poya`, `çağ[gt] daş`, `neden[gt] le`, `ara[gt] sında`, `uy[gt] gun`,
    `öldü[gt] rülmesi`, `kolaylaş[gt] tırmak`. Mevcut kural boşluğu
    bırakıyor, kelime bölük kalıyor (kullanıcı kısmen Y, kısmen D + not
    işaretledi). Öneri: `¬` kuralı gibi görünmez tire + arkasındaki boşluk
    birlikte silinsin (harf arasındaysa).
  - Diğer notlar önceden var olan boşluk kaybı (`analizininyapılması`,
    `konularınıhaber`, `önlemekamacıyla`, `katkılaryaptı`, `yarısından
    itibarenönemli`) ve OCR bozukluğu — görünmez tireden bağımsız.
- Kullanıcı önerisi: **Zemberek** ile karar (görünmez tirede birleşik hal
  bir kelimeyse birleştir, iki kelimeyse ayır) ve boşluk kaybını ayırmak
  için de kullanmak. Tartışıldı (aşağıdaki karar bekliyor).
- **Karar (kullanıcı: "dediklerini yapalım"):** görünmez tire + boşluk
  kuralı eklendi (`YUMUSAK_TIRE_HARF`), kullanıcının 8 örneği + çoklu
  görünmez tire + `¬` örnekleriyle test edildi. Zemberek görünmez tire için
  kullanılmayacak; boşluk kaybı onarımında doğrulamadan sonra
  değerlendirilecek (`yontem.md` §5).
- Sırada (kullanıcı): `git pull` → `oai_ayristir.py` → `karakter_kontrol.py`
  (kalan ~0 olmalı) → `analiz/birlesik_kelime.py sozluk/rapor --dil tr`.

## 2026-11-04 — Yeniden ayrıştırma ve birleşik kelime raporu

- `oai_ayristir.py` (kullanıcı): bozuk karakter temizliği — harf¬harf 3.662,
  görünmez tire 10.754, HTML >2 kat 11.810 metin (tüm dc alanları).
  `karakter_kontrol.py` dört tür için **0** → temizlik tam.
- İki dilli alan yüzünden özeti analiz dışı kalan makale: **TR 11.134,
  EN 11.634**.
- `birlesik_kelime.py sozluk/rapor --dil tr`: onarım kuralı aşırı bölüyor
  (en sık 40 onarımın ~26'sı yanlış, ör. `verilerde → veriler + de`).
  Sözlük oluşturulunca TÜM analiz betikleri bu onarımı otomatik uyguluyor
  → kullanıcıya sözlük dosyasını devre dışı bırakması söylendi (önceki
  analizlerde sözlük yoktu, etkilenmedi). Kullanıcının Zemberek fikri
  artık gerekli: tasarım onaya sunulacak.
- Kullanıcı tez reposu `Simya00/TR-LLM-Analiz`'i oturuma ekletti (salt
  okuma). Orada: `tdk_sozluk_maddeleri.txt` (TDK Güncel Türkçe Sözlük 12.
  baskı madde başları, 97.823 madde; MIT lisanslı, github.com/ogun/
  guncel-turkce-sozluk), `tr_50k.txt` (hermitdave FrequencyWords sıklık
  listesi), Zemberek geçerlilik fonksiyonu ve önbelleği. TDK'de madde başı
  olarak: `küçükbaş`, `sözde`, `alanya`, `veri`, `göre`, iki kelimelik
  `okul öncesi` (çekimli biçimler yok: `verilerde` yok).
- Kullanıcı kararı: nadir kelimeler ek Zemberek kontrolünden geçsin,
  Zemberek onay verirse bölünsün; TR-LLM-Analiz'deki sözlük ek kontrol
  olsun; **son kontrolü kullanıcı yapacak.** Tasarım onaya sunuldu.
- Kod (kullanıcı: "dediklerini deneyelim"): `kelime_siklik.py` artık
  yalnızca onaylı listeyle bölüyor; `birlesik_kelime.py` → `zemberek`,
  `hesapla`, `onayla`. TDK dosyası `analiz/kaynaklar/`'a kopyalandı (tez
  reposu değişmedi: `git status` boş). Sahte Zemberek ile test: verilerde,
  göreve, ölçeğine, bağlamındaki (Zemberek), alanya, küçükbaş, sözde (TDK)
  bölünmedi; buaraştırmanın, ileilgili, birşekilde (Zemberek), okulöncesi
  (TDK iki kelime) bölündü.
- Kullanıcı: Zemberek tez ortamında, oraya bir şey kurmak istemiyor →
  `zemberek` komutu Excel yazmıyor; örnekleri `birlesik_ornek_tr.json`'a
  yazıyor, Excel'i normal python ile `excel` komutu oluşturuyor. Önerilen:
  bu projenin kendi `analiz/zemberek_kur.sh` ile ayrı ortam (tezden bağımsız).

## 2026-11-05 — Zemberek kontrolü ilk çalıştırma (kullanıcı)
- Projeye ayrı Zemberek ortamı kuruldu (`analiz/zemberek_env`, tezden
  bağımsız). `birlesik_kelime.py zemberek --dil tr` (2015–2026 TR özler):
  **940.056 farklı aday** (sıklık kuralının bölmek istediği kelime).
  | gerekçe | farklı kelime | geçiş (özet) |
  |---|---|---|
  | Zemberek parçaları tanıyor → BÖL | 545.480 | 933.096 |
  | Zemberek tamamını tanıyor → bölme | 206.225 | 817.916 |
  | onay yok → bölme | 177.013 | 227.580 |
  | TDK madde başı → bölme | 9.795 | 67.479 |
  | TDK iki kelimelik madde → BÖL | 1.543 | 11.310 |
- Not (Claude): bölünecek grup çok büyük ve çoğu tek geçişli kelime;
  gerçek yapışmalar çoğunlukla tekildir (her kombinasyon farklı), ama
  Zemberek'in tanımadığı terim/yabancı kelimelerin de bu gruba düşme riski
  var. Doğruluk yalnızca kullanıcının Excel kontrolüyle bilinecek.

### Birleşik kelime Excel'i — ilk işaretleme (kullanıcı, kısmi)
- **bol grubu: 72 işaretli, 42 D / 30 Y (%58)** → mevcut kural kabul
  edilemez. Claude'un sınıflandırması (30 Y):
  - **A. Yapışma gerçek ama bölme noktası yanlış (19):** kural parçaları en
    sık kelimelerden seçip 3'e bölüyor: `modelinegöre → modeli+ne+göre`
    (doğrusu modeline+göre), `şirketineait`, `literatürdenfarklı`,
    `makaledetanrı`, `içindeortalaması`, `amacıgütmeden`,
    `mektebindenmezun`, `balıkçılığınüzerinde`, `bitkiailesine`,
    `inciçiftine`…
  - **B. Aslında tek kelime, Zemberek bilmiyor (11):** terim/yabancı/eski
    yazım/OCR: `hautbois → ha+ut+bois`, `eritemin`, `mikrokarsinom`,
    `positum`, `cerge`, `lanns`, `nushiye`, `payini` (payını), `barsakla`,
    `habishanelere`, `amfitiyatronuntarih` (amfitiyatro TDK'de yok,
    "amfiteatr" var).
- **bolme grubu:** 6 Y, ama açıklamalar (gelmişler, müzelik, değiştirmese…)
  kelimenin tek kelime olduğunu söylüyor → soru kafa karıştırıcı; büyük
  olasılıkla D kastedildi. Ayrıca "onay yok" grubunda gerçek yapışmalar
  kaçmış (`vergidenetimlerinin`, `şiirinindili`, `deklinisyen`) ve
  Zemberek'in tanıdığı sık bir yapışma var: `yeralan` (586 özet).
- Yan bulgu: `gö̈revleri` — birleştirici iki nokta (U+0308) kelimeyi bölüyor.
- v2 kuralları yazıldı (kullanıcı onayı). Bu ortama projenin Zemberek'i
  kuruldu (`analiz/zemberek_env`, gitignore'da). `karsilastir` komutu
  eklendi; kullanıcının 146 satırı gerçek Zemberek ve "her parça sık"
  varsayımıyla tekrar oynatıldı (sonuç `yontem.md` §5). Beyaz listeye Claude
  2 kök ekledi (takson, orbita; testte görülen `tak + sonunda`, `orbit +
  adaki` riskleri) — kullanıcı onayı bekliyor.
- **v2 `karsilastir` (kullanıcı, gerçek sözlük + Zemberek), işaretli 72
  "bol" satırı:** D verilen 42'nin 41'i aynı (kayıp: 3 parçalı
  `akreditasyon…`); yanlış yerden bölünmüş 19'un 17'si artık doğru yerden
  (`modeline + göre`, `şirketine + ait`…), 2'si bölünmüyor
  (`mevsimsellikten…`, `mektebinden…`: güvenli kaçırma); tek kelime 11'in
  10'u bölünmüyor, 1 hata `habishanelere → habis + hanelere` (hapishanenin
  eski yazımı) → beyaz listeye `habishane` eklendi. Claude'un sayımı:
  ~68/72 doğru karar, yanlış bölme 1/72. "bolme" grubunda da gerçek
  yapışmalar yakalanıyor (`vergi + denetimlerinin`, `şiirinin + dili`,
  `yapılarındaki + iznik`, `yer + alan`).

### Birleşik kelime v2 doğrulaması (kullanıcı, `birlesik_kontrol_tr.xlsx`, T/B)
- **bol (bölünen) grubu: 70/73 doğru = %95,9 (%95 Wilson 88,6–98,6).**
  Yanlış bölmeler: `cihanzâde → cihan + zâde` (soyadı), `bankya → bank + ya`
  (yer adı), `habitatda → habitat + da` (yazım hatalı tek kelime).
  (v1: %58.)
- **bolme grubu: 70/72 doğru = %97,2 (90,4–99,2)**, 1 boş. Kaçırılan 2
  yapışma (`muradıntebliği`, `çıkarsamalardabulunulmuştur`): parçalar <30
  özet; bölünmeden kalıyor (zararsız).
- **Yeni bulgu:** `Tü⟦rkçeye⟧` (13 özette "rkçeye" ayrı kelime): "ü" büyük
  olasılıkla ayrıştırılmış biçimde (u + birleştirici iki nokta, Unicode NFD);
  kelime kuralı birleştirici işareti harf saymadığı için kelimeyi bölüyor.
  Öneri: `temiz()`'de Unicode NFC normalleştirmesi (önce ölçüm).
- Kullanıcı: "bir tarama daha yapsak?" → evet, yalnızca bölünen grup, 73
  yeni kelime, kurallar dondurulmuş. `ek_tur` ve çoklu `hesapla` eklendi,
  sahte veriyle test edildi (önceki kelimeler hariç tutuldu, iki dosya
  doğru birleştirildi).
- **2. tur sonucu:** 72/73; iki tur birleşik bölünen 142/146 = %97,3
  (93,2–98,9). Kullanıcıya onay (`onayla`) ve beyaz liste eklemeleri
  soruldu.
- Kullanıcı: "tamam başlayalım". Beyaz listeye 1. turun 3 hatası eklendi
  (cihanzâde, bankya, habitat; "doğrulama SONRASI" notuyla). 2. turdaki
  hatalı kelime kullanıcıdan bekleniyor.
- `karakter_kontrol.py`'ye ölçüm türü `birlestirici_isaret` eklendi: harf +
  ayrı birleştirici işaret (U+0300–036F). Önerilen düzeltme NFC; test:
  `Türkçeye → Türkçeye` düzeliyor, `gö̈revleri` (zaten
  noktalı harfe fazladan işaret) NFC ile DÜZELMİYOR → ayrı alt tür, ölçüme
  göre karar.
- `onayla` çalıştırıldı: **546.522 onaylı bölme** — birleşik kelime onarımı
  analizde AÇIK. (Sayılar `yontem.md` §5.)
- Birleştirici işaret ölçümü (kullanıcı): 7.725 öz (%0,59), 151.538 işaret;
  yıllara göre artıyor (2010: 22,9 → 2018–2026: 64–86 / 10.000). Ayrıntı
  `yontem.md` §4.6. NFC önerildi; 73 örnek kullanıcıda.
- Kullanıcı: NFC gerekli mi? → (Claude) ana sonuçlara etkisi küçük
  (yıllar arası fark ~binde 1), maliyeti tek satır, standart uygulama.
  Kullanıcı: "ne kadar gerekliyse o kadar kontrol edelim, tam olsun." →
  NFC `temiz()`'e eklendi; `nfc_sonrasi_isaret` ölçümü eklendi (test:
  `Tu+¨rkçeye → Türkçeye`, `çalışma` düzeliyor; `gö+¨+¨revleri` NFC sonrası
  kalan işaret olarak yakalanıyor).
- NFC sonrası kalan işaret örnekleri (kullanıcı inceledi): çoğu meşru
  (X̄ ortalama, transliterasyon alt çizgileri `dj̲ihād`, `Os̠māniyye`) →
  dokunulmayacak. Gerçek bozukluk: fazladan noktalı i (`Ni̇ghti̇ngale`,
  muhtemel kaynak: İ'nin yanlış küçültülmesi → `i̇`). Türkçede de kelime
  bölebilir (`İSTANBUL → i̇stanbul`) → yalnızca TR'de sayılacak.
- Kullanıcı: "çoğu İngilizce, İngilizceyi hiç dahil etmeyebiliriz." →
  (Claude, danışman görüşü) EN özler pozitif kontrol (bilinen işaretçiler,
  ör. "delve") ve iki dilli karşılaştırma için tutulsun; ek temizlik
  yapılmasın, kalan sorunlar sınırlılık listesine. Kullanıcı: "haklısın".
  **Karar: EN kalıyor, ikincil rolde, ek temizlik yok.**

**Yarın (2026-11-06) yapılacaklar:**
1. `karakter_kontrol.py`'ye dar sayım türü: `i` + U+0307 (yalnızca `--dil tr`);
   önce kod sohbette gösterilecek. Az → sınırlılık; çok → tek dar kural
   (kullanıcı karar verir).
2. `nfc_sonrasi_isaret` sayım çıktısı kullanıcıdan alınacak.
3. Bekleyen onaylar: 2. turdaki hatalı bölünen kelime (beyaz liste);
   `takson`, `orbita` beyaz liste eklemeleri.
4. `yontem.md`'ye "Bilinen sınırlılıklar" listesi (OCR bozukluğu, mojibake,
   kalan birleştirici işaretler, EN birleşik onarımı kapalı, iki dilli
   alanlar dışarıda, 3 parçalı yapışmalar bölünmüyor).
5. **Veri dondurma:** `oai_ayristir.py` (NFC uygulanır) → `birlesik_kelime.py
   sozluk/zemberek/onayla --dil tr` → yeni sayılar kaydedilir.
6. Dondurmadan sonra ana analize geçiş (aday listeler, LLM yeniden yazım
   deneyi, dergi paneli).
- (Akşam, ek) Kullanıcı onayları: `takson`, `orbita` beyaz listede onaylandı;
  "Bilinen sınırlılıklar" `yontem.md` §10'a yazıldı. `hekimliğininde`
  ("diş hekimliğinin de birçok alanında") yeniden incelendi, bölme doğru
  sayıldı → birleşik kelime bölünen grup **143/146 = %97,9 (94,1–99,3)**.
- Noktalı i: tezdeki `turkce_kucuk_harf` çözümü Türkçe tarafta zaten
  kullanılıyor; İngilizce tarafta `.lower()` hatası bulundu ("İstanbul" →
  `i` + `stanbul`) ve düzeltildi (onaylı). Kaynaktan bozuk gelen `i̇` için
  `fazla_noktali_i` sayım türü eklendi (test: `Ni̇ghti̇ngale` → 2 eşleşme,
  `İstanbul`/`çalışma` → 0). Sayım yarın kullanıcıda.

## 2026-11-07

- `fazla_noktali_i` sayımı: kullanıcı `--hesapla` ile çalıştırdı (eski
  Excel'in doğruluk tablosu çıktı, sayım değil; Claude'un komut hatası).
  Doğru komut verildi (`--hesapla` olmadan, yeni `--cikti`); sonuç bekleniyor.
  Kullanıcının yerel depo yolu: `~/Desktop/dergipark-llm-izi/dergipark-llm-izi`.
- **Makale planı** (Claude'un tahmini, haftada 3 × 2 saat): 9 aşama, ~23–27
  oturum → ilk taslak Aralık sonu/Ocak başı, gönderim Ocak 2027 ikinci yarısı.
  Riskler: LLM deneyi süresi, beklenmedik bulgular, danışman dönüşü, kapsam
  genişlemesi (ESOGÜ verisi ikinci makaleye önerildi). Kullanıcıdan bekleyen:
  haftalık süre, hedef dergi.
- **Karar (kullanıcı): LLM yeniden yazım deneyi API ile.** OpenAI (5 $ kredi
  yeterli; Claude'un kaba hesabı model başına ~200–300 bin token), Gemini
  ücretsiz katman, Claude için kullanıcının tez için alacağı API anahtarı.
  Varsayılanlar (Claude'un önerisi, uygulandı): istek başına 1 özet, sıcaklık
  varsayılan, komut değişmez, 1 tekrar.
- `deney/api_yeniden_yaz.py` yazıldı: anahtar ortam değişkeninden, model adı
  `--model` ile (kodda yok), `--kuru` / `--sinir`, 429/5xx'te bekleyip tekrar,
  kesilmiş cevap kaydedilmez, ham cevaplar `api_ham_<alan>.jsonl`. Sahte
  cevaplarla test edildi (dolu örnek atlandı, kesilmiş cevap kaydedilmedi,
  Gemini düşünce parçası ayıklandı).

## 2026-11-10

- Noktalı i sayımı (kullanıcı, TR): `fazla_noktali_i` 50 öz / 162 kez;
  `nfc_sonrasi_isaret` 779 öz / 1.704 (2022 sonrası artmıyor). Ayrıntı
  `yontem.md` §10.1.
- Karar (kullanıcı): "i + U+0307 → i" kuralı TR ve EN için `temiz()`'e
  eklendi (NFC'den önce; test: `Ni̇ghti̇ngale → Nightingale`, `İSTANBUL`,
  `Türkçe`, `çalışma` değişmiyor, `i + nokta + ´ → í` tek karakter).
  Kullanıcı: "çok etkisi yok ama yine de 50 tanesine bakalım" → tüm vakalar
  Excel'de kontrol edilecek.
- Sıradaki: kontrol → veriyi dondurma → `deney_hazirla.py` → API deneyi.
- **Fazla noktalı i doğrulaması (kullanıcı, `karakter_kontrol_fazla_i.xlsx`,
  TR + EN, tüm vakalar: 64 öz):** 62 D, 0 Y, 2 boş → **62/62 = %100
  (%95 Wilson 94,2–100)**. Kullanıcı sorusu: Excel'de yalnızca ⟦ ⟧ içindeki
  vaka düzeltilmiş görünüyor → Claude: Excel her özetten tek vaka gösterir;
  `temiz()` `replace` ile hepsini düzeltir (test: `verimli̇`, `di̇hi̇droklorürün`
  → kalan fazla nokta 0).
- Fazla noktalı i: kullanıcı "boş yok, hepsi D" → 64/64 (Excel'deki 2 boş
  büyük olasılıkla kaydedilmeden hesaplandı).
- **VERİ DONDURULDU** (kullanıcının bilgisayarında): `oai_ayristir.py` →
  `sozluk` → (önce atlanan, sonra çalıştırılan) `zemberek` → `onayla`.
  **546.421 onaylı bölme.** Bütün sayılar `yontem.md` §5.1. Zemberek proje
  ortamıyla (`analiz/zemberek_env`) çalıştı; tez ortamına dokunulmadı.
- **1. aşama bitti.** Sıradaki: `deney_hazirla.py` → API anahtarları ve model
  adları → API deneyi.
- Kullanıcı: "Bana hiçbir şeyi açıklamıyorsun." → Büyük resim (6 aşama)
  ve aşırı kelime yöntemi örnekle anlatıldı. Bundan sonra her adımda: ne,
  neden, ne göreceğiz.
- Bütçe: Claude API'de 5 $ kredi var; ChatGPT için bu ay bütçe yok.
  Kullanıcı: ChatGPT en gereklisi (Claude: katılıyorum, kaynakla
  desteklenmeli). **Karar (kullanıcı): LLM deneyi gelecek aya ertelendi**;
  OpenAI API anahtarı o zaman alınacak, üç model aynı koşulda (API).
  Ücretsiz ChatGPT web yalnızca yedek (sessizce küçük modele geçebiliyor →
  sürüm raporlanamaz).
- Sıradaki: ana analiz (kelime sayımı → aşırı kullanım), LLM gerektirmiyor.

## 2026-11-11

- Kullanıcı sorusu: kelime sayımı ekran kartı kullanıyor mu? → Hayır
  (yalnızca CPU/RAM/disk).
- Kullanıcı isteği: sonuçları görselleştiren pandas kodu →
  `analiz/gorsellestir.py` (yalnızca okur, hesap değiştirmez):
  `egilim` (kelime başına küçük panel: gerçekleşen oran, Kobak vd.
  karşı-olgusalı, ChatGPT çizgisi; varsayılan 2015–2025, 2026 eksik yıl
  olduğu için dışarıda; paneller hedef yıldaki farka göre sıralı) ve `asiri`
  (hedef yılda en çok artan N kelime: beklenen q ile gerçekleşen p noktaları).
  Sahte veriyle test edildi (grafik çıktısı kontrol edildi). Gerçek veri
  kullanıcının `kelime_siklik.py` çalıştırmasını bekliyor.
- Kullanıcı: "histogram grafiği de olsun" → `gorsellestir.py dagilim`:
  hedef yılda ≥30 özette geçen tüm kelimelerin oran (p/q) dağılımı, log2
  x ekseni (×1 = değişim yok), log y ekseni (kuyruk görünsün); `--liste`
  ile aday listedeki kelimeler alt kenarda turuncu çizgilerle; ekrana liste
  medyanı ve tüm kelimelerin yüzde kaçının ondan büyük olduğu yazılır.
  Kutu sayısı 60 (Claude'un seçimi). Sahte veriyle test edildi.
- **İLK GERÇEK SONUÇ** (kullanıcı, `asiri_kullanim.py --dil tr --hedef 2024`,
  taban 2021–2022, ≥30 özet):
  - Farka göre: sunum fiilleri belirgin: göstermektedir ×1,64,
    amaçlamaktadır ×1,81, (ortaya) koymaktadır ×2,68, sunmaktadır ×2,25,
    vurgulamaktadır ×6,94 (%0,37 → %3,42), incelemektedir ×2,76; ayrıca
    kritik ×2,63, kapsamlı ×1,95, rol ×1,68, önemini ×2,09, teşvik ×2,40,
    katkıda ×1,88, etkilerini ×2,11.
  - Kata göre: vurgulamakta ×24,6, vurguluyor ×39,8, içgörüler ×19,3,
    şekillendirmedeki, perspektiflerini, kesişiminde, boşluklarını,
    oynayabileceğini, artırabileceğini… (İngilizce LLM kalıplarının
    çevirisi gibi). Konu kelimeleri: chatgpt, gpt, gemini, yapay, deprem*,
    hamas, gazze, filistinli, afetin. `r²` belirteç yan etkisi olabilir.
  - **Dikkat (Claude):** çok sık işlev kelimeleri de artmış (için ×1,05,
    çalışma, önemli, gibi, ortaya, ayrıca: +2–6 puan) → özetler
    uzamış olabilir; uzunluk artışı her kelimenin "geçme" olasılığını
    yükseltir. Yıllara göre özet uzunluğu kontrolü önerildi.
- Kullanıcı: "Kobak vd. ne yaptı, biz ne yapıyoruz?" → Kobak vd. kodu
  okundu, parametreler `literatur.md`'ye yazıldı; benzerlik/farklar ve
  özgün katkılar (Türkçe biçimbilim/ek analizi, ön kayıtlı liste, yeniden
  yazım deneyi, doğrulanmış temizlik, dergi paneli, iki dilli karşılaştırma)
  anlatıldı; Lee (2026) uyarısı tekrarlandı.
- **Karar (kullanıcı): uzunluk filtresi ve aşırı kelime kuralı Kobak vd.
  ile birebir aynı** ("İngilizce özetlerde tam uyum"). Kod: `kelime_siklik`
  (`analize_girer`, 250–4000 karakter; n=1'de tüm kelimeler tutulur),
  `asiri_kullanim` (yumuşatma, p ≥ 1e-4, Kobak kuralı, `asiri` sütunu),
  `ozet_uzunluk.py` (yeni), `gorsellestir asiri` yalnızca aşırı kelimeler.
  Sahte veriyle test edildi (atılan kısa/uzun sayıları doğru; sabit
  kelime aşırı sayılmadı, artan sayıldı; eşik değerleri ×2/×1,68/×1,41).
- Kullanıcı yeniden çalıştıracak: `ozet_uzunluk.py` → `kelime_siklik.py`
  → `asiri_kullanim.py` (önceki sonuç filtresizdi, geçersiz).
- Karar (kullanıcı): her sonuç hem Kobak kuralıyla hem ≥30 özet sağlamlık
  filtresiyle raporlanacak → `asiri_kullanim.py --saglamlik 30` (varsayılan).
- **Özet uzunluğu (kullanıcı, TR, filtre sonrası):** ortalama kelime
  2015: 130 → 2019: 154 → 2022: 166 → 2023: 170 → 2024: 173 → 2025: 178
  (2026 kısmi: 186). Yılda ~3,5–4,5 kelime, düzenli; 2023'te kırılma yok.
  Filtre yılda %0,9–3,8 özeti atıyor (çoğu kısa).
- **Kobak kuralıyla 2024 (TR):** 63.643 kelime hesaba girdi; **5.846 aşırı**
  (δ > 0,01: 103); **≥30 özet: 1.254**. Kata göre listenin çoğu ≤30 özetli
  nadir kelime (çalgılarının, icracılara, hukuksuz…: büyük olasılıkla tek
  dergi/sayı etkisi) → küçük veride Kobak kuralı çok fazla rastlantısal
  aşırı kelime üretiyor; asıl karşılaştırma yıllar arası.
- `yillara_gore_asiri.py` yazıldı (Kobak Şekil 2 karşılığı: her T için taban
  T−2; yıl başına aşırı / ≥30 / δ>0,01 sayısı; tüm aşırı kelimeler
  `asiri_kelimeler_<dil>.tsv` → elle içerik/üslup işaretleme girdisi).
  `asiri_kullanim.asiri_hesapla` fonksiyona ayrıldı. Sahte veriyle test.
- **ANA SONUÇ (ilk hali; kullanıcı, `yillara_gore_asiri.py --dil tr`, her T
  için taban T−2, Kobak kuralı):**

  | yıl | özet | aşırı | ≥30 özet | δ>0,01 |
  |---|---|---|---|---|
  | 2018 | 30.649 | 9.055 | 866 | 56 |
  | 2019 | 34.614 | 7.630 | 862 | 43 |
  | 2020 | 41.572 | 6.228 | 751 | 11 |
  | 2021 | 45.700 | 5.535 | 802 | 25 |
  | 2022 | 45.968 | 5.431 | 487 | 5 |
  | 2023 | 45.763 | 5.615 | 554 | 7 |
  | 2024 | 48.461 | 5.846 | 1.254 | 103 |
  | 2025 | 53.668 | 7.109 | 2.789 | 215 |

  Yorum (Claude): ham "aşırı" sayısı gürültü (küçük veri; özet sayısı
  azaldıkça artıyor) → anlamsız. ≥30 ve δ>0,01 sütunları net: 2022–2023
  en düşük (487/554; 5/7), 2024'te sıçrama (1.254; 103), 2025'te daha büyük
  (2.789; 215). 2023'te etki yok → yayın gecikmesi; Lee (2026) Korece ile
  aynı zamanlama. 2018–2019 δ>0,01 (56/43) beklenenden yüksek → dergi
  karışımı değişimi olabilir; dergi paneliyle kontrol edilecek. 42.876
  farklı aşırı kelime (gürültü dahil) → işaretleme için daraltma gerekli.
- Kullanıcıya sade anlatım (okul örneği): 2022–2023'te çok artan (δ>0,01)
  kelime 5–7, 2024'te 103, 2025'te 215; 2023'te yayın gecikmesi.
  Kullanıcı: "heyecanlandım, bir şey bulduk galiba." → Claude: hakemin üç
  sorusu kaldı (önceki yıllar ✔ bugün cevaplandı; dergi karışımı; içerik mi
  üslup mu).

**Yarın (2026-11-12) yapılacaklar:**
1. **Elle işaretleme Excel'i:** herhangi bir yılda δ > 0,01 olan kelimeler
   (~400), her biri için arttığı yıllar, p/q değerleri ve örnek cümle;
   kullanıcı Ü / İ / B işaretler. (Claude önce kodu gösterip açıklar.)
2. **Dergi paneli kontrolü:** `dergi_paneli.py` (2021–2025 her yıl ≥5
   makale) → `kelime_siklik.py --dergiler` → `yillara_gore_asiri.py`
   aynı tablo; özellikle 2018–2019'daki yüksek δ>0,01 (56/43) dergi
   karışımından mı?
3. **Ön kayıtlı liste sonucu:** `liste_kontrol.py` / `gorsellestir.py
   egilim --liste aday_liste_tr.txt` + `dagilim` histogramı; 54 adayın
   kaçı aşırı çıktı.
4. **İlk grafikler:** eğilim panelleri (vurgulamaktadır, kritik, kapsamlı,
   içgörüler…), yıllara göre aşırı kelime sayısı grafiği (yeni; Kobak
   Şekil 2 gibi — önce anlatılacak).
5. Sonra: alt sınır (`alt_sinir.py`, üslup kelimeleriyle), İngilizce
   özetlerde aynı zincir (pozitif kontrol), ek analizi (Zemberek).
6. Bekleyen: LLM deneyi gelecek ay (OpenAI API), Lee (2026) tam metni,
   Türkçe için önceki çalışma taraması.

## 2026-11-12

- Kullanıcı: "başlayalım" (elle işaretleme). `analiz/isaretleme.py`:
  - `excel`: 2018–2025'ten birinde Kobak kuralıyla aşırı VE δ > 0,01 olan
    kelimeler (Claude'un önerisi; dünkü tabloya göre birleşimi ~400 bekleniyor).
    Her kelimeye, aşırı çıktığı yılların özetlerinden rastgele 2 örnek cümle
    (rezervuar örnekleme, tohum 20261112). **Kör işaretleme** (Claude'un
    önerisi): "isaretleme" sayfasında yalnızca kelime + örnekler, rastgele
    sırada; yıllar/δ ayrı "bilgi" sayfasında. Etiket Ü / İ / B (açılır liste).
  - `hesapla`: her yıl δ > 0,01 kelimelerin Ü/İ/B sayısı ve üslup yüzdesi
    (Ü / (Ü + İ), B hariç); Ü kelimeleri `uslup_kelimeleri_<dil>.txt`
    (alt sınır için).
  - Sahte veriyle test edildi.
  - Fark edilen eski zayıflık: tamamı büyük harf ve Türkçeye özgü harf
    (ÇĞİÖŞÜ) içermeyen kelime İngilizce kısaltma sayılıp `.lower()` ile
    küçültülüyor → "VURGULAMAKTADIR" → `vurgulamaktadir` (ı yerine i).
    Özetlerde büyük harfli Türkçe kelime nadir; sınırlılık adayı, ölçülebilir.
- Kullanıcı: "etkilerini ve etkiler iki ayrı kelime sayılmış." → Claude:
  biçim düzeyinde sayım bilerek (Kobak vd. de böyle; biçim ayrıca bilgi
  taşıyor), ama bir kökün artışı biçimlere dağılıp eşik altında kalabilir.
  Öneri: kök düzeyinde (Zemberek) ek analiz, Kobak'ın lemmatize sürümü gibi.
  **Kullanıcı kararsız: "şimdilik bu şekilde bakalım."** → AÇIK SORU; elle
  işaretlemeden sonra yeniden değerlendirilecek. İşaretlemede her biçim ayrı
  etiketlenir; `hesapla` sonrası aynı kökün farklı etiket alan biçimleri
  tutarlılık için listelenebilir.
- Kullanıcı örneği: "ilişki" ve "ilişkili" ayrı sayılmış. → Claude: bu yapım
  eki (isim → sıfat, ayrı sözlük maddesi); "etkiler/etkilerini" ise çekim
  eki. Kök analizi yapılırsa iki düzey seçeneği: sözlük maddesi (lemma:
  etki ← etkiler, etkilerini; ilişki ≠ ilişkili) ya da kök (hepsi "ilişki").
  İşaretlemede ayrı ayrı etiketlenir. (Açık soruya örnek olarak eklendi.)
- **Karar (kullanıcı): Türkçe ana analiz kelime (sözcük) düzeyinde,
  Zemberek ile; biçimler (etkiler, etkilerini…) "kullanılan varyasyonlar"
  olarak tutulur.** Gerekçe (kullanıcı): İngilizce sondan eklemeli değil
  (will be, did ayrı kelime); Türkçede ekler kelimeye bitişik, biçim düzeyi
  sayım İngilizceyle eşdeğer değil.
- Zemberek denemesi (Claude, bu ortamda):
  - İLK ÇÖZÜMLEME (tezdeki yöntem) bağlamsız ve sık kelimelerde yanlış:
    `sonuçlar → sonuçlamak` (fiil, geniş zaman), `etkiler → etkilemek`,
    `değerlendirme → olumsuz emir`.
  - `item.lemma` KÖK veriyor: `kapsamlı → kapsam`, `önemli → önem`,
    `etkili → etki`, `gerçekleştirilmiştir → gerçek` → üslup bilgisi kaybolur.
  - Bağlamlı çözümleme (`analyze_and_disambiguate`) çoğunu düzeltiyor
    (`sonuçlar → sonuç+A3pl`, `etkilerini → etki`) ama hepsini değil
    (`değerlendirme süreçlerinin` hâlâ olumsuz emir); hız ~11 ms/kelime →
    TR derlemi (~110M kelime) tek çekirdekte ~14 gün.
  - Açık kararlar: düzey (kök mü, gövde = kök + yapım ekleri mi), yöntem
    (ilk çözümleme mi, bağlamlı mı; paralel çalıştırma), doğrulama örneklemi.
- Kararlar (kullanıcı): (a) gövde: yapım ekleri korunur, edilgen ve
  fiilimsiler atılır; (b) cümle içinde çözümleme; (c) bilgisayarı 20 iş
  parçacığı. Ekler de aynı geçişte sayılsın ("-mektedir çok kullanılıyor").
  Kullanıcı: ekran kartı hızlandırır mı? → Hayır (Zemberek saf Python, CPU).
- `analiz/govde_siklik.py` yazıldı (sayim / birlestir / ornek / excel /
  hesapla). Sahte 96 özetle test: gövdeler doğru (sonuçlar → sonuç,
  değerlendirme → değerlendir, değişikliğinin → değişiklik, edilen → et),
  zincirler doğru (Prog2+A3sg+Cop). Hız ~107 kelime/sn/işçi → gerçek veri
  (~112M kelime) 10 işçiyle ~1–1,5 gün (tahmin; kullanıcıda ölçülecek).
- **Gövde doğrulaması (kullanıcı): 73/73 = %100 (Wilson 95,0–100).**
  Kullanıcı dilbilgisi terimlerinde zorlandı ("bu denli dilbilgisi bilgim
  yok") → soru "sözlükte bu hali mi arardım?" diye sadeleştirildi; çözümleme
  sütununa bakmak gerekmiyor. Sıradaki: süre denemesi (1.000 özet).
- **Gövde sayımı bitti (kullanıcı, 10 işçi, bir gecede).** Yıllara göre
  tanınmayan kelime %3,5–4,4 (2015–2019 ~4,3 → 2022–2025 ~3,6), farklı gövde
  64–118 bin/yıl (biçim düzeyinde 150–269 bin). 1.000 özetlik denemede tanınmayan
  ~%1–2 idi (örnek küçük). Süre denemesinde yalnızca 2 parça vardı → 2 işçi;
  işçi başına ~6.700 özet/saat ölçüldü.
- `asiri_kullanim.py` ve `yillara_gore_asiri.py`'ye `--siklik` (gövde, ek,
  ek zinciri dosyaları); ek dosyalarında harf filtresi uygulanmaz (Prog2 vb.).
  Çıktı adları: `asiri_kelimeler_tr_govde.tsv` vb. Sahte veriyle test.
- **GÖVDE DÜZEYİ ANA SONUÇ (kullanıcı, `yillara_gore_asiri.py --siklik
  siklik_tr_govde.tsv.gz`):**

  | yıl | özet | aşırı | ≥30 özet | δ>0,01 |
  |---|---|---|---|---|
  | 2018 | 30.649 | 2.997 | 364 | 82 |
  | 2019 | 34.614 | 2.752 | 414 | 60 |
  | 2020 | 41.572 | 2.232 | 298 | 12 |
  | 2021 | 45.700 | 1.834 | 335 | 35 |
  | 2022 | 45.968 | 1.743 | 192 | 6 |
  | 2023 | 45.763 | 1.806 | 205 | 22 |
  | 2024 | 48.461 | 1.787 | 404 | 120 |
  | 2025 | 53.668 | 2.715 | 1.101 | 237 |

  δ>0,01: 2022–2023 6/22 → 2024 120 → 2025 237. ≥30 sütununda 2024 (404)
  2019 (414) düzeyinde; 2025 (1.101) belirgin. 2018–2019 δ>0,01 (82/60)
  yine yüksek → dergi paneli kontrolü gerekli.
- **2024 en çok artan gövdeler (δ):** sun ×1,43, **vurgula ×2,74
  (%3,5 → %9,7)**, koy ×1,40, rol ×1,52, artır ×1,58, katkı ×1,33,
  potansiyel ×1,94, strateji ×1,89, kritik ×2,60, oyna ×1,71, kapsamlı
  ×1,94, zorluk ×2,11, teşvik ×2,29, anla ×1,52, bağlam, yaklaşım, gelecek
  → İngilizce LLM sözcükleriyle örtüşüyor (highlight, role/play a role,
  enhance, contribute, potential, strategy, critical, comprehensive,
  challenges, foster, understanding, context, approach). Kata göre liste:
  konu (chatgpt, gpt, openaı, gazze, hamas, siyonist, depremzede) + ≤30
  özetli gürültü. `openaı`: Türkçe küçültme "I → ı" (yabancı ad) yan etkisi.
- **Ek zinciri 2024:** 843 zincir hesaba girdi, 58 aşırı (δ>0,01: 32).
  **1. sırada Prog2+A3sg+Cop (-mAktAdIr): %52,9 → %62,6 (beklenen %53,8,
  δ +8,8 puan; tüm analizdeki en büyük fark).** Ayrıca PastPart+…+Acc
  (-DIğInI: "olduğunu"), Inf2+Acc (-mAyI), Related (-sAl), Rel (-ki),
  Ness (-lIk) biçimleri. Hipotez (Claude): geleneksel "incelenmiştir"
  (geçmiş, edilgen) yerine İngilizce "This study examines" kalıbı
  ("çalışma … incelemektedir"); Pass+Narr+A3sg+Cop eğilimine bakılacak.
- Kullanıcı: Türkçe artanların İngilizce karşılıklarının oranlarını
  kaynağıyla görelim. → Kobak vd. (2025) yayımlanmış verisi
  (`results/yearly-counts.csv.gz`, PubMed, 2024'te 1.442.378 özet) ile
  aynı formülle hesaplandı (`analiz/kobak_karsilastir.py`; veri repoya
  eklenmedi). 2024 kat: underscores ×13,8, highlighting ×2,58, highlights
  ×1,91, crucial ×2,11, critical ×1,18, fostering ×3,12, challenges ×1,60,
  comprehensive ×1,76, potential ×1,30, strategies ×1,29, strategy ×0,98,
  role ×1,09, play ×1,01, enhance ×1,76, enhancing ×2,43, understanding
  ×1,30, insights ×2,04, pivotal ×3,06, delves ×28,0. Not: İngilizce biçim
  düzeyinde, Türkçe gövde düzeyinde; PubMed yalnızca biyotıp; eşleştirme
  (çeviri) Claude'un.
- **Ek zinciri, yıllara göre (kullanıcı):** δ>0,01: 2018 23, 2019 31, 2020 3,
  2021 13, 2022 3, 2023 8, **2024 32, 2025 38**; ≥30: 30/42/20/22/6/11/39/54.
  Üç analizde de (biçim, gövde, ek zinciri) aynı desen: 2022–2023 en düşük,
  2024–2025 sıçrama, 2018–2019 da yüksek → dergi paneli kontrolü öncelikli.
- `gorsellestir.py egilim`: `--siklik` (gövde/ek dosyaları), `--siralama
  verilen`, ek zincirleri için okunur adlar (Prog2+A3sg+Cop →
  "-mAktAdIr (incelemektedir)" vb.), az panelde sütun sayısı uyarlanır.
- **Ek kalıbı grafiği (kullanıcı, gerçek veri):**
  - -mAktAdIr (etken; "çalışma … incelemektedir"): 2022 ~%53 → 2024 ~%63
    → 2025 ~%75; beklenenin belirgin üstünde.
  - edilgen -mIştIr ("incelenmiştir"): 2021–2025 düz (~%77–78) →
    **"yerine geçti" hipotezi DESTEKLENMEDİ**; geleneksel kalıp azalmadı,
    -mAktAdIr ona EKLENDİ. (Ölçü "özette geçiyor mu"; ~%77'de doymuş olabilir,
    yoğunluk/100 kelime ölçüsüyle bakılabilir.)
  - edilgen -mIş ("incelenmiş"): 2024 hafif, 2025 belirgin artış.
  - edilgen -mAktAdIr ("incelenmektedir"): beklenenle aynı, değişim yok →
    artış ETKEN çatıya özgü (özne = "bu çalışma"; İngilizce "This study
    examines" kalıbıyla uyumlu; yorum Claude'un).
- Grafik başlıkları iki satıra bölündü (uzun başlık kesiliyordu).
- TÜBİTAK yayın sayısı grafiği (WoS-InCites; 2025 +%25) literatür
  notlarına bağlam olarak eklendi. Kullanıcı: "sansasyon yaratmanın faydası
  yok, yapay zekâ hızlandırdı diyecek durumda değiliz."
- Panel eşiği için dış kaynak arandı: **DOAJ** kabul şartı "yılda en az 5
  araştırma makalesi" (doaj.org/apply/guide); **TR Dizin** (eski
  belgeler, 2013/2021): sağlık bilimleri yılda ≥3 sayı ve ≥12 araştırma
  makalesi, mühendislik/temel ≥2 sayı, sosyal ≥1 sayı (güncel kriterlerden
  doğrulanmalı). Öneri: ana panel ≥5, sağlamlık ≥12 (kullanıcı onayı bekliyor).
- DergiPark "trends" sayfası yalnızca popülerlik listeleri veriyor (işe
  yaramadı). TR Dizin dergi sayfası: yıllık makale sayısı + dizinlendiği
  yıllar. Resmi "TR Dizin Dizinlenen Dergi Listesi" (ULAKBİM) bulundu →
  TR Dizin paneli fikri. **Kullanıcı: "şimdilik bunu boşver"** → ertelendi.
- **Kararlar (kullanıcı): panel eşiği 12; Zemberek makale başına sonuç
  saklasın (bir gece daha çalıştırma).** `dergi_paneli.py` (uzunluk filtresi,
  varsayılan 12, dergi dağılımı çıktısı) ve `govde_siklik.py` (parça
  dosyalarında makale başına [yıl, dergi, gövdeler, ekler, zincirler];
  `birlestir --dergiler … --ad-eki …`; SURUM=2, eski parçalar reddedilir)
  güncellendi. Sahte veriyle test: panel seçimi doğru (az yayınlı dergi
  dışarıda, geç katılan uzun panelde yok), alt grup sayımları doğru.
- **Paneller (kullanıcı, eşik 12):**
  - Kısa (2021–2025): 2.813 dergiden **710**; özetlerin 2021–2024'te
    %61–62'si, 2025'te %58'i.
  - Uzun (2015–2025): **154** dergi; 2015'te %41 → 2025'te %16 (yılda
    ~7–8,6 bin özet).
  - Dergi dünyası: aktif dergi 2015: 732 → 2018: 1.439 → 2025: 2.246; yeni
    katılan dergi 2015–2018 yılda 207–288 (**en çok 2018: 288**), sonra
    azalıyor (2025: 120). 2015→2018 aktif dergi sayısı iki katına çıkmış →
    2018–2019 yıllık tablodaki yüksekliğin olası nedeni dergi karışımı
    (taban 2015–2016 ile hedef 2018 farklı dergi kümeleri).
  - Dergi başına yıllık TR özetli makale: ortanca 13–15, Q1 7–9, Q3 26–31 →
    eşik 12 ≈ ortanca; her yıl aktif dergilerin ~%55–63'ü ≥12.
- **Panel sonuçları, biçim düzeyi (kullanıcı):**
  - Kısa panel (710 dergi) δ>0,01: 2018 44, 2019 63, 2020 19, 2021 30,
    2022 14, 2023 8, **2024 98, 2025 212**; ≥30: 709/797/687/778/403/464/
    **1.049/2.219**. Sıçrama panelde de var (tüm veri: 103/215).
  - Uzun panel (154 dergi) δ>0,01: 2018 22, 2019 71, 2020 36, 2021 47,
    2022 20, 2023 36, **2024 117, 2025 213**; ≥30: 397/503/442/390/238/399/
    **687/1.092**. 2018 tüm veride 56 → uzun panelde 22 (dergi karışımı
    açıklamasıyla uyumlu); 2019 yine yüksek (71).
  - **HATA bulundu:** uzun panelde "hesaba giren" her yıl 377.245 (tüm
    sözlük), ham "aşırı" 2020–2023'te ~50 bin → küçük veride yumuşatılmış
    oranla 10⁻⁴ eşiği anlamsızlaşıyor. Düzeltildi (ham oran); ≥30 ve δ>0,01
    sütunları etkilenmez. Uzun panel tablosu yeniden çalıştırılacak.
  - Not (Claude): ~8 bin özette karşı-olgusal (iki yıl ileri uzatma)
    rastgele dalgalanmayı büyütür; sık kelimelerde δ>0,01 kısmen gürültü
    olabilir → uzun panelin LLM öncesi yıllarında 20–71 arası değerler.
- Kullanıcı fikri: pandemi başlangıcı → sağlık dergilerinde sıçrama?
  Claude: hedef yıl 2019 pandemi öncesi (taban 2016–2017) → açıklamaz;
  2021 (taban 2018–2019; 25/30/47) pandemi içerik kelimeleriyle uyumlu
  olabilir. Test: (1) elle İ/Ü işaretlemesinde 2020–2021 aşırı kelimeleri
  içerik mi (Kobak vd.'nin covid karşılaştırması gibi), (2) ileride alan
  analizi (dergi adından yaklaşık sağlık dergisi listesi; veride alan yok).
- Kullanıcı: 7100 s. Kanun PDF'i (RG 6.3.2018) ve TR Dizin ret nedenleri
  yazısı (modelistatistik.com) → literatur.md (mevzuat bağlamı) ve yeni
  notlar/dergi_secimi.md.

## 2026-11-13

- Gövde sayımı (sürüm 2, makale başına sonuç) yeniden başlatıldı. Eski
  parçalar `govde_parcalar_eski`, ilk sayımın sonuç dosyaları `yedek_v1/`
  (tekrarlanabilirlik karşılaştırması için).
- Sayım akşam kesilmiş (neden bilinmiyor: `tee -a` kullanılmadığı için kayıt
  üzerine yazıldı). Aynı komutla yeniden başlatıldı: "Onceden biten parca:
  792" → kaldığı yerden devam ediyor (~396 bin özet, kabaca %60).
- Sanal ortam kontrolü (`ps aux`): işçiler `analiz/zemberek_env` Python'u ve
  paketleriyle çalışıyor.
- Sıradaki: sayım bitince `yedek_v1` ile karşılaştırma; `birlestir
  --dergiler` ile kısa/uzun panel; panel gövde ve ek zinciri tabloları;
  düzeltilmiş uzun panel biçim tablosu.
- Gövde sayımı bitti: 2015–2026 toplam 430.398 özet; tanınmayan kelime
  %3,5–4,4 (yıllar içinde hafif düşüş: 2015 %4,3 → 2024 %3,5).
  (Düzeltme: "792 parça ≈ %60" tahmini yanlıştı, gerçekte ≈ %92.)
- Tekrarlanabilirlik: ek birebir aynı; ek zinciri 1 kayıt, gövde 42 gövde /
  219 kayıt farklı (iki yazımlı kelimeler: periyod/periyot, etüd/etüt…;
  Zemberek eşit puanlı çözüm seçimi). Yıllara göre gövde tablosu yeni
  dosyayla δ>0,01 birebir aynı; ≥30 yalnız 2021'de +1. Ayrıntı yontem.md §6.1.
  Kullanıcı sorusu: kelimeleri kural listesiyle birleştirmek? → kısmen çözer
  (liste eksik kalır; genel d/t kuralı ad/at, kod/kot gibi farklı kelimeleri
  birleştirir); sonuç etkilenmediği için kurulmaması önerildi (onay bekleniyor).

## 2026-11-14

- Makale başlığı seçildi (kullanıcı): "Kelimeleri Ayarlama Enstitüsü:
  DergiPark Özetlerinde Büyük Dil Modeli İzleri" → yeni `notlar/makale.md`
  (diğer adaylar ve "İzleri" kelimesine dair uyarı ile).
- 2019 için: YÖK 07.03.2019 yağmacı dergi kararı (ÜAK yazısı 23.09.2020)
  bağlam olarak literatur.md'ye eklendi (13'ünde). Sıradaki: 2019 hedef
  yılının aşırı kelime tablosu (tüm veri + uzun panel, gövde).
- **2019 hedef yılı kelimeleri (gövde, taban 2016–2017; kullanıcı çıktısı):**
  tüm veri δ>0,01 = 60, uzun panel = 82. Baştakiler: bulgu, tespit, amaçla,
  anlamlı, kadın, hasta, yaş, erkek, ortalama, gereç, hastane, retrospektif,
  demografik, cinsiyet, tedavi, başvur, dahil, tara, tarih, karşılaştır…
  → klinik (retrospektif) tıp özeti kelimeleri ("Gereç ve Yöntem: … tarihleri
  arasında başvuran hastalar retrospektif olarak tarandı"). İçerik/alan
  karışımı değişimi; 2024'ün üslup kelimeleriyle (vurgula, kritik, kapsamlı)
  zıt. Uzun panelde (sabit dergiler) de aynı. Taban etkisi de var: hasta
  2016 %7,1 → 2017 %5,6 → 2019 %7,8 (2017'de özet sayısı 19,5k → 29,4k).
  Açıklanamayan gövde: "i" (+%14), örnek cümleye bakılacak.
- Kullanıcı: kanıtlamak gerekli mi? Claude: ana iddia için şart değil;
  asıl kanıt planlanan elle Ü/İ/B işaretlemesi (2019 = İ, 2024 = Ü
  beklentisi). İsteğe bağlı ucuz destek: yıllara göre "gereç ve yöntem" /
  "retrospektif" içeren özet payı (Test 1). Test 2 (klinik özetleri çıkarıp
  2019'u yeniden hesaplama) hakem sorarsa. Karar kullanıcıda.

## 2026-11-17

- Kullanıcı 2019 testlerini (Test 1/Test 2) danışman hocasına soracak →
  yeni `notlar/danisman_sorulari.md` (2019 testleri, mevzuat bağlamı,
  tekrarlanabilirlik önerisi, başlık).
- Kullanıcı isteği: danışman görüşmesi (ertesi gün) için baştan sona özet →
  Claude Docs belgesi "DergiPark Özetlerinde LLM İzleri — Danışman Görüşmesi
  Özeti" (araştırma sorusu, araçlar, veri/temizlik ve doğrulamalar, yöntem,
  bulgular + grafik, 2019, sınırlılıklar, durum, sorular). Sorulara 5 (hedef
  dergi/dil) ve 6 (yapay zekâ asistanı beyanı) eklendi.
- Kullanıcı isteği: uzun ve tam rapor → Claude Docs "Kelimeleri Ayarlama
  Enstitüsü — Ara Rapor" (https://claude.ai/artifact/SG9tLoHTk7jqPPxUrHYd5N):
  özet, giriş, veri (grafik), temizlik/doğrulama, yöntem, bulgular (grafik),
  2019, tartışma, sınırlılıklar, sonraki adımlar, 8 danışman sorusu (yeni:
  ikinci işaretleyici, veri paylaşımı), Ek A (araçlar, kod dosyaları,
  kararların sahibi), kaynaklar.

## 2026-11-21

- Kullanıcı: "nerede kaldık; LLM yeniden yazım deneyi hariç (ay başı
  bekleniyor) kalanları bu hafta bitirelim." → Haftalık plan (22–28 Kasım):
  - **Pazar 22:** panel tabloları (uzun panel gövde, kısa/uzun panel ek
    zinciri; kullanıcı); `isaretleme.py` gövde düzeyine (Claude, kod
    açıklanır) → kullanıcı Excel'i üretir; İngilizce sıklık sayımı başlatılır
    (`kelime_siklik.py --dil en`, kullanıcı); danışman cevapları notlara.
  - **Pazartesi 23 – Salı 24:** elle Ü/İ/B işaretlemesi (kullanıcı; en büyük
    iş). Aynı anda Claude: `alt_sinir.py` gövde sürümü (parçalardaki makale
    başına gövde listesinden), `liste_kontrol.py` ile ön kayıtlı liste.
  - **Çarşamba 25:** `isaretleme.py hesapla` (yıllara göre Ü/İ oranı; 2019 = İ,
    2024 = Ü beklentisi), alt sınır hesabı (tüm veri + kısa panel).
  - **Perşembe 26:** İngilizce sonuçlar (Kobak kelimeleri çıkıyor mu), ön
    kayıtlı liste sonucu, danışman isterse 2019 Test 1/2, -mAktAdIr yoğunluğu
    (100 kelimede; yüzey biçimiyle yaklaşık).
  - **Cuma 27:** son grafikler, ara raporun güncellenmesi, Lee (2026) tam
    metni (web-fetch), Doçentlik Yönetmeliği TR Dizin şartı, makalenin
    yöntem bölümü taslağı.
  - Cumartesi 28: yedek gün.
- **Panel tabloları (kullanıcı):**
  - Uzun panel, gövde, δ>0,01: 2018 41, 2019 82, 2020 51, 2021 57, 2022 23,
    2023 58, **2024 140, 2025 223**; ≥30: 198/286/263/242/130/228/**350/609**.
  - Kısa panel, ek zinciri, δ>0,01: 24, 40, 5, 18, 7, 9, **35, 41**.
  - Uzun panel, ek zinciri, δ>0,01: 12, 37, 14, 19, 5, 29, **42, 32**.
  - **Sorun:** uzun panelde "hesaba giren" her yıl aynı (gövde 184.196, ek
    zinciri 1.479) → kullanıcının yerel kopyasında 2026-11-12 ham oran
    düzeltmesi (8d85d0a) yok (git pull yapılmamış). Etkilenen yalnızca
    "hesaba giren" ve ham "aşırı" sütunları; ≥30 ve δ>0,01 sütunları
    etkilenmez (bu kelimeler eşiği zaten geçiyor). git pull + iki uzun panel
    komutu yeniden.
  - Yorum (Claude): gövdede uzun panel de 2024–2025 sıçramasını gösteriyor
    ama LLM öncesi yıllar gürültülü (23–82; ~8 bin özet). Ek zinciri
    sayıları panellerde daha az ayırt edici (2019 ≈ 2024–2025); ek düzeyinde
    asıl kanıt sayı değil -mAktAdIr kalıbının kendisi.
- Kullanıcının yerel kopyası `main` dalındaydı, parametresiz `git pull`
  origin/main'e bakıyordu → `git pull origin claude/vigilant-hawking-22h7la`
  ile güncellendi. Uzun panel yeniden: "hesaba giren" artık yıla göre
  değişiyor (gövde 19.405–21.637; ek zinciri 708–775); δ>0,01 ve ≥30
  sütunları beklendiği gibi birebir aynı (gövde δ>0,01: 41, 82, 51, 57, 23,
  58, 140, 223; ek zinciri: 12, 37, 14, 19, 5, 29, 42, 32).
- `isaretleme.py` gövde düzeyine (Claude): `--siklik siklik_tr_govde.tsv.gz`;
  seçim aynı (2018–2025'ten birinde aşırı ve δ>0,01; Kobak kuralı, harf
  filtresi dosyaya göre); Excel'de yeni "en sık biçimler" sütunu (ilk 5,
  `govde_bicimleri_tr.json.gz`); örnek cümle gövdenin kendisini ya da en sık
  10 biçiminden birini içermeli, eşleşen biçim ⟦ ⟧ içinde; aynı cümle iki kez
  gösterilmez; etiket sütunu F, `hesapla` sütunu başlıktan bulur. Çıktılar:
  `isaretleme_tr_govde.xlsx`, `uslup_kelimeleri_tr_govde.txt`. Sahte veriyle
  test edildi. Bilinen zayıflık: yalnızca en sık 10 biçimle eşleşme (seyrek
  biçimli cümleler örneklemde yok); bir biçim iki gövdeye ait olabilir.

## 2026-11-22

- Kullanıcı başka bir oturumdan bir değerlendirme yapıştırdı (kod, notlar, git
  geçmişi okunarak yazılmış). Claude kontrolü:
  - **Doğrulanan hata 1:** `oai_ayristir.py` `BASLIK` ifadesi büyük harfli
    "ÖZ…" kelimesiyle başlayan özleri bozuyor (ÖZEL → EL, ÖZGÜN → GÜN, ÖZETLE →
    LE). Claude'un yazdığı kural; dondurulmuş veride etkisi ölçülecek.
  - **Hata 2** (büyük harfli Türkçe kelimede I → i: AMACI → amaci) zaten
    2026-11-12'de sınırlılık adayı olarak not edilmişti; etkisi ölçülmedi.
  - Değerlendirmenin bir kısmı eski duruma göre yazılmış: Kobak kodu okundu
    (11-11), özet uzunluğu ölçüldü (11-11), gövde analizi var (11-12), iki
    dilli bölme bırakıldı (11-01), birleşik kelime rastgele örneklemle
    doğrulandı (143/146, 70/72), LLM öncesi yıllar tablosu fiilen plasebo testi.
  - Geçerli ve yeni bulunan noktalar: alt sınırda çifte daldırma (seçim ve
    ölçüm aynı yıl), ön kayıtlı listede çok yaygın kelimeler (q → 1), arşiv
    kuralının rastgele örneklemle doğrulanmaması, yayın tarihi ≠ gönderim
    tarihi, LLM'in yalnızca İngilizce özete dokunmuş olabileceği hipotezi,
    deneyde nötr komut / çeviri koşulu / eski model, "dokunulmadı 50/50"nin
    "%7'den az" diye yazılması, veri anlık görüntüsünün özeti (hash), README,
    `deney_hazirla.py`'de eski dil fonksiyonları, anahtar kelime kararının
    teyidi.
  - Karar kullanıcıda; Claude önceliklendirme önerdi (sohbette).
- Kullanıcı öncelik sırasını onayladı. Claude alt sınır kuralı için üç karar
  (seçim/ölçüm yılları: çapraz önerildi; ön kayıtlı listede taban yılı
  eşiği X: %10 önerildi, Claude'un seçimi; ölçüm verisi: tüm veri + kısa
  panel) ve İngilizce hipotez (H-İng) taslağı sundu → kullanıcı kararı
  bekleniyor (sonuçlar görülmeden yontem.md'ye yazılacak).
- **Yarın (2026-11-23) sırası:** (1) alt sınır kararları + H-İng onayı →
  yontem.md; (2) iki hatanın etki sayımı (ÖZ… başlık, büyük harf I); (3)
  git pull + gövde işaretleme Excel'i, ilk 10 satıra birlikte bakış; (4)
  işaretlemeye başlama; (5) İngilizce sıklık sayımı arka planda; (6) Claude:
  arşiv kuralı doğrulama Excel'i (73 örnek), alt_sinir gövde sürümü,
  sınırlılıklar/README/hash; (7) danışman cevapları notlara.
- Kullanıcı: Aralık bitmeden bitirmek istiyor, başka bir işi de var → genel
  bitiş planı `notlar/plan_aralik.md` (5 hafta; kritik yol işaretleme → alt
  sınır → bulgular → yazım; kesilebilir maddeler ayrı).
- **Alt sınır ön kaydı (kullanıcı kararları, sonuçlardan önce) → yontem.md
  §6.2:** ana sonuç çapraz seçim (A) + Kobak ile birebir karşılaştırma (C);
  ön kayıtlı listede X = %10 (tabanda); tüm veri + kısa panel; H-İng onaylandı.
  Kullanıcı: "Kobak vd.'nin yaptığını yapalım" → Kobak kodu (03-figures hücre
  25–27) okundu: Kobak alt sınırı Δ = p − q (1 − q'ya bölmüyor), işaretçiler
  hedef yılın style kelimeleri, 11 sıklık eşiği taranıp en büyük Δ alınıyor
  (0,136). Formül Kobak'a göre değiştirildi (daha temkinli). Onay bekleyen:
  A'da tarama yerine sabit %10 eşiği.
- A'da tek sabit eşik (tabanda %10'dan az) kullanıcı tarafından onaylandı.
- `toplama/hata_etkisi.py` (Claude; yalnızca sayar): `baslik` ham sayfalardan
  BASLIK kuralının sildiği öz alanlarını sınıflar (normal / bitişik başlık /
  hata şüphesi: tamamı büyük harfli ÖZEL, ÖZGÜN…), en sık kelimeler ve
  örnekler; `harf` analize giren TR özetlerde büyük harfli, ÇĞİÖŞÜ içermeyen
  ve I içeren kelimeleri (AMACI → amaci) yıllara göre sayar. Sahte veriyle
  test edildi. Sınıflama kuralı Claude'un; "ÖZETBU" gibi tamamı büyük harfli
  bitişik başlık da "hata şüphesi"ne düşer (örneklerde görülecek).

## 2026-11-23

- `hata_etkisi.py harf` (kullanıcı): büyük harfli, ÇĞİÖŞÜ içermeyen, I içeren
  kelime içeren TR özet yılda %9,5 (2015) → %15,5 (2025); ama en sık 40
  kelimenin tamamı İngilizce kısaltma / Roma rakamı (COVID, II, III, BIST,
  TOPSIS, HIV, ELISA…) → bunlar için kural doğru. Türkçe olanları ayırmak
  için betiğe ekleme (Claude): küçük harfli metinde Türkçe küçültme (amacı)
  İngilizce küçültmeden (amaci) daha sık geçiyorsa kelime Türkçe sayılır;
  tablo yalnızca bunlarla. Sahte veriyle test edildi. Kullanıcı yeniden
  çalıştıracak; `baslik` çıktısı da bekleniyor.
- **Hata etkisi sonuçları (kullanıcı):**
  - `harf` (yalnızca "Türkçe" sayılanlar): etkilenen TR özet yılda %0,4–0,9
    (2015: 82 → 2025: 509 özet; kelime geçişi 150 → 968). Türkçe/İngilizce
    ayrımı nadir kelimelerde zayıf: ICC, ARIMA, MRI, INR, MALDI gibi
    kısaltmalar "ıcc: 1, icc: 0" gibi tek geçişle Türkçe sayıldı → sayılar
    ÜST SINIR. Gerçek Türkçe olanlar: ISI (ısı), ARI, ACI, SIRT, SIR, KIT,
    SAVI, YILMAZ… Tek bir kelimenin δ > 0,01 olması için özetlerin %1'i
    gerekir; etki bunun çok altında.
  - `baslik`: başlığı silinen 23.295 öz alanının 10.876'sı normal, 12.191'i
    bitişik başlık, 228'i "hata şüphesi". Şüphelilerin bir kısmı aslında
    doğru (ÖZETAMAÇ, ÖZAMAÇ, ABSTRACTOBJECTIVE, ÖZETXV. → büyük harfli bitişik
    başlık). Gerçek bozulmalar: ÖZEL, ÖZELLİKLE, ÖZDEK… ve **yeni bulunan
    ikinci biçim: rakamla bitişik başlık** ("ÖZET1960 Darbesi" → "ET1960";
    ÖZET önce eşleşmiyor, sonra ÖZ eşleşip "ET" kalıyor). Üst sınır 228 alan
    (~1,3 milyon öz alanının ~%0,02'si); her birinde yalnızca ilk kelime.
  - Claude önerisi: veri dondurması açılmasın; ikisi de sayılarıyla
    sınırlılık olarak yazılsın. Karar kullanıcıda.
- Karar (kullanıcı): iki hata sınırlılık olarak yazıldı (yontem.md §10,
  madde 7–8); veri dondurması açılmadı. Kodun ileriye dönük düzeltilmesi ve
  diğer işler yarına.

## 2026-11-26

- Kullanıcı gövde işaretleme Excel'ini (379 gövde) yükledi: Ü 285, B 50,
  İ 23, boş 21; 26 satırda not. İstek: notlu, B ve İ satırlarını birlikte
  yeniden incelemek.
- Kobak vd. etiketleri (`results/excess_words.csv`, 900 kelime) okundu:
  content 462, style 407, content/style 26, other 4. Örnek: patients,
  treatment, clinical, economy, online, spread, codebook → content;
  findings, outcomes, challenges, strategies, insights, individuals, role,
  impact, potential, understanding, focusing, while, during → style;
  background, landscape, significant → content/style. Kural (Claude'un
  özetleme): konuya/alana/olaya/yönteme özgü → içerik; her konuda geçebilen
  anlatım/sunum kelimesi (genel isimler dahil) → üslup.
- Notlardan çıkan teknik sorunlar: eşyazımlı gövde birleşmesi (de bağlacı +
  demek; alan + almak; en + eni; i = ise/idi), "hasta"nın üç gövdeye
  dağılması (hasta, hast, has), birleşik onarımın kaçırdığı "buçalışmada";
  ŞÜPHELİ HATA: "yönetim" ikinci örnek cümlesinde işaretli kelime
  "sonucunda" (aynı cümle "sonuç"ta da) → govde_bicimleri eşleşmesi
  kontrol edilecek (kullanıcı komutu).
- **İkinci gözden geçirme, notlu 26 satır (kullanıcı kararı):** 7 etiket
  değişti (grup Ü→B, bireysel İ→B, buçalışmada Ü→D, al Ü→D, yay B→İ, da B→Ü,
  gereç Ü→B), 5 boş dolduruldu (de→D, tematik→İ, yaş→İ, i→Ü, yönetim→İ),
  11 aynı kaldı, 3'ü kullanıcı yeniden bakacak (tema, vadeli, en). Ölçüt:
  Kobak vd. etiketleri (Claude önerisi, kullanıcı onayı). **D etiketi
  eklendi** (diğer/teknik sorun; Kobak "other"; oran hesabına girmez).
  `isaretleme.py`: ETIKETLER'e D; `hesapla` D sütunu ve "ilk etiket (kör)"
  sütunu varsa değişen/doldurulan sayısı. Excel'e "ilk etiket (kör)" sütunu
  (H) eklendi; değişikliklerin gerekçesi "not" sütununda.
- **Önemli gözlem (Claude, `hesapla` deneme çalıştırması):** üslup oranı
  her yıl yüksek: 2018 %97, 2019 %83, 2020 %57, 2021 %86, 2022 %100, 2023
  %94, 2024 %95, 2025 %95 (B/D/boş hariç). LLM öncesi aşırı kelimeler de
  çoğunlukla "Ü": 2018 yöntem, için, amaç, bir, analiz, bulgu, veri, sonuç…
  (yapılandırılmış özet başlıkları ve genel sık kelimeler); 2019 bulgu,
  tespit, amaçla, anlamlı… (klinik özet kalıbı). → Kobak'ın "LLM öncesi
  içerik, sonrası üslup" karşıtlığı bizim veride Ü/İ oranıyla görünmüyor;
  ayrım hangi üslup kelimeleri olduğunda (2018: şablon/başlık ve işlev
  kelimeleri; 2024: vurgula, rol, potansiyel, kritik, strateji, zorluk).
  Alt sınır için önceden konan "tabanda %10'dan az" kuralı çok sık genel
  kelimeleri (için, bir, analiz, gibi) zaten dışarıda bırakıyor. Sonraki
  adım kullanıcı/danışman kararı; sonradan konacak bir ayrım keşif amaçlı
  olarak etiketlenmeli.
- Kullanıcı yeniden baktı: **tema → Ü** (ilk etiket de Ü; değişmedi), **vadeli
  → B** (ilk etiket de B; değişmedi). Sayım aynı: 7 değişti, 5 dolduruldu.
  **en**: kullanıcı "en" ile "eni/enine"nin nasıl aynı sayıldığını sordu →
  eşyazımlı kelimelerin birleşmesi (gövde anahtarı yalnızca yazım); karar
  bekleniyor (de ile tutarlılık).
- Kullanıcı: "de ve da bağlaç, kelime listesinde olmaları hatalı; en farklı,
  en üslup" → **de D (kalıyor), da Ü→D, en → Ü**. Güncel sayım: 7 etiket
  değişti (grup, bireysel, buçalışmada, al, yay, da, gereç), 6 boş dolduruldu
  (de, tematik, yaş, i, yönetim, en), 13 aynı. Claude'un olası açıklaması
  (doğrulanmadı): birleşik kelime onarımı yapışık kelimeleri "X + de/da"
  diye bölüyor; yapışmanın yoğun olduğu yıllarda (2017–2019) "de/da"
  sayısı yapay olarak artabilir; ayrıca "ºC' de" gibi ayrı yazılmış ekler.
- **Şeffaflık notu (kullanıcı onayı):** "de", "da", "en" etiketleri üzerindeki
  tartışma ve kararlar, Claude'un `hesapla` deneme çalıştırmasındaki üslup
  oranı tablosu GÖRÜLDÜKTEN SONRA yapıldı. Bu üç kelime makalede "ikinci
  gözden geçirme" sayısının içinde raporlanacak. Claude öz-eleştirisi: D
  etiketine iki ayrı soru yüklendi (kelime ne? / sayımı güvenilir mi?);
  güvenilirlik tahminle değil ölçümle, sistemli ele alınmalı. Öneri: en Ü,
  da Ü, de "demek" fiili payının ölçümüne göre (siklik_tr.tsv.gz komutu);
  D yalnızca kelimenin ne olduğu belirsizse (buçalışmada, al). Etiket kararı
  bekleniyor; Excel şu an de D, da D, en Ü.
- Kullanıcı: de/da/en etiket kararı şimdilik ertelendi; Excel olduğu gibi (de D, da D, en Ü).
- Kullanıcı: kalan B (49), İ (23) ve boş (15) satırlar şimdilik olduğu gibi
  kalıyor (ikinci gözden geçirme yalnızca notlu 26 satırda yapıldı). Ü/İ
  sonuçları bu haliyle "ilk işaretleme + notlu satırların gözden geçirmesi"
  olarak raporlanacak; kalanlar sonra ele alınabilir.
- Kullanıcı: güncel işaretleme Excel'i Claude'da kalsın, kendi kopyası
  olduğu gibi (kör ilk hal). → Depoya tarihli kayıt: `analiz/isaretleme_kayit/
  isaretleme_tr_govde_kor_ilk.xlsx` (kullanıcının yüklediği kör ilk hal) ve
  `isaretleme_tr_govde_2026-11-26.xlsx` (ikinci gözden geçirme sonrası; H
  sütununda ilk etiket). Kullanıcı bicimleri komutunu ve İngilizce sayımı
  çalıştırdı (çıktı bekleniyor).
- `analiz/alt_sinir_govde.py` (Claude; ön kayıt §6.2'ye göre): etiketleri
  kayıt Excel'inden okur; A) çapraz seçim (2024 seç → 2025 ölç; 2025 seç →
  2024 ölç), Ü + seçim yılında Kobak'a göre aşırı + 2022 sıklığı < %10;
  C) Kobak ile birebir (aynı yıl, 11 eşik, en büyük Δ). Δ = p − q,
  yumuşatma (sayı+1)/(özet+1), q taban T−2. Ölçüm govde_parcalar'daki makale
  başına gövde kümelerinden; --dergiler ile panel. Sahte veriyle test edildi
  (hesap mekaniği doğru). Not: sahte testte %10 filtresi etkisizdi (sahte
  sıklık dosyasında kelimeler yok); gerçek veride "bir, bu, için" gibi çok
  sık gövdeler dışarıda kalmalı → çıktıdaki gövde listesinde kontrol edilecek.
- **ALT SINIR SONUÇLARI (kullanıcı, `alt_sinir_govde.py`; ön kayıtlı kurallar):**
  - A (ana, çapraz): 2024'te seçilen 69 gövdeyle **2025: Δ = +3,6 puan**
    (p 0,938, q 0,902; kısa panel +4,1); 2025'te seçilen 134 gövdeyle
    **2024: Δ = +1,1** (p 0,970, q 0,958; kısa panel +1,8).
  - C (Kobak ile birebir, iyimser): 2024 en büyük Δ **+11,8** (eşik 0,05; 34
    gövde), 2025 **+15,2** (eşik 0,05; 51 gövde); kısa panel 10,5 / 14,2.
    Kobak vd. PubMed 2024: 13,5.
  - **Sorun (Claude): doygunluk/tavan.** Her gövde 2022'de %10'dan az geçse de
    69–134 gövdenin birleşimi özetlerin %75–96'sında geçiyor (2015'te bile
    0,75 / 0,90). Δ ≤ 1 − q olduğundan 2025 için tavan yalnızca 9,8 puan
    (2024 seti) ve 3,3 puan (2025 seti) → A sonucu yapısal olarak sıkışık.
    Ön kayıttaki %10 kuralı tek tek kelimeyi sınırlıyor, birleşimi değil.
  - **Plasebo (aynı işaretçi setleriyle LLM öncesi yıllar; Claude'un
    yuvarlanmış p'lerden hesabı):** 2024 seti 2018 +3,4, 2019 −1,8, 2020 −1,5,
    2021 +0,5, 2022 −1,8, 2023 −0,2, 2024 +4,2, 2025 +3,6; 2025 seti 2018–2023
    −1,1…−0,3, 2024 +1,1, 2025 +1,6. → 2019–2023 sıfır civarı, ama 2018'de
    (taban 2015–2016, metin kalitesi dönemi) 2024 seti 2025 kadar büyük.
  - Etiket tutarsızlığı: "yapay" Ü (yapay zekâ konusu; "zekâ" İ) ve A
    setlerinde; "medya, risk, güvenlik, performans, tasarım" gibi içerik
    olabilecek gövdeler de Ü.
  - Ön kayıt sonucu olduğu gibi raporlanacak; ek analizler (doygunluğu
    denetleyen kural, C için plasebo) sonuç görüldükten sonra → keşif amaçlı.
- Kullanıcı: "Tam olarak nerede hata yaptık? İşaretleme de tam değil; tek
  kişinin işaretlemesi doğruluk için yeterli değil." Claude'un dökümü:
  (1) işaretleme havuzu δ > 0,01 kelimelerle sınırlıydı (Claude önerisi):
  1 puanlık mutlak artış ancak sık kelimelerde olur → havuz yapısal olarak
  sık/genel kelimelerden oluştu (Kobak'ın üslup kelimeleri çoğunlukla
  oran kuralıyla seçilen nadir kelimeler: delves, showcasing); (2) ön kayıttaki
  %10 kuralı tek kelimeyi sınırladı, birleşimi değil → doygunluk (Claude
  önerisi; öngörülmedi); (3) Ü ölçütü ("her alanda kullanılabilir",
  Excel açıklama sayfası Claude'un yazımı) genel isim/fiilleri de Ü yaptı;
  (4) tek işaretleyici, kodlama kılavuzu yok, tutarsızlıklar (yapay Ü / zekâ İ);
  (5) 2018 tabanı (2015–2016) metin kalitesi dönemi → plasebo gürültüsü.
  Öneri: yazılı kodlama kılavuzu → ikinci bağımsız işaretleyici (kör, ayrı
  rastgele sıra) → Cohen kappa → uzlaşma → A ve C yeniden. Karar kullanıcıda.
- **İkinci işaretleyici Excel'i (kullanıcı hocasına soracak):**
  `analiz/isaretleme_kayit/isaretleme_tr_govde_ikinci_bos.xlsx`. Aynı 379
  gövde, aynı biçimler ve örnek cümleler; etiket ve yıl bilgisi yok; farklı
  rastgele sıra (tohum 20261126); etiketler Ü/İ/B/D. "1_kilavuz" sayfası:
  amaç, gövde tanımı, etiket tanımları, 4 karar sorusu, kurallar (yıl
  araştırmamak, danışmadan ve YZ aracı kullanmadan, ~4–5 saat). Kılavuz
  örnekleri bilerek listede OLMAYAN kelimelerden seçildi; İngilizce örnekler
  Kobak vd. etiketlerinden (koddan doğrulandı: meticulous, intricate,
  commendable, groundbreaking, while, these = style; ebola, vaccine,
  lockdown, codebook, sentiment, telemedicine = content; background,
  landscape = content/style). Kılavuz ilk işaretlemeden sonra yazıldı (dosyada
  belirtildi) → kullanıcı (kılavuzsuz) ile ikinci işaretleyici (kılavuzlu)
  arasında koşul farkı: sınırlılık. Kılavuz metni kullanıcı onayı bekliyor.
- Kılavuza "Sık sorulanlar" eklendi (kullanıcı: hoca de/da gibi kelimeleri soracak): işlev kelimeleri neden listede (Kobak these/while), başka kelimeye ait biçimler (eşyazım birleşmesi → soru 1; baskın anlam varsa ona göre), tuhaf gövdeler (i, hast → Zemberek sınırlılığı).
- Kullanıcı ikinci işaretleme Excel'ini hocasına gönderdi; hoca başladı, pazartesiye (2026-11-30) yetiştirmeye çalışacak.
- "yönetim" örnek cümle sorunu (kullanıcı çıktısı): `govde_bicimleri_tr.json.gz`
  doğru (yönetim: yönetimi, yönetiminde…; sonuç: sonucunda, sonuçlar…) → biçim
  eşleşmeleri ve sayımlar etkilenmiyor. İşaretleme Excel'indeki 758 örnek
  cümlede işaretli kelime ile gövde karşılaştırıldı: yalnızca 1 gerçek
  tutarsızlık (yönetim 2. örnek: cümlede "yönetim" biçimi yok, "sonucunda"
  işaretli; diğer 5 uyarı mekânsal/edildi/ayrılmaktadır, doğru). Sahte veriyle
  yeniden üretilemedi; nedeni bulunamadı (olası: kullanıcının makinesinde
  birleşik onarımın o cümleyi farklı bölmesi). Hocanın dosyasında yönetim =
  234 no'lu satır.
- `toplama/yil_dogrulama.py` (Claude; dış değerlendirme önerisi): yıl kuralının
  elle doğrulaması. İki grup, her birinden 73 rastgele makale (tohum 20261127;
  73 = önceki doğrulamalarla aynı kural): A) arşiv (doğru: gerçek yıl <
  kayıttaki yıl), B) analize giren 2015–2025 TR özetli makale (doğru: gerçek
  yıl = kullanılan yıl). Excel kör: grup ve yıl yok, karışık sıra; kullanıcı
  makale sayfasındaki künye yılını yazar; anahtar ayrı JSON. Sahte veriyle
  test edildi. B grubu Claude önerisi (sonuç için daha önemli); onay bekliyor.
- yil_dogrulama hesapla: hücrede 'Yıl 2012 Cilt: 4 Sayı: 1' gibi metin de kabul (ilk 19xx/20xx yılı alınır). Kullanıcı cevap anahtarı JSON'unun ilk kaydını gördü (no 1, arşiv); kullanıcıya soruldu.
- yil_dogrulama: kullanıcı Excel'de bağlantıya tıklayamadı ve kopyalamak zor → 'gir' komutu: boş satırların makale sayfasını tarayıcıda açar, terminalde yılı sorar, Excel'e yazar ve her cevaptan sonra kaydeder (q çıkış, ? bulunamadı + neden). Sahte veriyle test edildi.
- yil_dogrulama gir: kullanıcının klavyesinde 3 tuşu zor basıyor (42: '201', 50: sorunlu) → giriş doğrulaması (4 haneli 19xx/20xx yıl, ?, boş ya da q; değilse tekrar sorar) ve '--no' ile satır düzeltme eklendi.
- **YIL DOĞRULAMASI SONUCU (kullanıcı, 146 makale, 2026-11-27):**
  - A) arşiv kuralı (doğru = gerçek yıl < kayıttaki yıl): 42/73 = %57,5
    (Wilson 46,1–68,2). Yanlışların çoğu gerçek yıl = kayıttaki yıl (2011,
    2015, 2018, 2020, 2022…) → kural tarihi doğru olan makaleleri de arşiv
    sayıp dışarıda bırakıyor (yanlış pozitif). 4 makalede kayıttaki yıl yok
    (None) → ölçüt uygulanamıyor, yanlış sayıldı (düzeltilecek).
  - B) analizdeki yıl (doğru = künyedeki sayı yılı): 50/73 = %68,5 (Wilson
    57,1–78,0). 23 yanlışın 21'i künye yılı = kullanılan yıl + 1, biri −1,
    biri +2 → ±1 içinde 72/73. Yani kullandığımız yıl (OAI dc:date, birden
    çok tarih varsa EN KÜÇÜĞÜ) çoğu zaman sayının yılından bir yıl önce:
    erken görünüm / çevrim içi yayın ya da başka bir tarih. Hangi yılın
    "doğru" olduğu tanım sorusu (yazım zamanına yakınlık vs sayı yılı).
  - Teşhis için kullanıcıdan B'deki yanlış makalelerin `tarihler` alanı
    istenecek. Sonuç ana bulguyu etkileyebilir (2023 etiketli makalelerin bir
    kısmı 2024 sayılarında) → öncelikli.
- Teşhis (kullanıcı): B'deki yanlış 6 makalenin `tarihler` alanı TEK tarih
  (ör. 812104: 2020-10-22, künye 2021 Cilt 12 Sayı 1; 1598426: 2024-12-09,
  künye 2025; 993352: 2019-12-17, künye 2021; 285799: 2017-01-13, künye 2016).
  → "en küçük tarih" sorunu değil; OAI dc:date = DergiPark'taki makale
  "Yayımlanma Tarihi" (çevrim içi yayın), sayı yılı değil. Kullanılan yıl
  tanım olarak "çevrim içi yayın yılı"; sayı yılıyla %68,5 aynı, ±1 yıl
  içinde 72/73. Yazım zamanına sayı yılından daha yakın (LLM zamanlaması
  için savunulabilir; 2024 sıçramasını büyütmez, olsa olsa erkene çeker).
  Sınırlılık ve yöntem notu olarak yazılacak; tanım kararı kullanıcıda.
- `hesapla`: A grubunda kayıttaki yıl yoksa (4 makale) "değerlendirilemeyen"
  sayılır → A = 42/69 (%60,9).
- Arşiv sayılan makaleler, kayıttaki (çevrim içi) yıla göre (kullanıcı):
  2014: 39.058 (TR 25.416), 2015: 32.077 (21.583), 2016: 10.841 (7.801),
  2017: 7.666 (5.871), 2018: 5.654 (4.772), 2019: 6.826 (5.918), 2020: 5.204
  (4.390), 2021: 4.851 (3.981), 2022: 3.836 (3.145), 2023: 2.735 (2.087),
  2024: 2.162 (1.650), 2025: 1.347 (1.145). → Çoğunluk 2014–2015 (DergiPark'a
  toplu geçiş). Analiz yıllarında dışarıda kalan TR özetli makale, analize
  girenlere göre kabaca 2018 ~%15, 2019 ~%17, 2022 ~%7, 2024 ~%3, 2025 ~%2
  (Claude'un yaklaşık hesabı; analize girenler uzunluk filtresi sonrası).
  Arşiv kuralının isabeti %60,9 → bunların ~%40'ı büyük olasılıkla gereksiz
  dışlama. Etki: yanlış yıl değil veri kaybı; kayıp oranı yıllara göre
  azalıyor (taban yıllarında daha çok) → dergi bileşimi kayabilir; kısa panel
  (sabit dergiler) bunu denetliyor. Claude önerisi: kural korunsun (yanlış
  yıl almaktan iyidir), sınırlılık olarak sayılarla yazılsın; iyileştirme
  ancak veri dondurması açılırsa. Karar kullanıcıda.

## 2026-11-28

- Kullanıcı: plasebo elle değil kodla, her LLM öncesi yıl için aynı adımlarla
  yapılmalı; kural önceden yazılmalı ("sonuç, plasebo yıllarının en büyüğünü
  geçmeli"); C'nin plasebosu yok → Kobak %13,5 ile karşılaştırma erken.
  → yontem.md §6.2.1 ek ön kayıt (kod çalıştırılmadan): plasebo yılları
  2018–2022, A için 8 komşu yıl çifti, C için 5 yıl; şeffaflık notu (A ana
  sonucu ve kaba A plasebosu önceden görüldü).
- `alt_sinir_govde.py` plasebo eklendi (Claude; §6.2.1'e birebir): A için
  8 komşu yıl çifti 2018↔2019…2021↔2022 (taban min(S,M)−2; ana sonuçta 2022,
  kodda assert ile kontrol), C için T = 2018–2022 (11 eşik, en büyük Δ);
  çıktıda plasebo en büyüğü ve ana sonuçlar için GEÇİYOR / GEÇMİYOR. Ana
  sonuç hesapları değişmedi. Sahte veriyle test edildi (mekanik doğru).
  Kullanıcı çalıştıracak.
- Dış değerlendirme (kullanıcı yapıştırdı): (a) yontem.md §6'daki sabit 2022
  tabanı formülü kodla çelişiyordu → düzeltildi (taban T−2; 2025 için taban
  2023 → 2025 sonucu "2022–2023 eğilimine göre fazlalık" diye tarif
  edilecek). (b) Öneriler: havuza kat kuralıyla seçilen nadir kelimeler;
  ikinci ön kayıt (havuz, birleşim doygunluk sınırı, plasebo ölçütü);
  doğrulama görülmemiş 2026 verisinde. Claude notu: 2026'nın karşı-olgusalı
  (taban 2024, eğilim 2023 → 2024) zaten LLM dönemi → Kobak kuralıyla 2026
  "LLM izi var mı"yı değil "2024'ten sonra daha da arttı mı"yı ölçer; 2026
  doğrulaması için karşı-olgusal da ayrıca ön kayda yazılmalı. 2026 kısmi
  yıl (Ocak–Ekim). Karar plasebo sonucu ve hocanın etiketlerinden sonra.
- Kullanıcı: kendi işaretlemesi (379 gövde) 2 saat sürdü; hocanın en fazla 2 günü → yeni (nadir kelime) havuzunun işaretlenmesi uygulanabilir. Claude önerisi: ikinci ön kayıt plasebo sonucuna BAKMADAN yazılsın; önce havuz büyüklüğü seçenekleri sayılsın (yalnızca kelime sayısı, Δ değil).
- **PLASEBO SONUCU (kullanıcı, tüm veri; kural §6.2.1 önceden yazılmıştı):**
  - A plasebo (8 çift): 2018→19 −2,5; 19→18 −0,1; 19→20 −3,8; 20→19 +0,1;
    20→21 +0,2; 21→20 −2,5; 21→22 −2,4; 22→21 −0,2 → en büyük **+0,2**.
    Ana: 2024→2025 **+3,6**, 2025→2024 **+1,1** → ikisi de GEÇİYOR. Not:
    plasebo kümeleri çok küçük (1–19 gövde; ana 69/134) — LLM öncesi yıllarda
    %10 kuralını geçen Ü aşırı gövde az. Karşılaştırma kurala uygun ama küme
    büyüklükleri eşit değil (makalede belirtilecek).
  - C plasebo: 2018 +7,4; 2019 +6,5; 2020 +3,8; 2021 +4,0; 2022 +3,2 → en
    büyük **+7,4**. Ana: 2024 **+11,8**, 2025 **+15,2** → GEÇİYOR. Ama aynı
    yıl seçimi LLM olmadan da 3–7 puan üretiyor → C'nin Kobak %13,5 ile
    doğrudan karşılaştırılması yanıltıcı olur; plasebonun üstündeki fark
    (2024 ~4,4, 2025 ~7,8 puan) keşif amaçlı verilebilir.
  - Kullanıcı plaseboyu ikinci ön kayıt yazılmadan başlattı ve sonucu gördü →
    ikinci ön kayıt (yapılırsa) bu sonuçlar görüldükten SONRA yazılmış olacak;
    gücü 2026 verisinden gelir.
- Dış değerlendirme (kullanıcı iletti): (1) kappa yalnızca tutarlılığı ölçer,
  ölçütün doğruluğunu değil → Kobak'ın İngilizce etiketli kelimelerinden
  kontrol seti aynı kılavuzla işaretlenip Kobak etiketleriyle örtüşme
  ölçülsün; (2) kullanıcı kılavuzsuz / hoca kılavuzlu → kappa düşükse kişi mi
  kılavuz mu ayrılamaz (önceden bilinerek yorumlanmalı); (3) yıl tanımı
  yöntem bölümüne açıkça yazılsın; (4) arşiv kaybı taban yıllarında büyük →
  kısa panel sağlamlık satırı. → yontem.md §3.4 eklendi (yıl tanımı + yıl
  doğrulaması + arşiv). Kontrol seti tasarımı kullanıcı onayına sunuldu.
- Kobak kontrol seti: dış değerlendirmenin 4 düzeltmesi (dışlama, önceden eşik, iki ayrı oran, hoca Türkçeyi bitirdikten sonra) ve sınırlılıklar yontem.md §6.3'e ÖN KAYIT TASLAĞI olarak yazıldı; dışlama listesi analiz/kaynaklar/kobak_kontrol_dislama.txt (106 kelime: notlar, kılavuz ve sohbet çıktılarında geçen Kobak kelimeleri). Kullanıcı onayı bekleniyor.
- Kısa panel plasebo (kullanıcı): A plasebo en büyük +0,4; ana 2025 +4,1, 2024 +1,8 → GEÇİYOR. C plasebo 2018 +7,2, 2019 +4,9, 2020 +4,2, 2021 +3,5, 2022 +3,4 → en büyük +7,2; ana 2024 +10,5, 2025 +14,2 → GEÇİYOR. Tüm veriyle aynı desen. Kobak kontrol seti eşikleri (%30, kappa 0,6): kullanıcı onayı hâlâ net değil.
- Kobak kontrol seti eşikleri KESİNLEŞTİ (kullanıcı: "0,6 uygundur"; %30 kuralı ile birlikte). Kullanıcı %90 uyum gerekip gerekmediğini sordu → kappa ile ham uyum farkı anlatıldı (κ 0,6 ≈ %80, κ 0,8 ≈ %90). Kobak excess_words.csv (MIT) depoya eklendi.
- `analiz/kobak_kontrol.py` (Claude; §6.3'e birebir): `excel` 30 style + 30
  content (tohum 20261128, dışlama listesi dışı), DergiPark İngilizce
  özetlerinden 2 rastgele cümle (yoksa sıradaki kelime; atlananlar anahtarda),
  kılavuz sayfası ikinci işaretleyici Excel'inden kopyalanır + "bu set
  hakkında" notu; anahtar ayrı JSON. `hesapla` her Excel için (1) style→Ü,
  (2) content→yanlış Ü (eşik %30), (3) Ü/İ kappa (eşik 0,6), Wilson.
  Sahte veriyle test edildi. Kullanıcı şimdi, hoca Türkçeyi bitirdikten sonra.
- Deney hazırlığı (kullanıcı: "Claude ve Gemini'ye gidecek 200 örneği hazırla;
  kaldığı yerden devam etsin; anahtarlar koda değil terminalden"; "Claude'u
  batch'ten yaparsak daha ucuz"): `deney_hazirla.py --kosullar-ekle` (komutlar
  + İngilizce özet; cevaplara dokunmaz), `api_yeniden_yaz.py --kosul` ve
  `--durum`, anahtar yoksa getpass ile gizli sorulur, Ctrl+C/kredi bitimi
  mesajı; yeni `claude_batch.py` (gonder/topla/durum; Anthropic SDK, Message
  Batches %50; yoldaki örnekler tekrar gönderilmez). Sahte veriyle test
  edildi (sahte istemciyle topla dahil). Gemini ücretsiz sınırları bu
  ortamdan okunamadı (ai.google.dev erişimi yok). Claude model seçimi ve
  maliyet yarına (kullanıcı kararı).
- (devam) Kullanıcı AI Studio sınır tablosunu gönderdi: ücretsiz katmanda
  Gemini 3.8/3.6/3/2.5 Flash dakikada 5, günde 20 istek; 3.5/3.1 Flash Lite
  dakikada 15, günde 500; Pro modeller 0. 600 istek Flash ile ~30 gün sürer.
  `api_yeniden_yaz.py`: Gemini beklemesi 6,5 → 13 sn, `--bekle` seçeneği,
  günlük kota (429 + "PerDay") gelince beklemeden durur (sahte hatayla test
  edildi). Model/katman kararı kullanıcıda.
- (devam) Karar (kullanıcı): deney ay başına ertelendi; üç model ücretli API
  ile, kullanıcı maliyet hesaplayıp bütçe ayıracak (tahmini ~30 $). Gemini
  düşerse en az iki model şartı (yontem.md §9).

## 2026-12-01
- Hoca Türkçe işaretlemeyi bitirdi; Kobak kontrol seti (İngilizce, 60 kelime)
  kullanıcıda oluşturuldu, kopyalar: kobak_kontrol_kullanici.xlsx /
  kobak_kontrol_hoca.xlsx. E-posta taslağı (Kobak adı ve style/content
  ayrımı yazılmadan) verildi.
- Karar (kullanıcı, işaretleme öncesi): sözlük/çeviri aracı serbest;
  kullanıcının İngilizcesi zayıf, hocanınki iyi → yontem.md §6.3 ek.
  Kullanıcı küçük harfli kısaltmaları (hcws, rdrp) hata sandı; Kobak
  listesinin küçük harfe çevrilmiş olduğu açıklandı (etiket bilgisi verilmedi).
- Kullanıcı Kobak kontrol setini işaretledi (sözlükle); dosya sonuç
  hesaplanmadan ÖNCE dondurulup kaydedildi:
  `analiz/isaretleme_kayit/kobak_kontrol_kullanici_kor_2026-12-01.xlsx`.
  Sonuç (Kobak etiketi CSV'den eşlendi; yerel anahtar dosyasıyla aynı):
  style→Ü 28/30 (%93); content→YANLIŞ Ü 10/30 (%33, Wilson 19–51; eşik %30
  → aşıldı); Ü/İ kappa 0,61 (n=53, ham %81; eşik 0,6 → yeterli). 1 boş,
  5 B, 1 D. Kullanıcıya yalnızca toplu sonuç söylendi; kelime bazında
  bilgi verilmedi (hoca henüz işaretlemedi).

## 2026-12-02
- İngilizce sayım yeniden başlatıldı, sonra DURDURULDU: `siklik_en.tsv.gz`
  26 Kasım'da zaten üretilmiş; İngilizce için onaylı birleşik liste yok,
  `sozluk_en` sayımı etkilemiyor (Claude komutu kontrol etmeden vermişti).
- `yillara_gore_asiri.py --dil en` ve `--dil tr` (KELİME düzeyi, tüm veri):
  delta>0,01 — EN 2018–2025: 69, 70, 114, 110, 3, 44, 190, 266;
               TR: 56, 43, 10, 25, 5, 7, 103, 215.
  >=30 özet — EN: 577, 440, 730, 696, 283, 649, 1425, 2009;
              TR: 866, 862, 744, 802, 487, 554, 1254, 2788.
- ŞEFFAFLIK: dil içi okuma kuralı (2018–2022 ortalamasına/en büyüğüne oran)
  Claude'un önerisiydi; kullanıcı onayından ÖNCE sonuçlar görüldü. Bu yüzden
  "sonuç öncesi" sayılmaz; makalede böyle yazılacak.
- İlk okuma (Claude): EN'de 2023 hafif kıpırdanma (delta>0,01: 3→44;
  >=30: 283→649) ama LLM öncesi gürültünün (2020–21: 110+, büyük olasılıkla
  COVID içerik kelimeleri) içinde. Göreli artış TR'de daha büyük (2025,
  delta>0,01: TR ×7,7 ortalama, EN ×3,6). H-İng (1) "daha büyük" kısmı bu
  ölçüyle desteklenmiyor; "daha erken" zayıf/belirsiz. Kelimeler henüz
  üslup/içerik ayrılmadı.
- Hocanın iki dosyası geldi; hesaplamadan ÖNCE donduruldu:
  `isaretleme_kayit/isaretleme_tr_govde_hoca_kor_2026-12-02.xlsx`
  (379 gövde: Ü 241, İ 133, B 4, D 1; 6 not) ve
  `isaretleme_kayit/kobak_kontrol_hoca_kor_2026-12-02.xlsx` (60: Ü 33, İ 27).
- Kobak kontrol seti (§6.3, ön kayıtlı hesap):
  hoca — style→Ü 28/30 (%93); content→YANLIŞ Ü 5/30 (%17, Wilson 7–34;
  eşik %30 → tamam); kappa 0,77 (n=60, ham %88).
  kullanıcı — style→Ü %93; content→YANLIŞ Ü %33 (eşik aşıldı); kappa 0,61.
  Kullanıcı–hoca bu sette (Ü/İ, n=53): ham %85, kappa 0,68.
  Ön kayıtlı yorum kuralına göre iki işaretleyici bu sette AYRIŞIYOR
  (içerik→Ü %17 vs %33) → fark kişi farkı (kullanıcıda dil düzeyi de
  etken olabilir). "Hoca ana ölçü" önerisi sonuçlardan ÖNCE yazıldı
  (2026-12-01) ama henüz onaylanmadı; onay sonuç görüldükten sonra
  gelirse bu açıkça yazılacak.
- Türkçe uyum (`analiz/uyum_tr.py liste`): ilk kör ↔ hoca Ü/İ kappa 0,35
  (ham %80, n=304); 4 etiket 0,30. Kullanıcı yeniden işaretlemek yerine
  hocayla ortak karar vermeyi seçti. Anlaşmazlık listesi 131 gövde
  (`analiz/anlasmazlik_tr_govde.xlsx`; öncelik 1 = 2024/2025 aşırı: 100).
  Ayrıntı: yontem.md §6.4.

## 2026-12-03
- Deney kararı (kullanıcı): önce yalnızca K1 (düzenle) Claude ile;
  model **claude-sonnet-5-5** (Message Batches). K2/K3 komut metinleri
  sonra değerlendirilecek (henüz onaysız; gönderilmeyecek). Kimlik: API
  anahtarı (terminalde gizli girilir). Önce 3 örnekle deneme ve gerçek
  token sayılarından maliyet hesabı.
- Claude K1 deneme batch'i (3 örnek, msgbatch_01EfdHPPZEP7VzjJA4CmAWbk):
  3/3 `end_turn`, dönen model claude-sonnet-5-5, düşünme token'ı 0
  (varsayılan ayarda model düşünmeyi kullanmadı). Ortalama girdi ~625,
  çıktı ~522 token → istek başına ~0,0032 $ (Batch: 1 $/5 $ milyon).
  Tahmin: 200 örnek ~0,65 $; 3 koşul (600) ~2 $. Cevaplarda başlık/açıklama
  yok. Not: model düz olmayan kesme işaretini (’) düz (') yapmış — kelime
  bölmede etkisi analizde kontrol edilecek.
  (Kontrol edildi: `KESME_EKI` iki kesme işaretini de tanıyor; etkisi yok.)

## 2026-12-04
- Claude K1 tamamlandı: kalan 197 örnek (msgbatch_011YMhrVJvXSfZaAhF24Txpf)
  hepsi kaydedildi; `cevaplar['claude']` 200/200. Sonuç dosyaları
  (`deney_ornekleri.json`, `api_ham_claude_batch.jsonl`,
  `claude_batch_kayit.json`) yalnızca kullanıcının bilgisayarında; depoya
  yedeklenmesi istendi.
- `deney/cikti_kontrol.py` (otomatik kontrol + 20 örneklik elle kontrol
  Excel'i + hesap) yazıldı, sahte veriyle denendi. Eklenen kelime sayımı
  için öneri yontem.md §9.1'e "onay bekliyor" olarak yazıldı (sayımdan
  önce). Şeffaflık: 3 deneme örneğinden iki kelime ("öne çıkmaktadır",
  "çerçevesinde") kullanıcıya gösterildi.
- Ön-ölüm analizi (pre-mortem; başka bir Claude oturumunda yazıldı,
  kullanıcı yapıştırdı): "Ocak 2027'de proje başarısız olduysa neden?"
  Tahmini (ölçüm değil) nedenler: (1) kapsam büyüdü, makale yazılmadı %30;
  (2) Türkçe etiketlerde uzlaşı sağlanamadı %25; (3) ön kayıt sonradan
  kararlarla aşındı %20; (4) deney tek modelle kaldı %15; (5) dosya/iş kaybı
  %10. Bu oturumun değerlendirmesi: büyük ölçüde katılındı; üç etiket
  setiyle sağlamlık (kullanıcı/hoca/ortak) eklendi; ikinci model için
  ChatGPT API kodu hazır.
- Yanıt olarak taslaklar (kullanıcı onayı bekliyor): `notlar/karar_dokumu.md`
  (21 karar, önce/sonra), `notlar/kapsam.md` (bu makale / sonraya),
  `notlar/makale_iskelet.md` (bölümler, boş Tablo 2, kaynak durumu).
  Literatür tartışması diğer oturumda (kullanıcı); `literatur.md`'ye bu
  oturumda dokunulmadı. `main`'e birleştirmeyi kullanıcı sonra yapacak.
- Deney yedeği: kullanıcının `deney_ornekleri.json`'ı (Claude K1 200/200)
  `deney/kayit/deney_ornekleri_2026-12-04_claude_K1.json` olarak depoya
  alındı (farklı adla: kullanıcının yerel dosyasıyla git çakışmasın).
- `cikti_kontrol.py otomatik` (kullanıcı): 30 uyarı. Claude inceledi:
  * **13 örneğin "Türkçe" özeti aslında İngilizce** (no 9, 49, 66, 71, 73,
    75, 107, 110, 121, 130, 159, 169, 183) = %6,5. Örnekler Ekim
    ayrıştırmasından, dil temizliğinden önce seçilmişti. Claude bunların
    10'unu İngilizce düzenledi, 3'ünü (66, 75, 110) Türkçeye çevirdi.
    → Bu örnekler geçersiz; değiştirilmeli (kullanıcı kararı bekliyor).
  * Başlık uyarıları (60, 133, 193): orijinal zaten "Amaç: / Giriş:"
    bölümlü; Claude yalnızca **kalın** (Markdown) yaptı ve satır ekledi →
    talimat ihlali değil; sayımdan önce `**` temizlenmeli.
  * Sayı uyarıları (15 Türkçe örnek): hepsi rakam → yazı ("8 haftalık" →
    "Sekiz haftalık", "16. yüzyılda" → "On altıncı yüzyılda", "60 sene" →
    "altmış yıl") ya da biçim (χ2 → χ², m-3 → m⁻³, boşluk). Otomatik
    kontrolde bilgi kaybı bulunmadı. (Gözlem: rakamı yazıya çevirmek bir
    üslup tercihi; sayımda kelime olarak görünecek.)

## 2026-12-06

- Kullanıcı birkaç gün hastaydı; plan yeniden sıralandı (öncelik: hocayla
  ortak karar ve yazım).
- Kullanıcı: Claude'a K2/K3, ayrıca ChatGPT'ye gönderilsin; ama önce
  değiştirilecek (yeni gelen) örneklere bakılsın, sorunluysa para boşa gitmesin.
- `deney/ornek_kontrol.py` (yeni; hiçbir istek göndermez): orijinal metinlerde
  TR özet Türkçe mi ve 400–1500 karakter mi (seçimle AYNI kural, yeni eşik
  yok), EN özet (K3 girdisi) boş / İngilizce değil / TR ile aynı mı, aynı
  dergiden iki örnek var mı; `--yedek` ile yeni gelen örnekleri
  `yeni_ornekler.xlsx`'e yazar (kullanıcı okur, "sorun var mı? E/H").
  Mevcut dosyada denendi: bilinen 13 İngilizce örneği aynen buldu, başka
  sorun yok.
- Bekleyen kullanıcı onayları: A (13 örneği değiştir), K2/K3 komut metinleri,
  ChatGPT model adı.
- Kullanıcı: Claude K1 Excel'i istedi → `deney/claude_K1_ornekler_ve_cevaplar.xlsx`
  (200 gönderilen özet + cevap; 13 İngilizce orijinal kırmızı).
- **Karar (kullanıcı): 13 örnek değiştirilecek (A); 200 örnek baştan
  gönderilmeyecek**, yalnızca yeni 13 örnek Claude K1'e; K2/K3 ve ChatGPT
  temiz 200 örnekle. Göndermeden önce yeni örnekler kullanıcıya gösterilecek
  (Türkçe olduğundan emin olmak için). yontem §9'a yazıldı.
- `claude_batch.py durum`: her koşulda dönen model sürümü ve kaç cevapta
  olduğu da yazılıyor (iki farklı günde alınan cevaplar aynı sürümden mi).
- Hâlâ bekleyen: K2/K3 komut metinlerinin açık onayı, ChatGPT model adı.

## 2026-12-07

- Kullanıcı `--degistir` + `--kosullar-ekle` + `ornek_kontrol.py` çalıştırdı,
  `yeni_ornekler.xlsx`'i yükledi. **13 değil 19 örnek değişti**: bilinen 13
  İngilizce + 6 Türkçe örnek (no 8, 61, 63, 70, 145, 197). Bu 6'sı Türkçe ve
  400–1500 karakter (Claude yedek dosyada kontrol etti); büyük olasılıkla
  seçim kuralının "boşluk kaybı ≥ 2" maddesine takıldılar (Ekim'de
  `sozluk_tr` yoktu, kontrol yapılamamıştı; örn. #70 "ÖzetAmaç:", #145
  "araştırmaktır.Yöntemler"). Bu 6 örneğin Claude K1 cevapları silindi
  (yedekte duruyor: `deney/kayit/deney_ornekleri_2026-12-04_claude_K1.json`).
- 19 yeni örneğin Türkçe özetleri Türkçe (Claude okudu: hepsi Türkçe metin).
- İngilizce özeti BOŞ olan yeni örnek: 7 (49, 66, 70, 107, 130, 145, 159) →
  bunlarda K3 gönderilemez. 200 içindeki toplam sayı kullanıcının ekran
  çıktısından alınacak.
- #75 "EN özet İngilizce değil" uyarısı YANLIŞ ALARM (metin İngilizce; içinde
  Kırşehir, Bozçaldağ gibi Türkçe yer adları var). Otomatik dil tahmininin
  zayıf noktası.
- K2/K3 metinleri: kullanıcı "bence tamam" dedi; mesajın devamı (Lee 2026)
  kesik geldi → kesinleşmedi.
- Kullanıcının ekran çıktısı: 19 örnek değişti; İngilizce özeti olan 128/200;
  "EN özet Türkçe görünüyor" uyarısı 7 örnekte (13, 43, 75, 93, 126, 135,
  186; #75 yanlış alarm). Seçenekler: (1) K3'ü ek örneklerle 200'e tamamla,
  (2) 128 ile devam. **Kullanıcı: 2.** yontem §9'a yazıldı. 6 şüpheli örnek
  gözle kontrol edilecek (gerçekten Türkçeyse K3'ten çıkarılır).
- 6 şüpheli örneğin (13, 43, 93, 126, 135, 186) İngilizce özet başları
  kullanıcı çıktısında görüldü: **hepsi İngilizce** (yanlış alarm; metinlerde
  Eskişehir, Günışığı, Rifâî gibi Türkçe adlar var). → K3 örneklemi **128**.
  Dil tahmininin bu zayıflığı (yer/özel adlar) sınırlılık değil, yalnızca
  kontrol aracının notu.
- K2 değişti (kullanıcı metni, "akademik"siz K1); kod adı `notr`.
  `deney_hazirla.py --kosullar-ekle` var olan dosyada eski `duzelt`
  komutunu, YALNIZCA hiç cevap yoksa, yenisiyle değiştirir (kopya dosyada
  denendi). claude_batch / api_yeniden_yaz / README güncellendi.
- K3'ün üç sorunu (kullanıcı) yontem §9'a yazıldı; karar bekliyor
  (Claude önerisi: çıkarılsın).
- K3 tutuldu; metin kullanıcıdan ("akademik"siz). `--kosullar-ekle` eski K3
  metnini, hiç çeviri cevabı yoksa, yenisiyle günceller. K3 analiz kuralı
  önerisi (Ü gövde sıklığı; K3↔yazar, K3↔K1) yontem §9'a — onay bekliyor.
  `ornek_kontrol.py`'ye EN kısa (<300) / kesik (noktalama yok) uyarısı.
- EN kısa özet eşiği 300 → **400** (kullanıcı: Türkçe özetle aynı alt sınır).
- EN özet kontrolü (400 eşiği): kısa yok, 8 "kesik olabilir". Kullanıcı
  onayıyla 6'sı K3 dışı (11, 25, 60, 100, 191, 193; beşi "(p" ile bitiyor →
  "<" kesintisi). `deney_hazirla.py --k3-haric` not düşer; claude_batch ve
  api_yeniden_yaz K3'te `k3_haric` olanları atlar (kopya dosyada denendi).
  K3 = 122. Sınırlılık: "<" kesintisi Türkçe özetlerde de olabilir.
- Claude K1 tamam: 19 yeni örnek toplandı (msgbatch_01TLN2tqEySCJtS1nZHb5TyK) → **200/200**, dönen model tek sürüm (claude-sonnet-5-5, 200). Sırada K2 (notr, 200) ve K3 (ceviri, 122).
- İkinci model: gpt-6.2-sol (kullanıcı ekran görüntüsü: $2/$10, düşünme kapatılamıyor). yontem §9'a yazıldı. Sırada 3 örnek denemesi.
- ChatGPT 3 örnek denemesi: hepsi 'stop', dönen model gpt-6.2-sol, ort. giriş 313 / çıkış 271 token, **düşünme token'ı 0** → istek başı ~0,0033 $; 522 istek ≈ 1,7 $ (tahmin).
- **Deney cevapları tamam (2026-12-07):**
  Claude (claude-sonnet-5-5, Batch): K1 200/200, K2 (notr) 200/200
  (msgbatch_01TmJNLwvwyA6R9Bv1nZtbYL), K3 (ceviri) 122/122
  (msgbatch_01WxyutcZ3uwq9cGhCaYQUzu); her koşulda tek dönen sürüm.
  ChatGPT (gpt-6.2-sol, tek tek): K1 200/200, K2 200/200, K3 122/122.
  Sırada: dosyanın yedeği (deney/kayit/), kalite kontrolü (20 örnek × model),
  sayım kurallarının (§9.1 ve K3 kuralı) onayı — sayımdan ÖNCE.
- Kullanıcı isteğiyle dal `main`e birleştirildi (ileri sarma, çakışma yok; 156 commit).

## 2026-12-14

- Proje yeni Claude oturumuna devredildi (çalışma dalı ve main aynı yerde).
- Elle kalite kontrolü tasarımı onaylandı (kullanıcı; hiçbir cevap okunmadan):
  K1+K2'den 20 örnek (her satırda 4 cevap), K3'ten ayrı 20; S1 E/K/H,
  S2 eklenme E/H, S3 çıkarılma E/H (eski S2 ikiye bölündü); kör düzen
  (A–D, gizli anahtar sayfası). yontem §9.1'e yazıldı.
- `cikti_kontrol.py` `excel` / `hesapla` buna göre yeniden yazıldı
  (`cikti_kontrol_elle.xlsx`); sahte veriyle denendi, gerçek veriyle
  çalıştırılmadı (deney dosyası kullanıcının bilgisayarında).
- Kullanıcı sordu: elle kontrolden önce yapılacak bir şey var mı? Sıra
  önerisi sohbette verildi (yedek → sayım kuralları onayı → otomatik → elle).
- Otomatik kontrol (kullanıcı çalıştırdı): boş/kısalmış/İngilizce kayma
  yok denecek kadar az (yalnız chatgpt_notr #106 ×0,68); çeviride 6 "BOŞ" =
  k3_haric örnekler (beklenen). Sayı farklarının çoğu biçim gibi görünüyor
  (aynı örnekler iki modelde); #169 1018→2018 (iki model de); Claude K1'de
  5 cevapta **Amaç:** kalın başlık. Metinler okunmadı.
- Kullanıcının yerel main'i GitHub'dan ayrışmış (1 yerel, 5 uzak commit);
  birleştirme ve yedek komutları verildi.
- **Sayım kuralları onaylandı** (kullanıcı; McNemar + BH, EKLENEN ≥ 10;
  10/3 sağlamlık; ortak = iki model; K1↔K2 doğrudan McNemar; DergiPark
  karşılaştırmasında Ü şartı yok + ters yön; K3 ↔ K2 asıl). yontem §9.1'e
  yazıldı. Uygulama ayrıntıları (tek yönlü, q = 0,05, BH ailesi vb.)
  Claude önerisi, onay bekliyor.
- Kullanıcı sordu: Ü listesine karar verildi mi? Hayır (131 gövdelik ortak
  karar yapılmamıştı). **Karar (kullanıcı): hocanın kör etiketleri esas;**
  kullanıcının etiketleri yalnızca ekte (A: +3,6/+1,1, daha önce görülmüştü).
  Hoca etiketleriyle sonuç henüz hesaplanmadı. Ortak karar artık engel değil;
  elle kontrole başlanabilir. yontem §6.4, karar_dokumu (22–24).
- `alt_sinir_govde.py`: varsayılan etiket dosyası hocanınki (`2_isaretleme`);
  aşırı yıllar kullanıcı dosyasının `bilgi` sayfasından; gövde kümeleri
  eşleşmezse durur. Yalnızca okuma kısmı denendi (379/379); alt sınır
  çalıştırılmadı. Ek için `--isaretleme <kullanıcı dosyası>`.
- Kullanıcı sordu: elle kontrol yerine metinleri vektöre çevirip
  karşılaştırmak? Claude: sayım zaten çift çift program; anlam korunması
  için vektör benzerliği yetersiz (olasılık→kesinlik, ters bulgu, sayı
  değişimi yüksek benzerlik alır). Ek ölçü olarak önerildi; **kullanıcı:
  yalnızca elle kontrol** (benzerlik ölçüsü eklenmedi).


## Diğer oturumun kayıtları (affectionate-mayer dalı: literatür, Lee/Kobak kartları, kısa gövde duyarlılığı; 2026-12-04 … 12-07 arası yazıldı, birleştirme 2026-12-17)

- Literatür okuma listesi başlatıldı: `notlar/literatur_listesi.md` (22 kaynak;
  düzey A/B/C, konu a–e, künye durumu). Kullanıcının yapıştırdığı kaynaksız
  metindeki (büyük olasılıkla başka bir yapay zekâ) kaynaklar eklendi;
  "MHEL-LLaMo" ve "Matsui" Claude tarafından tanınmadı, Bergin (2026) de
  tanınmadı → önce varlıkları kontrol edilecek. Okuma sırası (kullanıcı):
  önce Lee (2026) ve Kobak vd. (2025), sonra ikisinin kaynakçasından işe
  yarayanlar, sonra geri kalanlar; günde 1–2 kaynak. Bu oturumdan arXiv,
  Crossref ve Semantic Scholar'a erişim yok (ağ engeli).
- Lee (2026) için kullanıcının yapıştırdığı ikincil özet (birinci ağızdan,
  büyük olasılıkla yapay zekâ üretimi) `literatur.md`'ye okuma kartı olarak
  yazıldı; "tam metinden doğrulanmadı" işaretli. Listeye Holzwarth vd.
  (karışım modeli) ve Kiwi eklendi. Claude'un çıkardığı, yöntemimize
  etkisi olabilecek noktalar (KARAR DEĞİL, kullanıcıya sunuldu):
  yapılandırılmış öz başlıklarının analizden önce silinmesi; üslup/içerik
  ayrımında sözcük türüne dayalı otomatik kural (elle işaretlemeye sağlamlık
  karşılaştırması); dergileri ikiye bölen split-half seçim/ölçüm; deneyde
  eski nesil bir model; "yalnızca cila" koşulunun ayrı raporlanması;
  belge düzeyinde yerine geçme testi.
- Kobak vd. (2025) tam metni (arXiv v5, kullanıcının yapıştırdığı makine
  çevirisi, kaynakça listesi yok) okundu; okuma kartı `literatur.md`'de.
  Kaynakçasından 12 kaynak listeye eklendi (no 25–36); Matsui (2024)
  Kobak'ın kaynakçasında geçiyor (no 22 güncellendi). Claude'un bulduğu,
  bizim uygulamamızla farklar (KARAR DEĞİL): C hesabında Kobak'ın elle
  ayarlanan "yaygın küme"si ve iki kümenin ortalaması yok; Kobak ≥ 4 harfli
  kelime alıyor (biz ≥ 2); kirletici dize / öz başlığı temizliği bizde yok;
  Covid karşılaştırma ölçeği (2021 Δ) bizde yapılmadı.
- Kobak vd. kaynakçası (kullanıcı yapıştırdı, makine çevirisi): listedeki
  Kobak kaynaklarının künyeleri tamamlandı; 9 satır eklendi (no 37–45);
  ilgisi zayıf 25 kaynak gerekçesiyle "alınmayanlar" notunda. **Matsui
  (2024)** Kobak'a göre PubMed (İngilizce) çalışması; kullanıcının
  yapıştırdığı yapay zekâ metnindeki "Japonca akademik yazım" açıklaması
  yanlıştı → o metindeki diğer açıklamalar da (MHEL-LLaMo, Bergin, Antoun
  "çok dilli" iddiası) kaynaktan kontrol edilmeden kullanılmayacak.

### En kısa kelime uzunluğu (2026-12-04, devam)
- Kullanıcı ≥3 harf sınırı istedi. Claude işaretleme dosyasına baktı: Ü
  gövdelerinden 9'u (aç, bu, el, en, et, i, iç, iş, ön) 3 harften kısa ve
  "bu", "el" 2024–2025'te aşırı → sınır ana sonucu değiştirebilir.
- Claude önceki önerisini (yüzey kelimede filtre + Zemberek'i yeniden
  çalıştırma) geri aldı: aynı gövdeyi yazılışa göre bazen sayar.
- Karar: ana sonuç ön kayıttaki gibi; ≥3 gövde düzeyinde duyarlılık analizi
  (`alt_sinir_govde.py --en-kisa-govde 3`), yüzey kelime sayımında ayrı
  çıktı (`kelime_siklik.py --en-kisa 3`). Kullanıcı notu: Türkçede iki
  harfli kök çok, fiillerin çoğu üç harfli; Kobak'ın ≥4'ü bize uymaz.
- Sahte veriyle test edildi (sınır yokken 283, 3 ile 274 Ü gövdesi; n>1'de
  seçenek reddediliyor). Gerçek hesabı kullanıcı kendi bilgisayarında
  çalıştıracak.

## 2026-12-07
- Kullanıcı K2/K3 komutlarını Lee (2026) ile karşılaştırmak istedi. Lee'nin
  komut metinleri elimizde YOK (yalnızca yapay zekâ özetinde koşul adları:
  sıfırdan yazma, eşit uzunlukta yazma, cilalama, yeniden yazma, çeviri);
  tam metnin eki istendi.
- Claude eleştirisi (karar değil): K2 ("yalnızca yazım/noktalama/dil
  bilgisi, başka değişiklik yok") kendi amacını (kelimeler komuttaki
  "akademik" sözünden mi, modelden mi?) sınayamaz: değişiklik yasaklandığı
  için kelime eklenmemesi beklenir. Asıl kontrol: K1 ile aynı serbestlikte
  ama "akademik" sözü olmayan komut. K3: yön (İng→Tr) Türk yazarlar için
  gerçekçi değil; yazarın Türkçe özeti K3'ün tam karşılığı değil (taban
  sorunu); İngilizce özetler dil/uzunluk süzgecinden geçmemiş. Sıfırdan
  yazma koşulu yok (Lee'ye göre etkiyi asıl o üretiyor). Öneriler sohbette;
  kullanıcı kararı bekleniyor. K2/K3 henüz gönderilmedi.
- Kullanıcı Lee (2026) özgün metninin §3–§5.2'sini yapıştırdı → literatur.md
  yeni kart (tam metin). Yapay zekâ özetinin iki hatası/abartısı bulundu
  (karışım "tahmini" aslında senaryo; "dil bilgisi cilası" koşulu yok,
  koşul "içeriği değiştirmeden cilala"). Lee'nin koşulları K1/K2/K3 ile
  eşlendi; öneriler sohbette, karar kullanıcıda.
- Lee (2026) ayrıntıları ilgili notlara işlendi: yontem.md §6.2.2 (yeni,
  karşılaştırma notu; ön kayıt değişmedi), §6.5 (≥3 dayanağı), §9 (Lee
  pozitif kontrolü; K2/K3 önerilen metinler: kullanıcı "cilala" doğal değil
  dedi, K1'deki "akademik" Türkçede yaygın → K1 ana, K2 = K1 eksi
  "akademik", K3 yalın çeviri); makale_iskelet.md (katkı, yöntem, tartışma,
  sınırlılık, kaynak durumu); literatur_listesi.md (no 1, 23, 24).

## 2026-12-15

- Elle kalite kontrolü, **düzenleme sayfası tamam** (kullanıcı, kör;
  `cikti_kontrol.py hesapla`): S1 katı (E) claude 20/20, claude_notr 19/20
  (1 H), chatgpt 20/20, chatgpt_notr 19/20 (1 H); K hiç kullanılmadı.
  S2 ekleme yok: 20, 19, 20, 20 /20. S3 çıkarma yok: 20, 19, 19, 19 /20.
  Birleşik: model başına S1 39/40 %97,5 (Wilson 87–99,6); tüm düzenleme
  78/80 (91–99). **Çeviri sayfası henüz boş** (her alanda 60 boş hücre).
  Anahtar sayfası çeviri bitene kadar açılmayacak.

## 2026-12-16

- Elle kalite kontrolü **tamam** (kullanıcı, kör; çeviri sayfası da dolduruldu).
  Çeviri S1: claude_ceviri E 19, K 1, H 0; chatgpt_ceviri E 17, K 3, H 0.
  S2 ekleme yok 20/20 (iki model); S3 çıkarma yok claude 20/20, chatgpt 19/20.
  Birleşik çeviri: katı 36/40 %90 (Wilson 77–96), geniş 40/40 (91–100).
  Tüm 120 değerlendirme: S1 katı 114/120 %95 (89,5–97,7), geniş 118/120
  %98,3 (94–99,5). Düzenlemede K hiç kullanılmadı, çeviride 4 kez.
  Kullanıcı Excel'i `deney/kayit/cikti_kontrol_elle_2026-12-16.xlsx` ve
  çıktıyı `elle_kontrol_sonuc_2026-12-16.txt` olarak kaydetti (git'e
  gönderilecek). Olumsuz işaretlerin notları Excel'den okunacak.
- Kullanıcı `main`i GitHub'a gönderdi (abeef4e..5c07825; `gh auth login`
  ile). Depoda artık: tüm cevapların yedeği (12-07 ve 12-14), ham API
  cevapları, otomatik kontrol çıktısı, doldurulmuş elle kontrol Excel'i ve
  sonuç çıktısı. Çalışma dalı main ile birleştirildi.
- Elle kontrol notları (Claude okudu; anahtar açıldı, değerlendirme bitmişti):
  iki H da **bilgi çıkarma** (#45 claude_notr: cinsiyet–TMD anlamlı farkı
  eksik; #198 chatgpt_notr: "telif hakkı nedeniyle içerik incelendi" bilgisi
  eksik). Eklemeyle anlam bozulması yok. Çeviride 4 K: terim/vurgu
  ("nitelik kazanmıştır" olumlu çağrışım), alt boyutların atlanması,
  bir yerde kararsızlık; #178 notsuz. #144 claude_notr S2=E notsuz.
  Kullanıcı gözlemi (#188 chatgpt_notr): metin süslenmemiş, kısalmış.
  Tutarlılık notu: #142 (chatgpt, "12 dönem" bilgisi eksik) S1=E ama S3=E;
  #198'de benzer eksiklik H. Etiketler değiştirilmeyecek (kör değerlendirme
  korunur); makalede örnek olarak verilir.
- Kullanıcı açıklaması (#142): eksik olan tek bir kelime/ayrıntı ("12
  dönem"), büyük bir bilgi değil → anlam korunmuş (S1=E), çıkarma var
  (S3=E). #198'deki H ile tutarsızlık yok: orada eksik olan bir bulgu
  bilgisiydi. Tutarlılık notu bu açıklamayla kapandı.
- Kullanıcı onayı: sayım uygulama ayrıntıları (i–vi) ve hocanın B/D
  etiketlerinin Ü sayılmaması (yontem §9.1, §6.4 güncellendi).
  Kullanıcı isteği: kod sade dille açıklanacak; **kullanıcı "commitle"
  demeden commit yapılmayacak.**
- `deney/sayim.py` (yeni; kural 1–3): `govdele` (Zemberek, DergiPark'la
  aynı `ozet_coz`), `isaretci` (tek yönlü tam McNemar, b+c ≥ 10 ailesi,
  BH q < 0,05 ve b ≥ 10; 10/3 sağlamlık ve Jaccard; ortak K1 listesi),
  `k1k2` (iki yönlü tam McNemar + BH). İstatistik fonksiyonları bilinen
  değerlerle, bütün akış 40 örneklik sahte deneyle denendi (bu oturumda
  Zemberek kuruldu). Gerçek veriyle çalıştırılmadı.
- Kullanıcı düzeltmeleri: §9.1 başlığı "onay bekliyor" diyordu → onay
  tarihleriyle güncellendi; karar_dokumu 25. satır (uygulama ayrıntıları,
  12-16, sayımdan önce). Rakam→yazı sahte etki notu ve tanınmayan kelime
  raporu sayımdan önce §9.1'e yazıldı; `sayim.py isaretci` tanınmayan
  kelime oranını orijinal ve her model cevabı için yazdırıyor.


## 2026-12-16 (diğer oturum: vigilant-hawking dalı; birleştirme 2026-12-17)

- Kullanıcı (diğer oturumda yazılan) `deney/sayim.py`'yi incelemeye verdi:
  McNemar (tek/iki yön) ve BH, scipy/statsmodels ile birebir aynı; kural 1–3
  doğru. Eksikler: uygulama ayrıntılarının onayı notlarda "onay bekliyor"
  (kod 12-16 onay diyor); rakam→yazı ("8"→"sekiz") sahte EKLENEN olabilir;
  tanınmayan kelime oranı raporlanmıyor; dosya depoda yok.
- Kullanıcının danışman değerlendirmesi (6 madde): ana sonuç hoca
  etiketleriyle hesaplanmadı (bu haftanın tek kritik işi), özgünlük (Lee
  2026), kapsam genişlemesi, kappa 0,35, literatür ince, iki paralel oturum.
  Öneriler: kapsam dondurulsun, A/C/plasebo bu hafta, yazım hemen, tek
  oturum + günlük commit, hedef dergi seçilsin; takvim: Aralık sonu taslak
  hocada, Ocak sonu gönderim.
- Yapılanlar: `kapsam.md` DONDURULDU; yontem §6.2.2 — iki olası sonucun
  yorumu hesaplamadan ÖNCE yazıldı (kurallar değişmez).

## 2026-12-17

- Deney sayımı (kural 1–3) kullanıcı bilgisayarında çalıştırıldı
  (`govdele` 2026-12-16 04:29; `isaretci`, `k1k2`):
  * İşaretçi (ana kural / 10-3 sağlamlık / Jaccard): K1 claude 36/39/0,92;
    K1 chatgpt 33/33/0,83; K2 claude 11/15/0,73; K2 chatgpt 21/26/0,81.
    → eşik seçimi sonucu büyük ölçüde değiştirmiyor.
  * Tanınmayan kelime: orijinal %2,95; model cevapları %2,86–2,95; çeviri
    %3,6 → gövdeleme model metinlerinde de aynı kalitede.
  * ORTAK (K1, iki model) 21 gövde: amaç, ardından, ayrıca, aç, bakım,
    belirle, birlikte, biçim, bulgu, doğrultu, düzey, göster, ilişkin,
    incele, sapta, sun, sıra, taşı, yol, yürüt, önem. Yalnız claude 15,
    yalnız chatgpt 12. Sayı kelimesi (iki, sekiz…) listede yok.
  * K1↔K2 anlamlı fark: claude 26/39, chatgpt 4/34 (yönler tsv'de).
  * Kalıp parçalanması listede görünüyor (önem+taşı, yol+aç olası).
- **ANA SONUÇ, hocanın kör etiketleriyle** (kullanıcı çalıştırdı; 241 Ü
  gövde; çıktılar `analiz/alt_sinir_hoca_tum.txt`, `_kisa.txt`):
  * A (çapraz, ön kayıtlı ana ölçü): 2024'te seçilen 49 gövdeyle 2025:
    **+5,1 %** (tüm veri), **+5,7 %** (kısa panel); 2025'te seçilen 101
    gövdeyle 2024: **+1,7 %** / **+2,3 %**.
  * Plasebo A en büyük: +1,2 % (tüm) / +0,4 % (panel) → dört değer de
    ön kayıtlı kuralı GEÇİYOR. Plasebo dağılımı −5,1 … +1,2 (tüm veri):
    olumsuz yönde büyük sapmalar var (yorumda belirtilmeli; kural
    yalnızca en büyük değere bakıyor).
  * C (Kobak'la birebir, iyimser): 2024 +11,8 %, 2025 +15,5 % (panel
    10,7 / 15,4); plasebo C en büyük +7,3 / +7,5 → geçiyor. Aynı yıl
    seçiminin plasebo yıllarında da +2…+7 % ürettiği görülüyor
    (seçim yanlılığı; A'nın ana ölçü olma gerekçesi).
  * Karşılaştırma (ek): kullanıcı etiketleriyle A +3,6 / +1,1 idi →
    hoca etiketleriyle daha yüksek, yön aynı.
- İş bölümü (kullanıcı): yazım ve literatür ayrı bir oturumda; bu oturum
  yalnızca kod ve planlama. Literatür için kartopu yöntemi konuşuldu
  (asıl kaynak okunmadan atıf yok; ulaşılamazsa "aktaran").
- **Üç dal birleştirildi** (kullanıcı onayı; bu oturumun dalında, yerel):
  origin/main + vigilant-hawking (kapsam dondurma, §6.2.2 yorumlar) +
  affectionate-mayer (literatür, Lee/Kobak kartları, `literatur_listesi.md`,
  kısa gövde duyarlılığı kodu). Çakışmalar iki taraf korunarak çözüldü
  (her iki dala göre silinen satır: 0). Numara çakışması: iki oturum da
  §6.2.2 kullanmıştı → hoca etiketli yorum §6.2.2 kaldı, Lee notu §6.2.3
  oldu (makale_iskelet atıfları güncellendi; eski günlük kaydındaki "§6.2.2"
  Lee notunu kastediyor). `alt_sinir_govde.py` iki değişiklik birlikte
  çalışıyor (etiket okuma denendi; `--en-kisa-govde` varsayılanı ana sonucu
  değiştirmiyor). Önceki "~15 kaynak" sözü yanlıştı (yalnız main'e
  bakılmıştı); literatür dalında ~40 kaynaklık liste var.

## 2026-12-21

- Yazıma başlandı. Kullanıcı kararları: makale **Türkçe** yazılacak (gönderilecek
  dergi İngilizce isterse o zaman düşünülecek); metin **Word (.docx)** olarak
  tutulacak. Genel biçim (Claude önerisi, dergi belli olunca uyarlanacak):
  A4, Times New Roman 12 punto, 1,5 satır aralığı, iki yana yaslı, kenar
  boşlukları 2,5 cm; bölüm sırası IMRaD (Giriş, Veri ve Yöntem, Bulgular,
  Tartışma, Sınırlılıklar, Sonuç), Öz + Abstract, Kaynaklar, Ekler.
- `makale/makale_taslak.docx` iskeleti oluşturuldu (bölüm başlıkları ve gri
  köşeli parantezli "yazılacak" notları; henüz gerçek metin ve rakam yok).
  Bölüm içerikleri `notlar/makale_iskelet.md` maddelerinden alındı.
- Sıradaki: hangi bölümden başlanacağı kullanıcı kararı (öneri: Veri ve
  Yöntem, çünkü notları hazır). Hedef dergi seçimi hâlâ açık.
- Makale 2.1 (Veri) yazıldı (`makale/makale_taslak.docx`; 5 paragraf, kaynak
  gereken yerler [KAYNAK] işaretli, kullanıcı ekleyecek). Kullanıcı anlatımı:
  veri DergiPark OAI arayüzünden indirildi; temizlik en zor aşamaydı, kalan
  hatalar Sınırlılıklar'a yazılacak. Yıl doğrulaması `toplama/yil_dogrulama.py`
  (27 Kasım, 146 makale = 73 + 73, kör, makale sayfasından; Google değil).
  Taslakta düzeltildi: doğrulamada karşılaştırılan künye (sayı) yılıdır.
- Makale 2.2 (Aşırı kelime ve gövde düzeyi) taslağı yazıldı (5 paragraf:
  yöntem+formül, Kobak uyumu, gövde düzeyi, dergi paneli, 2025 taban notu).
  Kullanıcı üç soruyu (birleştirme listesi, formül, uzunluk) yanıtlamadı;
  varsayılanlarla yazıldı: formül metinde, ~550 kelime, birleştirme listesi
  kararı yazılmadı (yalnız Zemberek tutarsızlığı olgusu). Kullanıcı onayı
  bekliyor. Dergi istatistiği (hakem süreleri, 2025) paylaşıldı; dergi adı
  belli olmadığı için dergi_secimi.md'ye henüz eklenmedi.
- 2.1'deki "DergiPark yaygın" iddiası çıkarıldı; kullanıcının verdiği kaynak
  eklendi: TÜBİTAK ULAKBİM (t.y.), DergiPark hakkında,
  https://dergipark.org.tr/tr/pub/page/about (Claude sayfaya erişemedi;
  içeriği kullanıcı doğrulayacak; erişim tarihi eklenecek).
- Kaynak eklendi: Tamer, Övgün ve Yalçıntaş (2020), "Akademik büyük veri ve
  bilimsel bilgi üretimi: DergiPark örneği", Ankara Üniversitesi Sosyal
  Bilimler Dergisi 11(1), 93–110, doi:10.33537/sobild.2020.11.1.10 (kullanıcı
  ilk sayfa görüntüsünü verdi). Claude yalnızca öz/abstract'ı gördü; tam metin
  okunmadı. 2.1 ilk cümlede DergiPark'ın tanımı için kullanıldı. Tam metin
  Giriş/Tartışma'da (veri sahipliği bağlamı) değerlendirilebilir.
- Tamer vd. (2020) sonuç bölümünden pasaj (kullanıcı yapıştırdı; sayfa no yok):
  "DergiPark ... ulusal akademik büyük veriyi bünyesinde barındırmaktadır";
  "bedava erişim". 2.1 gerekçe cümlesine yalnızca bu olgu eklendi (uyarlama,
  doğrudan alıntı değil). Yazarların öngörüleri ("düşünüyoruz") olgu gibi
  kullanılmadı.

## 2026-12-23

- Kullanıcı başka bir projeden örnek rapor biçimi verdi (ne yaptım / neden /
  çıkan cevap tablosu + günlük örnekli terim açıklamaları + hocaya anlatış
  sırası). DergiPark için aynı biçimde 2 sayfalık PDF yazıldı:
  `makale/dergipark.pdf` (önce hoca_gorusmesi_ozet.pdf, kullanıcı isteğiyle yeniden adlandırıldı) (rakamlar yontem.md, alt_sinir_hoca_tum.txt
  ve sayim_ozet.txt'den; eşiklerin kimin seçimi olduğu raporun sonunda).
  Hocaya gitmeden kullanıcı kontrol edecek. Bootstrap/permütasyon örnekleri
  bu projede kullanılmadığı için rapora alınmadı.
- Makale 2.3 (Üslup/içerik işaretlemesi) için plan sunuldu; kullanıcı
  kararları (etiket sunumu, hoca adı yerine "ikinci işaretleyici", uzunluk,
  2.2'deki TR Dizin cümlesinin daraltılması) bekleniyor; Word'e yazılmadı.
- Kullanıcı isteğiyle `makale/dergipark.pdf` (2 sayfa kısa rapor) gönderildi ve
  açıklamalı sürüm `makale/dergiparkaçıklamalı.pdf` (3 sayfa; uydurma sayılı
  örnekler "uydurma" diye etiketli, gerçek rakamlar notlardan) hazırlandı.
  Deney sayım kuralı raporda ilk yazışta yanlıştı (3 kat kuralı ana kural
  sanılmıştı); düzeltildi: ana kural McNemar + BH, EKLENEN ≥ 10; 10/3 sağlamlık.

## 2026-12-25

- Makale 2.3 (Üslup/içerik işaretlemesi) yazıldı (5 paragraf, ~380 kelime):
  havuz ve etiketler, iki işaretleyici ve kappa 0,35, Kobak kontrol seti,
  "ikinci işaretleyicinin etiketleri esas" kararı ve gerekçeleri, zamanlama
  dürüstlüğü notu. Kullanıcı dört soruyu yanıtlamadığı için varsayılanlar
  kullanıldı: danışman metinde "ikinci işaretleyici" diye anılıyor (anonimlik),
  yazarın etiketleri Ek 3'te karşılaştırma olarak. Kontrol seti kappa değerleri
  notlarda bulunamadı → [eklenecek] işareti kondu.
- 2.2'deki TR Dizin cümlesi daraltıldı: gerekçe notlardaki gibi "sağlık
  bilimleri dergilerinden yılda ≥12 araştırma makalesi"; güncel ölçüt
  kullanıcı tarafından doğrulanacak.
- Makale 2.4 (Alt sınır ve plasebo) yazıldı (6 paragraf, ~520 kelime):
  Δ = p − q tanımı, A (çapraz seçim, %10), C (Kobak birebir), plasebo kuralı,
  A1–A3 ve H-İng (tek cümle), kural zamanlaması (22 Kasım / 28 Kasım /
  16 Aralık; plasebo kuralı ana A sonuçları görüldükten sonra eklendi, açıkça
  yazıldı). Kullanıcı dört soruya "tamam" dedi, Claude'un önerileri
  uygulandı: Lee'nin iki önerisi (tek kelime sınırı, dergi kümeli bootstrap)
  eklenmedi, Sınırlılıklar'da geçecek. %5 / %20 sağlamlık sonuçlarının
  hesaplanıp hesaplanmadığı notlardan doğrulanamadı → [eklenecek] işareti.
  PDF yenilendi (`makale/makale_taslak.pdf`). Commit yok.
- DÜZELTME (Claude hatası): hoca raporlarında (`dergipark.pdf`,
  `dergiparkaçıklamalı.pdf`) K2 "yalnızca yazım/dil bilgisi" diye yazılmıştı;
  doğrusu: K2 = K1 komutunun "akademik" sözleri çıkarılmış hali (7 Aralık
  değişikliği; yontem §9). İki PDF düzeltilip yeniden üretildi.
- Makale 2.5 (Yeniden yazım deneyi) yazıldı (6 paragraf, ~620 kelime; önerilen
  550–600'e yakın): örneklem,
  modeller (claude-sonnet-5-5, gpt-6.2-sol, adlar açık yazıldı), K1/K2/K3
  komut metinleri (K1 koddan doğrulandı), elle kalite kontrolü, sayım
  kuralları, sınırlılıklar. Deney kural 4 ve 5 henüz hesaplanmadı (sonra).
- Eksikler `notlar/makale_eksikler.md`'ye yazıldı (kullanıcı: bugün yalnızca
  yazım, eksikler yarın düzenlenecek).
- Makale Ek 4 (K1/K2/K3 komutlarının tam metni, model sürümleri) ve Ek 5
  (örnek no 189: K1, K2, K3 için ikişer model cevabı) yazıldı. Örnek: üçünde
  de cevabı olan 122 özetten sabit tohumla (20261225; tohumu Claude seçti,
  tek çekiliş) rastgele. Atıf: Aslan, D. ve Özbilgin, İ. G. (2021), Journal
  of Information Systems and Management Research 3(2), 7–14 (künye
  kullanıcıdan; Claude doğrulayamadı). Kullanıcı onayı bekliyor: seçim,
  tohum. Tohumun seçim sonrası değiştirilmediği, cevaplara bakılarak
  seçilmediği doğru: çekiliş cevaplar yazdırılmadan önce yapıldı.
- Kullanıcı kararı (25 Aralık): ekler için "her şeyi koyalım, venue formatına
  sığmazsa çıkarırız"; Ek 5 örnek seçimi (sabit tohum, üç koşulda ortak, tek
  çekiliş) onaylandı. Ek 5'e İngilizce özet (K3 girdisi) eklendi.
- Kullanıcı kararı (25 Aralık): 2026 doğrulaması ana makalede "ek doğrulama";
  yetişmezse ikinci makale. Plan eksikler.md'de, karar kapsam.md'ye eklendi.
  Açık: kısmi 2026'ya daha önce bakıldı mı (kullanıcı yanıtlamadı).
- Kullanıcı (25 Aralık): kısmi 2026'ya baktığını hatırlamıyor; veri Ocak'ta
  çekilecek; ek mi ikinci makale mi olacağına danışman karar verecek. Notlarla
  kontrol: 2026 için yalnızca makale sayısı ve ortalama özet uzunluğu (186
  kelime) görülmüş, işaretçi sonucu görülmemiş. Ön kayıtta bu açıkça yazılacak.
- Kullanıcı kararı (25 Aralık): 2026 verisi ikinci makale olacak; dergileri
  türlerine göre de bakabiliriz. Alan bilgisi elde yok, yöntem seçimi sonraya
  (ön kayıtla). Önceki "ek doğrulama" kararı bununla değişti (eski satırlar
  duruyor).
- Makale Bölüm 3.3 (Alt sınır) ve Tablo 2 yazıldı (6 paragraf + tablo). Sayılar
  `analiz/alt_sinir_hoca_tum.txt` ve `_kisa.txt` dosyalarından birebir:
  A 2025 +5,1 (49 gövde), A 2024 +1,7 (101); kısa panel +5,7/+2,3; en büyük
  plasebo +1,2 (kısa +0,4); C 2024 +11,8, 2025 +15,5, plasebo +7,3 (kısa +7,5).
  Metne açıkça yazıldı: 2024 marjı dar (0,5 puan), plasebo kümeleri küçük
  (2–19 gövde), kural yalnız en büyük değere bakıyor, tavan etkisi, 2025
  tabanı 2023. C Kobak %13,5 ile doğrudan kıyaslanmadı (keşif amaçlı).
  Ön kayıtlı yorum (16 Aralık) aynen kullanıldı; Korece ile büyüklük/zaman
  kıyası Lee (2026) sayılarıyla Bölüm 4'te doğrulanacak (henüz doğrulanmadı).
  Yazar etiketli A değerleri (+3,6/+1,1, plasebo +0,2) günlük kaydından alındı;
  Ek 3 için betikle yeniden hesaplanıp doğrulanacak.
- Makale Bölüm 3.4 (İngilizce özetler) ve Tablo 3 yazıldı. Tek kayıtlı sonuç:
  2 Aralık yıllık aşırı kelime sayıları (kelime düzeyi, tüm veri; δ>0,01 ve
  ≥30 özet; TR/EN). H-İng (1): "daha büyük" desteklenmedi (2025/2018–2022
  ortalaması TR ×7,7, EN ×3,6); "daha erken" belirsiz (EN 2023: 3→44 ama
  2020–21'de 110+; TR 5→7). Okuma ölçüsü Claude'un önerisi, sonuçlar
  görüldükten sonra kullanıldı → metinde "sonuç öncesi sayılmaz" yazıldı.
  EKSİK: İngilizce ön kayıtlı aday liste sonucu notlarda yok; EN alt sınır
  hesaplanmadı (EN kelimeler işaretlenmedi); H-İng (2) kapsam dışı. TR 2025
  ≥30 değeri kayıtlarda 2.788 ve 2.789 (çalıştırma 2 Aralık: 2.788 kullanıldı).
- Makale Bölüm 3.5 (Deney) ve Tablo 4 yazıldı: K1 Claude 36 / ChatGPT 33
  işaretçi, ortak 21 (liste metinde), yalnız Claude 15, yalnız ChatGPT 12;
  K2 Claude 11 / ChatGPT 21; K1↔K2 doğrudan: Claude 39 gövdenin 26'sında
  fark anlamlı (25 K1>K2), ChatGPT 34'ün 4'ünde (hepsi K1>K2). Kaynak:
  deney/sayim_ozet.txt, sayim_isaretci.tsv, sayim_k1k2.tsv. EKSİK: kural 4
  (DergiPark örtüşmesi) ve kural 5 (K3 Ü sıklığı) hesaplanmadı. Dikkat:
  Claude K1'in 5, K2'nin 2 cevabında kalın "Amaç:" başlığı var; sayımda
  ayıklanmadı (kod kontrol edildi) → "amaç/bulgu" eklemeleri kısmen biçimden
  olabilir; metne sınırlılık olarak yazıldı. Ortak 21 gövdenin Ü/İ etiketi yok.
- Gün sonu (25 Aralık): yarın için öneriler ve açık kararlar
  `notlar/makale_eksikler.md` sonundaki "YARIN İÇİN ÖNERİLER" başlığına yazıldı
  (sıra: kullanıcı hesapları → 3.1/3.2 → 3.6 → Tartışma → Sınırlılıklar/Sonuç/
  Giriş/Öz). Kullanıcı "commitle" dedi.
- Geng & Trotta (2024) okundu (okuma kartı literatur.md). Kullanıcı kararı:
  azalan kelimeler Tartışma'ya ve gelecek çalışmaya eklenecek. Taslağa gri not
  eklendi; gelecek çalışma maddeleri eksikler.md'de toplandı. Commit yok.
- Kullanıcı kararı: "Gelecek çalışma" ayrı başlık, azalan kelimeler Sınırlılıklar'a da.
  Taslakta 5. Sınırlılıklar'a gri notlar, yeni 6. Gelecek çalışma (gri maddeler),
  Sonuç 7. oldu. Maddeler Claude'un listesi; kullanıcı onayı bekliyor.
- Koo, Kim, Kim (2026) bulunamadı (kullanıcı + Claude iki web araması); notlarda
  "bulunamadı, kullanılmayacak" diye işaretlendi, Tartışma'da yalnızca Lee ile
  karşılaştırma. Kullanıcının yapıştırdığı Park vd. arXiv:2608.27035 Korece
  sözcük öbeği ayrıştırma makalesi konumuzla ilgisiz.
- Liang vd. (2024) okundu (kullanıcı yapıştırdı, Türkçe çeviri, arXiv v1); okuma kartı
  literatur.md'de. Çıkarımlar: aynı aile farklı tahmin edici; yanlış pozitif tabanı
  ≈ plasebo; alan farkı (bilgisayar yüksek, matematik düşük) kullanıcının alan
  hipotezini destekleyen tutarlı kanıt; sayılar özgün PDF'ten doğrulanacak.
- Liang vd. (2024) özgün İngilizce v1 metni de yapıştırıldı: sayı tutarsızlığı (giriş
  bölümü vs §5.1) özgün metinde de var, çeviri hatası değil; özet α sayıları tutarlı.
  Okuma kartı güncellendi.
- Kullanıcı fikri (26 Aralık): makale okumak ve içerik ayırmak için yerel model
  ("bot"); gelecek için `notlar/fikirler.md`'ye yazıldı (riskler ve doğrulama
  önerisiyle). Karar değil, not.
