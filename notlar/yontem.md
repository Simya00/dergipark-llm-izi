# Yöntem Notu

Makalenin yöntem bölümüne temel olacak, her adımın **ne yaptığını**,
**eşiklerini** ve **gerekçesini** anlatan not. Eşiklerin kimin seçimi olduğu
ve doğrulanıp doğrulanmadığı ayrıca belirtilir. Kod değiştikçe güncellenir.

Son güncelleme: 2026-10-25

---

## 1. Veri toplama

- **Kaynak:** DergiPark'ın açık OAI-PMH arayüzü
  (`https://dergipark.org.tr/api/public/oai/`), `oai_dc` biçimi. İzin
  gerektirmez. Kod: `toplama/oai_topla.py`.
- **Kapsam:** Tüm arşiv, filtresiz (arayüzün tarih süzgeci kayıt değişiklik
  tarihine göre çalıştığı ve tüm kayıtların tarihi yenilendiği için
  kullanılamıyor; yıl ayıklaması sonradan yapıldı).
- **Toplama tarihi:** 23–25 Ekim 2026. **Sonuç:** 8.468 sayfa, 844.745 makale,
  3.124 dergi.
- **Sunucu sorunları:** Hız sınırı (HTTP 429) için uyarlanır bekleme
  (temel 3 sn); geçici kesintiler için 12 deneme (~40 dk); bozuk XML için
  onarım (bir sayfada 4 kayıt okunamadı ve atlandı).

## 2. Ayrıştırma ve metin temizliği (`toplama/oai_ayristir.py`)

- HTML kaçışları çözülür (`&#039;` → `'`), HTML etiketleri atılır. **Yalnızca
  gerçek etiketler** (`<p>`, `<br>`, `<span …>` gibi; `<`'den hemen sonra
  bilinen etiket adı) silinir. **Hata düzeltmesi (2026-10-27):** ilk kural
  `<` ile `>` arasındaki her şeyi siliyordu; istatistik yazan özetlerde
  "p<0,05 … p>0,05" arasındaki metin kayboluyordu (doğrulamada kullanıcı
  #30'da fark etti, makale sayfasıyla karşılaştırarak doğruladı).
  **Etkilenen öz: 7.376** (eski kural ≥20 karakter fazladan silerdi);
  düzeltildi.
- Dergi, makale URL'sindeki kısa addan belirlenir (`dergi_kodu`).
- Cilt/sayı `dc:source` alanından ("Vol. X No. Y") okunur.

## 3. Yayın yılı

### 3.1 Arşiv (toplu yükleme) sorunu
- **Sorun:** Dergiler DergiPark'a geçerken eski sayılarını toplu yüklemiş;
  bu makalelerin `dc:date` alanı yayın değil yükleme tarihi. Sayfalardan
  elle doğrulandı: `ogusbd` Cilt 10 gerçekte 2009 (görünen 2014), `ogummf`
  Cilt 10 gerçekte 1997 (görünen 2017).
- **Kural:** Aynı dergide aynı gün **≥3 farklı cilt** yüklenmişse o gün toplu
  yüklemedir; bu makaleler ve cildi, toplu yüklenen en büyük cilde eşit ya
  da küçük olan makaleler **arşiv** sayılır ve yılsız bırakılır (analiz dışı).
- **Neden yıl tahmin edilmiyor:** Cilt numarasından yıl hesaplamak `ogummf`'de
  tutmadı (dergi her yıl düzenli cilt çıkarmamış); yanlış yıl, yılsız
  bırakmaktan daha zararlı.
- **Eşik:** "≥3 farklı cilt" Claude'un seçimi; ESOGÜ pilotunda ve ilk ara
  çıktıda beklenen dergileri yakaladı. Elle doğrulama: yok (yapılabilir).

### 3.2 Yılla numaralanan ciltler
- Bazı dergiler cildi yıl olarak numaralıyor (`bmj`: "Vol. 2014"). Cilt
  1900–2100 arasındaysa yayın yılı olarak kullanılır ve arşiv hesabına
  katılmaz.

### 3.3 Geçersiz yıllar
- 1990–2027 dışındaki yıllar (1902, 2068 gibi veri giriş hataları) yılsız.

### 3.4 Yıl tanımı ve elle doğrulama (2026-11-27/28)

- **Tanım (kullanıcı onayı bekleniyor; Claude önerisi): yıl = makalenin
  DergiPark'taki ÇEVRİM İÇİ YAYIN yılı** (OAI dc:date; sayfadaki
  "Yayımlanma Tarihi"), sayı (künye) yılı DEĞİL. Teşhis: yanlış çıkan
  makalelerde dc:date tek tarih ve sayı yılından aylar önce (ör. 2020-10-22 →
  2021 Cilt 12 Sayı 1). Gerekçe: yazım zamanına daha yakın; LLM etkisini
  şişirmez, olsa olsa erkene çeker.
- **Doğrulama (`toplama/yil_dogrulama.py`, kör, tohum 20261127, kullanıcı):**
  B) analize giren 73 makale: çevrim içi yıl = künye yılı 50/73 (%68,5;
  Wilson 57,1–78,0); fark ±1 yıl içinde 72/73; 21 yanlışın yönü künye = +1.
  A) arşiv sayılan 73 makale: kural doğru (künye yılı < kayıttaki yıl)
  42/69 (%60,9; Wilson 49,1–71,5); 4'ünde kayıtta yıl yok. **Arşiv kuralı
  ("≥3 cilt", Claude'un seçimi) zayıf:** yanlış yıl vermez ama tarihi doğru
  makaleleri de dışlar. Dışlanan TR özetli makale analize girenlere göre
  kabaca 2018 ~%15, 2019 ~%17, 2022 ~%7, 2024 ~%3, 2025 ~%2 → kayıp taban
  yıllarında büyük; dergi bileşimini kaydırabilir (2018 plasebosunun yüksek
  çıkmasıyla ilişkili olabilir). Denetim: kısa panel (sabit dergiler) her
  sonuç için sağlamlık satırı olarak raporlanır.

**Sonuç (tam veri):** Güvenilir yıllı makale 2021: 57.347, 2022: 58.172,
2023: 58.416, 2024: 60.547, 2025: 65.057, 2026 (kısmi): 22.149.

## 4. Öz dili temizliği

**Temizlik sonrası tam veri (2026-10-27, `oai_ayristir.py` raporu):**
öz başına `dil_kaynagi`: etiket 1.243.627; etiket düzeltildi 32.264; iki
dilli bölündü 27.502 parça (~13.750 alan); bozuk/Latin dışı 7.870; diğer
dil 3.230. Öz dilleri: Türkçe 667.475, İngilizce 635.918. Özü olmayan makale
46.540 (toplam 844.745).

### 4.1 Ölçüm (temizlik öncesi, `toplama/dil_kontrol.py`)
| | Sayı | Oran |
|---|---|---|
| TR etiketli, metin İngilizce | 21.345 | %3,17 |
| TR etiketli, iki dilli | 9.334 | %1,38 |
| EN etiketli, metin Türkçe | 12.264 | %1,96 |
| EN etiketli, iki dilli | 4.508 | %0,72 |

TR→EN yanlış etiket yıllara göre sabit (~%3/yıl, 2017'den beri) → yıllık
karşılaştırmayı çarpıtmaz. İki dilli alanlar zamanla azalıyor (2016: 1.017,
2025: 58). Örneklerde ayrıca bozuk kodlamalı metin ve Almanca özetler var.

### 4.2 Cümle düzeyinde dil tespiti
- Metin `.`, `?`, `!` sonrasında cümlelere bölünür.
- Her cümle için **Türkçe puanı** = listedeki Türkçe işlev kelimesi sayısı
  (ve, bir, bu, ile, için, olarak... 22 kelime) + 2 × (ğ, ı, ş, İ harfi
  sayısı); **İngilizce puanı** = listedeki İngilizce işlev kelimesi sayısı
  (the, and, of, in, is... 21 kelime). Yüksek olan dil seçilir; eşitlikte ya
  da 4 kelimeden kısa cümlede karar verilmez. Almanca/Fransızca işlev
  kelimeleri baskınsa "diğer".
- Gerekçe: İşlev kelimeleri konudan bağımsızdır; ğ/ı/ş/İ İngilizcede yoktur.
  Türkçe metindeki İngilizce terimler ("machine learning") kararı
  değiştirmez.
- Bilinen zayıflık: Türkçe yer/kişi adı çok geçen İngilizce cümle Türkçe
  sanılabilir; kısaltmalar ("vb.", "Dr.") cümleyi böler.

### 4.3 Kararlar
- **Bozuk metin:** Harflerin **>%20**'si Türk alfabesi + İngiliz alfabesi +
  Batı Avrupa harfleri dışındaysa atılır (PDF'ten bozuk kodlamayla
  kopyalanmış metin, ör. "^ŝŶĂŶ 'ƺůŚĂŶ͛ŦŶ").
- **Yanlış etiket:** Cümlelerin (kelime ağırlıklı) **≥%80**'i etiketin
  tersi dildeyse etiket düzeltilir.
- **İki dilli:** Her iki dilde **≥2 cümle** ve azınlık dil **≥%20** ise alan
  bölünür: Türkçe cümleler Türkçe öze, İngilizce cümleler İngilizce
  abstract'a; dili belirsiz cümle önceki cümlenin diline katılır. "≥2 cümle"
  şartı, tek bir yabancı alıntı cümlesi yüzünden bölmemek için.
- **Diğer dil:** Metnin yarısından fazlası Almanca/Fransızca ise ayrılır.
- **Belirsiz:** Hiçbiri değilse DergiPark etiketine **dokunulmaz**
  (şüphede orijinal veri korunur).
- Baştaki "Özet", "Öz", "Abstract" başlıkları atılır ("Özetle",
  "Özellikle" gibi kelimeler korunur).
- Her değişiklik `dil_kaynagi` alanında kayıtlıdır (`etiket_duzeltildi`,
  `iki_dilli_bolundu`, `bozuk_metin`, `diger_dil`).
- **Eşikler** (%80, %20, ≥2 cümle, %20 bozuk) Claude'un seçimi.
  **Doğrulama: yapılacak** — `toplama/dil_dogrulama.py`: 5 kategoriden
  (etiket düzeltildi, iki dilli bölündü, bozuk, diğer dil, dokunulmadı)
  rastgele 50'şer öz (sabit tohum 20261025, kategoriler karışık sırada)
  kullanıcı tarafından E (doğru) / K (kısmen: karar doğru, küçük pürüz,
  ör. bölmede sınırdaki bir cümle yanlış tarafta) / H (yanlış) işaretlenir;
  "sadece E" ve "E+K" doğrulukları ayrı raporlanır; kategori başına doğruluk ve %95
  Wilson güven aralığı raporlanır. "Dokunulmadı" kategorisi kodun
  kaçırdığı sorunları ölçer. (50 örnekte 48 doğru → %96, aralık %86,5–98,9.)

  **1. doğrulama sonucu (düzeltmelerden ÖNCE; kullanıcı, 2026-10-27;
  250 örnek, `toplama/dil_dogrulama.xlsx`):**
  | Kategori | Doğru | Oran | %95 aralık |
  |---|---|---|---|
  | Etiket düzeltildi | 45/50 | %90 | %78,6–95,7 |
  | İki dilli bölündü | 16/50 | **%32** | %20,8–45,8 |
  | Bozuk / okunamaz | 50/50 | %100 | %92,9–100 |
  | Diğer dil | 49/50 | %98 | %89,5–99,6 |
  | Dokunulmadı | 50/50 | %100 | %92,9–100 |
  - İki dilli bölmedeki hataların neredeyse tamamı sınırda (TR ve EN öz
    arasındaki geçiş yanlış yerde; "Abstract"/"Keywords" yanlış tarafta).
    → Düzeltmeler (başlık kelimeleri, tek geçiş noktası, kısaltmalar,
    büyük harf bölmesi) bu kategori için gerekli.
  - "Bozuk" kategorisindekilerin çoğu aslında bozuk değil, Arapça/Yunanca/
    Kiril alfabesinde metin; analiz dışı kalmaları doğru, kategori adı
    "Türkçe/İngilizce dışı alfabe veya bozuk" olarak düzeltilmeli.
  - "Dokunulmadı"da hiç kaçırılmış dil sorunu bulunmadı.

### 4.4 İki dilli alanların yerel LLM ile bölünmesi (pilot, `toplama/llm_bol.py`)
Kural tabanlı bölme %32 doğru çıktığı için (§4.3) denenen alternatif
(kullanıcı kararı, 2026-10-31).
- **Model:** yerel, Ollama üzerinden (`gemma4:latest`, `llama3.1:latest`;
  kullanıcının bilgisayarı: RTX 5060 Laptop 8 GB, 32 GB RAM). temperature 0,
  seed 20261031, num_ctx 8192; cevap JSON şemasına zorlanır. Komutun tam
  metni koddadır (`KOMUT`), test setinde değiştirilmez.
- **Metin değiştirilmez:** Model iki parçayı yazar; parçalar art arda konup
  (boşluklar yok sayılarak, Unicode NFC) orijinalle harf harf karşılaştırılır.
  Tek harf farkında sonuç reddedilir. Kabul edilirse parçalar **orijinal
  metinden** kesilir (modelin yazdığı metin veriye girmez). Model yalnızca
  böler; kendi kararına ("emin değilim") yer yok, doğru/yanlış kararını
  kullanıcı verir (kullanıcı kararı, 2026-10-31). Tek otomatik red, metnin
  değiştirilmesidir (o zaman orijinalden kesilemez).
- **Ayar seti:** 1. doğrulamadaki 50 iki dilli örnek (komut burada denenip
  düzeltilebilir). **Test seti:** bu makaleler hariç rastgele 100 iki dilli
  alan (tohum 20261031); komut ve model test öncesi sabitlenir.
- **Doğrulama:** kullanıcı, yalnızca D (doğru) / Y (yanlış); "kısmen" yok.
- **Kabul eşiği (kullanıcı, veriden önce):** test setinde **≥98/100 doğru**
  (98/100 → %95 Wilson %93,0–99,4). Altında kalırsa iki dilli alanlar analiz
  dışı. Reddedilen örneklerin yanlış mı sayılacağı / kapsamın ayrı mı
  raporlanacağı: karar bekliyor (kod ikisini de hesaplıyor).
- **Komut sürümleri** (eski sürümler kodda korunur, `KOMUTLAR`; çıktı
  dosyası sürüm adını taşır):
  - v1: ilk komut. Ayar setinde gemma4 43/52, llama3.1 20/52 harf
    kontrolünden geçti.
  - v2: v1'in 9 reddinden sonra (3 yazım/büyük harf düzeltmesi, 4 başlık /
    "Başlık:" satırı silme, 2 bozuk karakter temizliği) iki kural eklendi:
    hiçbir şeyi düzeltme; özet gibi görünmeyen kısımlar (başlık vb.) dahil
    hiçbir şeyi silme, kendi dilinin tarafına koy.
  - v2 sonucu (ayar, gemma4): 46/52 harf kontrolünden geçti; kalan redlerin
    ikisi kopyalama hatası ("saptanan"→"saptananan"), ikisi bozuk karakter
    (`\'`, `¬`), ikisi silme.
  - v3 sonucu (ayar, gemma4): 51/52 kabul, ~1,4 sn/alan (red: orijinaldeki
    yazım hatasını model düzeltti, başlangıç bulunamadı).
  - v3: model metni KOPYALAMAZ; yalnızca ikinci özün ilk 8 kelimesini
    (8: Claude'un seçimi) ve ilk özün dilini yazar. Kod bu kelimeleri
    orijinalde (boşluklar yok sayılarak) arar; tam olarak bir kez bulunursa
    orijinal o noktadan kesilir. Bulunamazsa ya da birden fazla yerde
    bulunursa reddedilir (teknik red; doğruluk kararı yine kullanıcıda).
    Bilinen sınır: tek kesim noktası, TR–EN–TR gibi metinleri bölemez.
  - v3 elle doğrulama (ayar, kullanıcı): 39/50 D (%78). Hatalar: ikinci
    özün başlığı yanlış tarafta (5), dil iki kez değişiyor — ör. bmj
    dergisinde EN özün sonunda "Turkish Başlık: … Anahtar Kelimeler: …" (4),
    metin aslında tek dilli, eski kural iki dilli sanmış (3).
  - v4: model metnin TÜM dil parçalarını sırayla listeler (her parçanın ilk
    8 kelimesi + dili). Kod her başlangıcı bir öncekinden sonra arar (tam bir
    kez bulunmalı), orijinali bu noktalardan keser; TR parçalar TR öze, EN
    parçalar EN öze (sırayla) gider. İlk parça metnin başından başlar.
    Başlık, kendisinden sonra gelen öze aittir. Taraflardan biri boş kalırsa
    alan **bölünmez** (`tek_dil`; mekanik kontrol), kullanıcı "tek dilli mi"
    diye D/Y işaretler.
  - Test setinde aynı makalenin aynı metinli alanları (TR ve EN etiketli
    alanda tekrar) bir kez sayılır; ayar seti değiştirilmedi.
- **Bilinen sınır:** Harf kontrolü modelin metni değiştirdiğini yakalar ama
  sınırın doğru yerde olduğunu garanti etmez; bunu yalnızca elle kontrol ölçer.

- **KARAR (kullanıcı, 2026-11-01): iki dilli alanlar analiz dışı.**
  Ayar setinde en iyi sonuç v3 (39/50 doğru, %78); v4 geriledi (27/52
  kontrolden geçti, 20/27 doğru). Ön kayıtlı eşik (%98) uzakta olduğundan
  test setine geçilmedi ve önceden belirlenen yedek plan uygulandı.
  Uygulama: `oai_ayristir.py` iki dilli alandan bölünen parçaları `ozet_tr` /
  `ozet_en` olarak seçmez (analiz kodları yalnızca bu alanları okur).
  Parçalar ve `orijinal_metin` `ozler` içinde kalır (kullanıcı: "gerekirse
  sonradan ekleriz"). Ayrıştırma raporu, bu yüzden bir dilde özeti kalmayan
  makale sayısını verir. Gerekçe: iki dilli alanlar TR etiketli özlerin
  ~%1,4'ü ve çoğunlukla eski yıllarda (2016: 1.017 → 2025: 58), yani LLM
  dönemi yıllarını neredeyse etkilemez; etki taban yıllarında küçük.
  Makalede raporlanacak: kural %32, yerel LLM %78 (ayar seti), eşik %98.

### 4.5 Bozuk karakterler (ölçüm aşaması, `toplama/karakter_kontrol.py`)
- LLM bölme denemesinde görüldü: `Üniversitesi\'nde` (kaçış hatası),
  `bu¬lunmaktadır` (PDF tirelemesi). Kelime sıklığını da bozar.
- Düzeltme modele değil kurala bırakıldı (tekrarlanabilir, sayılabilir,
  tüm özetlere uygulanabilir). Kural yazılmadan önce ölçüm: tür başına
  sayım + 10 rastgele örnek (tohum 20261031) Excel'de kullanıcı tarafından
  D/Y işaretlenir. `¬` yalnızca iki harf arasındaysa (arada boşluk olabilir)
  tireleme sayılır; diğer `¬` (mantıkta "değil") ve diğer `\` kullanımlarına
  dokunulmaz, yalnızca sayılır.
- **Ölçüm (2026-11-01, 1.314.493 öz):** görünmez tire 4.359 öz (%0,33),
  çok katmanlı HTML kaçışı 4.035 (%0,31), diğer `\` 3.702 (%0,28; LaTeX,
  dokunulmaz), harf¬harf 1.819 (%0,14), `\'` 1.770 (%0,13).
  **Yıllara göre (10.000 özde):** görünmez tire 2010–2016 ~43–74, 2017–2019
  ~18–24, 2020'den sonra ≤1; HTML kalıntısı 2010–2013 ~60–168, 2015'ten sonra
  ~0; harf¬harf 2–12 (dalgalı); `\'` ~0,5–2. Yılı güvenilmez (arşiv) özlerde
  hepsi yüksek (analiz dışı zaten). → Bozukluk zamanla AZALIYOR: temizlenmezse
  eski yıllarda bazı kelimeler eksik sayılır, sonraki yıllarda "artış" gibi
  görünür. Görünmez tirenin düşüşü 2017–2020'ye, yani taban (baseline)
  yıllarına denk geliyor. Temizliğin gerekçesi bu.
- **Doğrulama örneklemi (kullanıcı kararı, 2026-11-01):** her tür için
  "%95 doğruluk" gösterilebilecek kadar örnek: hepsi doğru çıkarsa %95
  Wilson aralığının alt sınırı ≥%95 olacak en küçük n = **73** (alt sınır
  = n/(n+1,96²)). Adayı 73'ten az olan türde (harf¬ harf: 35) hepsi
  incelenir. Toplam ~546 satır. Bir tek hata alt sınırı %92,6'ya indirir;
  o durumda oran ve aralık olduğu gibi raporlanır.
- **KARAR (kullanıcı, 2026-11-03): `\'` ve `\"` kaçış hataları
  DÜZELTİLMEZ.** Analiz yalnızca harf dizilerini kelime sayar; ters eğik
  çizgi ve tırnak zaten kelime sınırı olduğundan bozuk ve düzeltilmiş hal
  aynı kelimeleri verir ("29\'u" ve "29'u" → `u`). Yıllara göre de sabit
  (~0,5–2 / 10.000). Düzeltme ise LaTeX harf kodlarını bozuyordu
  (`Schr\"{o}dinger` = Schrödinger, `Szeg\"{o}`; DergiPark bunları ham
  gösteriyor). Doğrulamada görülen örnekler: `bag\'in`, `29\'u` (gerçek
  hata, sitede de aynı; kaynak DergiPark kaydı), `\"{o}` (LaTeX). Diğer `\`
  (LaTeX) ve harf arasında olmayan `¬` de dokunulmaz → doğrulanmaz.
  **Temizlenecek türler:** görünmez tire, harf¬harf, harf¬ harf, HTML
  kalıntısı (73 + 73 + 35 + 73 = 254 örnek).
- **Doğrulama sonucu (kullanıcı, 2026-11-03), hiç Y yok:** görünmez tire
  73/73 (%95 alt sınır %95,0); harf¬ harf 35/35 (türün tamamı);
  HTML kalıntısı 71/71 (%94,9; 2 boş); harf¬harf 65/65 (%94,4; 8 boş).
- **Kural (`oai_ayristir.py` `temiz()`, tüm dc alanlarına):** (1) HTML
  kaçışı değişmeyene kadar çözülür (en fazla 5 kat; eskiden sabit 2);
  (2) görünmez tire (U+00AD) silinir; (3) iki harf arasındaki `¬` (arada
  boşluk olabilir) silinir; harf arasında olmayan `¬` (mantık) korunur.
  `\'`, `\"`, LaTeX dokunulmaz. Her düzeltmenin kaç metinde yapıldığı
  ayrıştırma raporunda. Kontrol: yeniden ayrıştırmadan sonra
  `karakter_kontrol.py` bu türler için ~0 göstermeli.
- **Türkçe görünmez tire seti (kullanıcı, 2026-11-03; ilk setteki
  makaleler hariç, 73 örnek):** iki ayrı kelimenin birleşmesi 0/73; görünmez
  tire + boşluk ("neden[gt] le") 8/73. → Kural genişletildi: iki harf
  arasındaki görünmez tire arkasındaki boşlukla birlikte silinir (`¬`
  kuralıyla aynı); 8 örneğin hepsi test edildi, doğru birleşiyor.
  Zemberek ile karar (kullanıcı önerisi) görünmez tire için gereksiz
  bulundu (birleşik terim hatası görülmedi; yavaş; yalnızca Türkçe).

### 4.6 Ayrık birleştirici işaretler (Unicode NFD) — ölçüm (2026-11-05)
- Bazı özetlerde Türkçe harfler ayrık biçimde saklanmış: "ü" = u + U+0308,
  "ş" = s + U+0327, "ğ" = g + U+0306 (ekranda aynı görünür). Analizin
  kelime kuralı işareti harf saymadığı için kelimeyi böler ("Türkçeye" →
  `tu` + `rkçeye`).
- **Ölçüm:** 7.725 öz (%0,59), 151.538 işaret (öz başına ~20: metnin
  tamamı ayrık biçimde). Yıllara göre (10.000 özde): 2010–2012 ~23–29,
  2013–2017 ~49–67, 2018–2026 ~64–86 (2023: 86, 2025: 64). → Zamanla değişen
  bir bozukluk; etkilenen özlerde Türkçe harfli kelimelerin çoğu bölünüyor.
- Önerilen düzeltme: `temiz()`'de Unicode NFC (standart, görünür metni
  değiştirmeyen birleştirme). Zaten noktalı harfe eklenmiş fazladan işaret
  (`gö̈revleri`) NFC ile düzelmez; sıklığı ayrıca ölçülecek. Kullanıcı 73
  örnek (`karakter_kontrol_nfc.xlsx`) işaretleyecek.
- **Karar (kullanıcı, 2026-11-05: "ne kadar gerekliyse o kadar kontrol,
  yaptık bari tam olsun"):** NFC `temiz()`'e eklendi (raporda "NFC
  birleştirdi" sayılır). NFC standart ve kayıpsız olduğundan doğrulama:
  (1) NFC'den sonra harfe bitişik kalan işaretlerin TÜM veride tam sayımı
  (`nfc_sonrasi_isaret`), (2) mevcut 73 örnekli Excel'den 20 satıra göz
  atma. Kalan işaret varsa silme kuralı ayrıca önerilip örneklemle
  (≤73 ise hepsi) doğrulanacak.

## 5. Birleşik kelime onarımı (`analiz/kelime_siklik.py`, `analiz/birlesik_kelime.py`)

- **Sorun:** PDF'ten kopyalamada satır sonu boşlukları kaybolmuş
  ("rakımlaragöre", "arızadankaynaklanan"); kullanıcı örneklerde fark etti.
- **Kural:** Verinin kendisinden sözlük çıkarılır (her kelime biçimi kaç
  özette geçiyor). Bir kelime, her parçası **≥30 özette** geçen 2 (gerekirse
  3) kelimeye bölünebiliyorsa VE kendisi **<3 özette** geçiyorsa ya da en
  seyrek parçasından **≥20 kat** seyrekse bölünür.
- Gerekçe: Türkçenin eklemeli yapısında ekler tek başına kelime olmadığı
  için ("kitaplarımızdan" → "ımızdan" sözlükte yok) yanlış bölme riski düşük;
  sık kelimeler ("neden", "bilgisayar") hiç bölünmez.
- Eşikler Claude'un seçimi; kullanıcının bulduğu 10 gerçek örneğin hepsi
  doğru bölündü. **Doğrulama: rapor çıktısındaki en sık onarımlar kullanıcı
  tarafından gözden geçirilecek.**
- **Plan (kullanıcı onayı, 2026-11-03):** bozuk karakter temizliğinden
  sonra `birlesik_kelime.py rapor` ile boşluk kaybının oranı ve yıllara göre
  dağılımı ölçülecek; onarımlardan örneklem kullanıcı tarafından
  doğrulanacak. Yanlış bölme görülürse **Zemberek kontrolü** eklenecek:
  Zemberek bütün kelimeyi tanıyorsa bölünmez; tanımıyor ama iki parçayı
  tanıyorsa bölünür (kullanıcının fikri).
- **İlk ölçüm (2026-11-04, temizlenmiş veri, sözlük 447.503 kelime):**
  rapor TR özlerin %79–94'ünde "birleşik" kelime ve 100 kelimede 1,8–8,1
  onarım gösterdi. En sık 40 onarımın ~26'sı **yanlış**: `verilerde →
  veriler + de`, `bağlamındaki → bağlamında + ki`, `göreve → göre + ve`,
  `ölçeğine → ölçeği + ne`, `alanya → alan + ya`, `işgören`, `anadili`…
  Sebep: "≥20 kat seyrek" ölçütü + `de/da/ki/ne/ve/ya` hem ek hem bağımsız
  kelime; önceki gerekçe ("ekler tek başına kelime olmadığı için risk
  düşük") bu ekler için YANLIŞ. Doğru olanlar: `birşekilde`, `ileilgili`,
  `olmaküzere`, `buaraştırmanın`, `eldeedilmiştir`, `bunedenle`…
  → Otomatik onarım KAPATILDI (sözlük dosyası devre dışı); Zemberek
  kontrolü tasarlanacak. Gerçek boşluk kaybının 2017–2019'da yoğunlaştığı
  görülüyor (100 kelimede 7–8 vs. sonraki yıllarda ~2), ama sayılar yanlış
  bölmelerle şişkin; temiz ölçüm Zemberek'ten sonra.
- **Yeni yöntem (kullanıcı onayı, 2026-11-04):** sıklık kuralı yalnızca
  ADAY üretir. Her aday için: (1) TDK madde başıysa bölme; (2) Zemberek
  tamamını tanıyorsa bölme; (3) parçalar TDK'de iki kelimelik maddeyse böl;
  (4) Zemberek (ya da TDK) her parçayı tanıyorsa böl; (5) aksi halde bölme.
  Zemberek ölçütü tez reposundaki `zemberek_gecerli_mi` ile aynı (en az bir
  çözümleme). TDK: Güncel Türkçe Sözlük madde başları (MIT,
  ogun/guncel-turkce-sozluk), tez reposundan kopyalandı
  (`analiz/kaynaklar/`). Yalnızca Türkçe; İngilizce onarım kapalı.
- **Kullanıcı kontrolü (zorunlu, son karar kullanıcıda):** `bol` ve `bolme`
  gruplarından 73'er kelime, geçtikleri özet sayısıyla ağırlıklı rastgele
  (tohum 20261104; sık onarım daha olası → metne etkiyi temsil eder).
  Analiz betikleri YALNIZCA kullanıcı onayından sonra `onayla` ile yazılan
  `birlesik_onayli_tr.tsv`'deki bölmeleri uygular; liste yoksa hiçbir kelime
  bölünmez (canlı sıklık kuralı analizden kaldırıldı).
- **v1 doğrulaması (kullanıcı, kısmi):** bölünen grupta 42/72 doğru (%58).
  Hatalar: yanlış yerden 3'e bölme (19), Zemberek'in bilmediği tek kelime
  (11). → **v2 kuralları (kullanıcı onayı 2026-11-05):** yalnızca iki
  parça; bölme noktasını Zemberek/TDK seçer (iki parça da TDK'de, beyaz
  listede ya da ≥30 özet + Zemberek); iki harfli parça yalnızca kısa kelime
  listesinden (bu, şu, su, de, da, ve, ne, ya, en, iş, ön, az, el, ay, on,
  öz — Claude'un seçimi); yalnızca ek olan parça (ini, den, lar…) geçersiz;
  beyaz liste ve zorla-böl listesi (`analiz/kaynaklar/`, veriden sonra,
  tarih ve kaynakla). Excel sorusu T/B olarak değiştirildi.
- **v2 ön testi (Claude, gerçek Zemberek; sözlük bu ortamda yok, bütün
  parçalar "sık" sayıldı = en gevşek durum):** kullanıcının D verdiği 42
  bölmeden 40'ı aynı (kayıp: 3 parçalı `akreditasyon…`, `değişikliğinen`
  eşitlik bozulması); Y verilen 30'un ~28'i düzeldi (19 doğru yerden
  bölme, 9 bölünmeme). Kalan riskler sıklık eşitliğinden (`model +
  inegöre`, `bar + sakla`); gerçek sözlükle ortadan kalkması bekleniyor —
  kullanıcının makinesinde `karsilastir` ile doğrulanacak.
- **v2 doğrulaması, 1. tur (kullanıcı, 2026-11-05):** bölünen 70/73
  (%95,9; GA 88,6–98,6) — hatalar özel ad/yazım hatası (cihanzâde, bankya,
  habitatda); bölünmeyen 70/72 (%97,2; GA 90,4–99,2).
- **2. tur (kullanıcı kararı):** daha dar güven aralığı için yalnızca
  bölünen grupta 73 yeni kelime (`ek_tur`; önceki Excel'lerdeki kelimeler
  hariç, tohum 20261106, aynı ağırlıklı seçim). **Kurallar donduruldu:** aynı
  `birlesik_karar_tr.tsv` kullanılır; 1. turda bulunan 3 kelime beyaz
  listeye 2. tur bitmeden eklenmez. Sonuç iki tur birleştirilerek
  (`hesapla --excel-listesi`) raporlanır. Beklenti (Claude): hata ~%4
  sürerse 146'da ~%95,9 (GA ~91–98); alt sınırın %95'i geçmesi için ≤2 hata
  gerekir.
- **SONUÇ (kullanıcı, iki tur birleşik, 2026-11-05):** bölünen grup
  **142/146 doğru = %97,3 (%95 Wilson 93,2–98,9)**; 2. tur tek başına 72/73.
  Bölünmeyen grup 70/72 = %97,2 (90,4–99,2). Makalede raporlanacak sayı bu
  (beyaz listeye sonradan eklenen kelimelerden ÖNCEKİ ölçüm).
- **Düzeltme (kullanıcı, 2026-11-05):** 2. turda "yanlış" işaretlenen
  `hekimliğininde → hekimliğinin + de` yeniden incelendi ("tıpta olduğu gibi
  diş hekimliğinin de birçok alanında"; "de" bağlaç, ayrı yazılmalı; ilgi
  ekinden sonra bulunma eki gelmez) → doğru sayıldı. **Güncel sonuç:
  143/146 = %97,9 (%95 Wilson 94,1–99,3)**; 2. tur 73/73. Beyaz listeye
  eklenmedi. Makalede yeniden değerlendirme belirtilecek.
- **Analize açıldı (kullanıcı, 2026-11-05):** son kararlar (beyaz liste
  güncel): iki parça da gerçek kelime 544.592 farklı kelime (902.734 geçiş),
  TDK iki kelimelik madde 1.929 (12.351), zorla böl 1 (`yeralan`, 586) →
  **546.522 onaylı bölme** (`birlesik_onayli_tr.tsv`). Bölünmeyen adaylar:
  Zemberek tamamını tanıyor 206.187 (817.181), onay yok 177.327 (256.542),
  TDK madde başı 9.795 (67.479), beyaz liste 225 (508). Yalnızca Türkçe;
  İngilizce onarım kapalı.

## 5.1 DONDURULMUŞ VERİ (2026-11-10)

Bu tarihten sonra temizlik kuralları ve veri değişmez; bütün analizler bu
sürümle yapılır. Kurallar: §2, §4.3–4.6, §5, §10.1 (fazla noktalı i).
Sıra: `oai_ayristir.py` → `birlesik_kelime.py sozluk / zemberek / onayla --dil tr`
(kullanıcının bilgisayarında, 2026-11-10/11).

- 8.468 OAI sayfası, **844.745 makale**, 3.124 dergi.
- Öz dilleri: **TR 667.474**, EN 635.920, bozuk 7.870, diğer 3.231.
  Özü olmayan makale 46.540. İki dilli alan yüzünden özü analiz dışı kalan
  makale: TR 11.134, EN 11.635.
- Yıl kaynağı: tarih 624.728, arşiv 173.496, aralık dışı 40.665, cilt-yıl 5.856.
- Temizlik sayaçları (metin sayısı; özler + başlık vb. tüm alanlar): NFC
  31.212; fazla noktalı i 1.176 (özlerde: TR 50, EN 14; geri kalanı başlık,
  yazar adı vb.); harf¬harf 3.662; görünmez tire 10.754; HTML >2 kat 11.810.
- Sözlük (TR, ≥3 özette geçen): 445.133 kelime (646.496 Türkçe öz).
- Birleşik kelime kararları: iki parça da gerçek 544.489 kelime (902.276
  geçiş); Zemberek tamamını tanıyor 198.287; onay yok 170.172; TDK madde başı
  9.513; TDK iki kelimelik 1.931; beyaz liste 219; zorla böl 1.
  → **546.421 onaylı bölme** (5 Kasım: 546.522; NFC/noktalı i sonrası
  −101, beklenen yönde).
- Doğrulama oranları (kullanıcı, elle): birleşik kelime bölünen 143/146
  (%97,9), bölünmeyen 70/72 (%97,2); fazla noktalı i 64 vakanın tamamı
  doğru (kullanıcı; Excel'de 62 D + 2 sonradan doldurulan); tire / görünmez
  tire / HTML §4.5.

## 6. Aşırı kelime yöntemi (Kobak vd. 2025)

- `p_y`: öğenin (kelime, kelime grubu, ek zinciri) y yılında geçtiği özet oranı.
- Karşı-olgusal (**düzeltme 2026-11-28**: bu satır eskiden sabit 2022 tabanını
  anlatıyordu; 2026-11-11'den beri kod Kobak vd. gibi HER hedef yıl için taban
  T−2 kullanıyor): `q_T = p_{T−2} + 2 · max(p_{T−2} − p_{T−3}, 0)`. Yani
  2024 için taban 2022 (eğilim 2021 → 2022), **2025 için taban 2023** (eğilim
  2022 → 2023). ChatGPT Kasım 2022'de çıktığı için 2023'te başlamış bir LLM
  etkisi 2025'in beklenen değerine girer ve 2025 sonucunu KÜÇÜLTÜR. Makalede
  2025 sonucu "LLM'siz dünyaya göre fazlalık" değil, **"2022–2023 eğilimine
  göre fazlalık"** olarak tarif edilecek. (Gözlem: 2023'te gövde δ>0,01 = 22,
  2022'de 6; kaba A plasebosunda 2023 ≈ −0,2 → 2023 etkisi büyük olasılıkla
  küçük.)
- Fark `δ = p_T − q_T`, kat `r = p_T / q_T`.
- Alt sınır: işaretçilerden en az birini içeren özet oranı için
  `L ≥ (p − q) / (1 − q)`. **Değişti (2026-11-22): Kobak vd. gibi Δ = p − q; bkz. §6.2.**
- Kelime grupları cümle/yan cümle sınırını aşmaz.
- **Kobak vd. ile birebir uyum (kullanıcı kararı, 2026-11-11; gerekçe:
  TR ve EN sonuçları ile Kobak vd. doğrudan karşılaştırılabilsin).** Kaynak:
  `berenslab/llm-excess-vocab` kodu (`notlar/literatur.md`).
  1. **Özet uzunluğu filtresi:** yalnızca 250 < karakter < 4000 özetler
     (`kelime_siklik.analize_girer`; `kelime_siklik`, `alt_sinir`,
     `liste_kontrol`, `ek_siklik` hepsi kullanır). Yıllara göre atılan sayı
     ve ortalama/medyan uzunluk: `ozet_uzunluk.py`.
  2. **Sıklık yumuşatma:** `p = (sayı + 1) / (özet sayısı + 1)`.
  3. **Hesaba giren kelime:** hedef yılda ve bir önceki yılda p ≥ 10⁻⁴;
     yalnızca harflerden oluşan kelimeler. **Düzeltme (2026-11-12):** eşik
     HAM oran (sayı/toplam) üzerinden. Kobak vd.'de yumuşatılmış oran
     kullanılıyor ama yılda ~1,4 milyon özette +1'in etkisi ~10⁻⁶; küçük
     veride (uzun panel ~8 bin özet) (0+1)/8001 = 1,25·10⁻⁴ > 10⁻⁴ olur ve hiç
     geçmeyen kelimeler bile hesaba girerdi (uzun panelde "hesaba giren"
     her yıl 377.245 = tüm sözlük). Etki: yalnızca ham "aşırı" sütunu; ≥30
     ve δ > 0,01 sütunları değişmez (o kelimeler zaten sık).
  4. **Aşırı kelime kuralı:** `δ > 0,01` VEYA
     `log10(r) > log10(2) − (log10(p) + 4)·log10(2)/4`.
  5. Sayımda artık bütün kelimeler tutulur (`--min-belge` n=1 için 1;
     Kobak `min_df` ≈ 0), yoksa taban yıllarında az geçen kelimelerin sayısı
     0 sanılır ve oran şişer.
  - Eski "hedef yılda ≥ 30 özet" eşiği (Claude'un seçimiydi) varsayılandan
    kaldırıldı; `--en-az-belge 30` ile sağlamlık kontrolü olarak
    çalıştırılabilir. Not (Claude): veri PubMed'den ~300 kat küçük; 10⁻⁴
    bizde yılda ~5 özet → nadir kelimelerde rastlantısal dalgalanma daha
    büyük; sonuçlar ≥30 filtresiyle de raporlanmalı.
  - **Karar (kullanıcı, 2026-11-11): bundan sonra her sonuç iki biçimde
    raporlanır:** Kobak vd. kuralı (ana) + hedef yılda ≥ 30 özette geçenler
    (sağlamlık). `asiri_kullanim.py --saglamlik 30` (varsayılan) ikisini de
    yazar; tablolarda < 30 olanlar `*` ile işaretli; TSV'de `sayi` sütunu.
- **Yıllara göre aşırı kelime (Kobak vd. Şekil 2 karşılığı;
  `yillara_gore_asiri.py`, 2026-11-11):** her hedef yıl T (2018–2025) için
  taban T−2 (eğilim T−3 → T−2). Raporlanan: aşırı kelime sayısı (ham; küçük
  veride gürültülü, yorumlanmaz), ≥30 özette geçenler (sağlamlık) ve
  δ > 0,01 olanlar (büyük etki). Tüm aşırı kelimeler
  `asiri_kelimeler_<dil>.tsv` → elle içerik/üslup işaretleme.
- **Özet uzunluğu (`ozet_uzunluk.py`):** TR ortalama kelime 2015: 130 →
  2025: 178, yılda ~3–5 kelime düzenli artış, 2023'te kırılma yok →
  karşı-olgusal eğilim büyük kısmını içeriyor; ekte raporlanacak.
- **Planlanan elle işaretleme (Claude önerisi, kullanıcı onayı bekliyor):**
  herhangi bir yılda δ > 0,01 olan kelimeler (~400); etiketler Ü (üslup) /
  İ (içerik) / B (belirsiz); Kobak vd. 900 kelimeyi işaretlemişti.

## 6.1 Türkçe kelime (gövde) düzeyi analiz (`govde_siklik.py`, 2026-11-12)

**Karar (kullanıcı): Türkçe ANA analiz kelime düzeyinde.** Gerekçe
(kullanıcı): İngilizce sondan eklemeli değil (zaman/kip ayrı kelime: will
be, did); Türkçede ekler kelimeye bitişik → biçim düzeyi sayım İngilizceyle
eşdeğer değil, aynı kelimenin artışı onlarca biçime dağılır (etkiler,
etkilerini, etkisini…). Biçim düzeyi (§6, Kobak ile birebir) sağlamlık
analizi olarak kalır; İngilizce biçim düzeyinde.

- **Gövde = kök + yapım ekleri** (kullanıcı: "kapsam ve kapsamlı iki farklı
  anlam"). Çekim ekleri, **edilgen** (-Il/-In) ve **fiilimsiler** (-ArAk,
  -An, -mA, -mAk, -DIk, -AcAk…) atılır (kullanıcı onayı); ayrıca ek-fiil
  (Zero), -ki (Rel), yeterlik (-Abil) ve birleşik fiil türleri (Claude'un
  seçimi; `ATILAN`). İlk atılan ekte durulur. Yumuşamış son ünsüz yalın
  biçime (değişikliğ → değişiklik). Örnek: vurgulamaktadır, vurgulayarak,
  vurgulanmaktadır → vurgula; değerlendirilmiştir → değerlendir;
  kapsamlı → kapsamlı; edilen → et; çalışma(da) → çalış.
- **Cümle içinde çözümleme** (kullanıcı kararı): Zemberek
  `analyze_and_disambiguate`, `best_analysis`. İlk çözümleme sık kelimelerde
  sistematik hatalıydı (sonuçlar → sonuçlamak). Zemberek'in tanımadığı
  kelimeler (covid, chatgpt) olduğu gibi sayılır; yıllara göre oran raporlanır.
- **Ekler aynı geçişte** (kullanıcı isteği): tek tek ekler (`siklik_tr_ek`)
  ve son ek zinciri (`siklik_tr_ekzinciri`; vurgulamaktadır →
  Prog2+A3sg+Cop = -mAktAdIr; değerlendirilmiştir → Pass+Narr+A3sg+Cop).
- Girdi: ana analizle aynı (uzunluk filtresi, birleşik onarımı, kesme
  sonrası ek atılır); cümleler `.!?;:` sonrası bölünür.
- Hız: ~10 ms/kelime (bu ortamda ölçüm); paralel (`--isci`, kullanıcının
  bilgisayarında 20 iş parçacığı → 10 işçi önerildi), parçalar
  `govde_parcalar/`'a yazılır, kesilirse devam eder. Ekran kartı kullanılmaz.
- **Doğrulama:** 2018–2025'ten rastgele 73 özet × 1 kelime, kullanıcı D/Y
  (`govde_dogrulama_tr.xlsx`); Wilson %95 aralığı raporlanır.
- **Sonuç (kullanıcı, 2026-11-12): 73/73 doğru = %100 (%95 Wilson
  95,0–100).** Kullanıcının tereddüt ettiği örnekler (Claude ile konuşuldu,
  hepsi kurala göre doğru): üreten → üret (Zemberek: üre + Caus), tanınmayan
  `gastrointestinal` olduğu gibi, çevreye → çevre, üçüncü (sıra sayısı),
  etkinliklerin → etkinlik (-lik yapım eki), cerrahi, walsh (özel isim,
  küçük harf). Not: kullanıcı dilbilgisi uzmanı değil; soru "sözlükte bu
  hali mi arardım?" biçiminde sadeleştirildi.
- **Tekrarlanabilirlik (2026-11-13):** sayım (sürüm 2) baştan tekrarlandı,
  ilk sayımın çıktıları (`yedek_v1/`) ile karşılaştırıldı (satırlar
  sıralanıp `diff`). Ek sayıları birebir aynı; yıl başına özet sayıları aynı;
  ek zincirinde 1 kayıt farklı (2015 A3pl+P3pl 2267 → 2266); gövdede 42
  gövde / 219 kayıt (binde birden az) farklı. Gövde kuralı iki sayım arasında
  değişmedi (git diff). Farklar sözlükte iki yazımı olan kelimelerde:
  periyod/periyot, etüd/etüt, miyokard/miyokart, ayçiçeği/ayçiçek,
  feyiz/feyz, özgüven/özgüvenli… → Zemberek eşit puanlı iki çözüm arasında
  seçimi çalıştırmadan çalıştırmaya farklı yapıyor (Claude'un tahmini,
  doğrulanmadı: Python'un her açılışta rastgele kurduğu iç sıralama,
  PYTHONHASHSEED; ileride tam sayım gerekirse `PYTHONHASHSEED=0` ile).
  Etkisi: 42 gövdeden 8'i aşırı kelime listesinde, hiçbiri δ>0,01 değil;
  ikisi ≥30 özet (özgüven 2025, miyokard 2019). Yıllara göre tablo yeni
  dosyayla: δ>0,01 2018–2025 **birebir aynı** (82/60/12/35/6/22/120/237);
  ≥30 yalnız 2021'de 335 → 336; ham aşırı sayıları ±1 (2021, 2022, 2025).
  **Öneri (Claude, kullanıcı onayı bekleniyor):** birleştirme listesi kurulmasın; makalede
  sınırlılık olarak yazılır.

## 6.2 Alt sınır — ÖN KAYIT (2026-11-22, sonuçlar görülmeden)

Yazıldığı anda: elle Ü/İ/B işaretlemesi başlamadı, hiçbir alt sınır hesabı
yapılmadı. Kararlar kullanıcıya ait (aşağıda "kullanıcı").

**Kobak vd.'nin gerçek uygulaması** (`berenslab/llm-excess-vocab`,
`scripts/03-figures.ipynb` hücre 25–27 ve `preprocess_and_count_utils.py`
satır 440–451; 2026-11-22'de koddan okundu):
- İşaretçiler: hedef yılda (2024) aşırı çıkan ve elle "style" denen kelimeler
  (seçim ve ölçüm AYNI yıl).
- Bu kelimeler hedef yıldaki sıklıklarına göre 11 eşikle gruplanır (0,0002 …
  0,5); her eşik için "eşiğin altındaki işaretçilerden en az birini içeren
  özet" oranı p ve aynı karşı-olgusal q hesaplanır.
- **Alt sınır = Δ = p − q** (frekans farkı); raporlanan değer eşikler
  arasındaki en büyük Δ (0,136 → "en az %13,5").
- Not: §6'daki eski "L ≥ (p − q)/(1 − q)" formülü yerine Kobak'ın daha
  temkinli Δ'sı kullanılır (kullanıcı: "Kobak vd.'nin yaptığını yapalım").
  Δ ≤ Δ/(1 − q) olduğundan bu seçim alt sınırı küçültür, büyütmez.

**Kararlar (kullanıcı, 2026-11-22):**
1. **Ana sonuç: çapraz seçim (A).** 2024'te aşırı ve Ü işaretli gövdelerle
   2025 ölçülür; 2025'te aşırı ve Ü işaretli gövdelerle 2024 ölçülür (seçim ve
   ölçüm ayrı yıllar → "çifte daldırma" yok).
   **Karşılaştırma (C): Kobak vd. ile birebir** — aynı yılda seçim ve ölçüm,
   11 eşik taraması, en büyük Δ; makalede "Kobak ile karşılaştırma için,
   iyimser" diye etiketlenir.
2. **Ön kayıtlı aday liste (`aday_liste_tr.txt`) ile alt sınır:** taban
   yılında (2022) özetlerin **%10'undan** fazlasında geçen öğeler hesaba
   girmez (X = %10; Claude önerisi, kullanıcı kararı). Hangi öğelerin
   kaldığına X seçildikten sonra bakılır. Sağlamlık: %5 ve %20 de raporlanır.
3. **Veri:** ana sonuç tüm veri; sağlamlık kısa panel (710 dergi).
4. **Formül:** Kobak vd. gibi Δ = p − q; q aynı karşı-olgusal (taban T−2,
   eğilim T−3 → T−2).
- **Kullanıcı onayı (2026-11-22, Claude önerisi):** A'da eşik taraması yapılmaz (en
  büyüğü seçmek de bir seçim etkisi); tek sabit eşik olarak karar 2'deki
  kural (tabanda %10'dan az) Ü gövdelerine de uygulanır.
- Ölçüm düzeyi: Ü işaretleri gövde düzeyinde olduğundan gövde sayımı
  (parçalardaki makale başına gövde listesi); ön kayıtlı liste yüzey
  biçimlerinden oluştuğu için biçim düzeyinde (`liste_kontrol` / `alt_sinir`).

**İngilizce hipotezi H-İng (kullanıcı onayı, 2026-11-22; İngilizce sonuçlar
görülmeden):** Yazarlar LLM'i daha çok İngilizce özeti yazmak/çevirmek için
kullandıysa (1) DergiPark İngilizce özetlerinde LLM kelimelerindeki artış
Türkçe özetlerden daha erken başlar (2023 ya da 2024) ve daha büyüktür;
(2) iki dilli makalelerde İngilizce özette işaretçi bulunma oranı Türkçe
özettekinden yüksektir. Böyle çıkarsa Türkçe bulgu kullanımın alt sınırı
olarak yorumlanır. Yanlış çıkması da raporlanır.

### 6.2.1 Plasebo kuralı — EK ÖN KAYIT (2026-11-28, plasebo kodu çalıştırılmadan)

Kural (kullanıcı): **bir alt sınır sonucu, aynı yöntemin LLM öncesi plasebo
yıllarında verdiği değerlerin EN BÜYÜĞÜNÜ geçmezse "LLM izi" olarak
yorumlanmaz.** A ve C ayrı ayrı değerlendirilir.

- Plasebo yılları: hedef/ölçüm yılı **2018–2022** (hepsi; 2018'in taban
  sorunu bilinse de dışarıda bırakılmaz, seçim yapılmaz). 2023 plasebo
  sayılmaz (ChatGPT Kasım 2022).
- **A plasebosu, ana sonuçla aynı adımlar:** komşu yıl çiftleri, iki yön
  (S → M): 2018↔2019, 2019↔2020, 2020↔2021, 2021↔2022 (8 değer). İşaretçi:
  Ü + S yılında Kobak'a göre aşırı + taban yılında (min(S, M) − 2; ana
  sonuçta 2022) özetlerin %10'undan azında. Ölçüm M yılında, Δ = p − q,
  q taban M−2. Karşılaştırma: A'nın 2024 ve 2025 değerleri, 8 plasebo
  değerinin en büyüğüyle.
- **C plasebosu:** T = 2018–2022 her yıl için Ü + T'de aşırı gövdeler, 11
  eşik, en büyük Δ (5 değer). Karşılaştırma: C 2024 ve 2025, bu 5 değerin
  en büyüğüyle. C'nin Kobak vd. %13,5'iyle karşılaştırılması ancak C bu
  kuralı geçerse yapılır.
- Şeffaflık: A'nın ana sonuçları (2024 +1,1; 2025 +3,6) ve Claude'un
  yuvarlanmış yıllık oranlardan ELLE yaptığı kaba A plasebosu (2018 +3,4,
  2019–2023 −1,8…+0,5) bu kural yazılmadan önce görüldü. C plasebosu hiç
  hesaplanmadı. Kesin değerler `alt_sinir_govde.py` ile hesaplanacak.

### 6.2.2 Ana sonucun yorumu — ÖNCEDEN YAZILDI (2026-12-16, hoca etiketleriyle alt sınır HESAPLANMADAN)

Kaynak: kullanıcının danışman değerlendirmesi (2026-12-16). Hoca etiketleriyle
A, C ve plasebo `alt_sinir_govde.py` ile, §6.2 ve §6.2.1'deki kurallar HİÇ
DEĞİŞTİRİLMEDEN hesaplanacak (tüm veri ana; kısa panel sağlamlık; kullanıcı
etiketleri ekte). Sonuç görüldükten sonra kural, eşik, etiket ya da yıl
değiştirilmez.

- **A (2024 ve/veya 2025) plasebo en büyüğünü geçerse:** "Türkçe DergiPark
  özetlerinde LLM ile ilişkili bir üslup izi var; Korece'den (Lee 2026)
  küçük ve daha geç." (Hangi yılın geçtiği aynen yazılır.)
- **Geçmezse:** "Türkçe özetlerde güvenilir bir LLM üslup izi bulunamadı ya
  da iz bu yöntemin duyarlılığının altında." Yayımlanabilir bir sonuç; ön
  kayıt sayesinde inandırıcı. Yıllara göre aşırı kelime artışı (§6) ayrıca
  betimsel olarak raporlanır, "LLM izi" diye yorumlanmaz.
- Bilinen kırılganlık (önceden yazılıyor): kullanıcı etiketleriyle A 2024
  (+1,1) kaba plasebo tahmininin (2018 +3,4) altındaydı; 2025 (+3,6) çok
  yakındı. Hoca listesi daha kısa → değer düşebilir. Hocanın "de, da, al"
  gibi çok sık gövdelere verdiği Ü etiketleri A'yı büyük olasılıkla
  ETKİLEMEZ: A'nın %10 kuralı (taban yılında özetlerin %10'undan fazlasında
  geçen gövde işaretçi olamaz) bunları zaten dışarıda bırakır — hesapla
  doğrulanacak (çıktıda işaretçi listesi). C'de böyle bir süzgeç yok; C'de
  etkileri olabilir.

### 6.2.3 Lee (2026) ile karşılaştırma — NOT (2026-12-07; birleştirmede 6.2.2 → 6.2.3, 2026-12-17; KARAR DEĞİL, ön kayıt değişmedi)

Lee (2026) tam metin §3–§5.2'den (kart: `literatur.md`). Ön kayıtlı A, C ve
plasebo kuralına dokunulmaz; aşağıdakiler makalede tartışma ya da
sonradan eklenen sağlamlık olarak değerlendirilecek.
- **Seçim–ölçüm ayrımı:** Lee dergileri ikiye bölüyor (split-half: bir
  yarıda seç, öbüründe ölç); biz yılları ayırıyoruz (A: 2024'te seç → 2025'te
  ölç). İkisi aynı "çifte daldırma"yı önler; farklı yollarla.
- **Karşı-olgusal:** Lee 2018–2022 en küçük kareler doğrusu (5 yıl; uzun
  ufuk); biz Kobak'ın T−2/T−3 kuralı. Lee, Kobak kuralını da §5.8'de
  deniyor (okunacak).
- **Plasebo:** Lee hedef 2022 (taban 2018–2021): en büyük tek kelime
  fazlalığı 0,7 puan, üç plasebo yılında en çok 1,4 puan. Bizim plasebo
  küme düzeyinde (birleşim); doğrudan kıyaslanamaz.
- **Tek kelime sınırı:** Lee yıllar arası karşılaştırmada en büyük tek
  kelime δ'sını yalnızca oranı ≥ 1,5 olan birimlerle arıyor (çok yaygın
  işlev fiilleri küçük göreli kaymayla bile büyük puan verdiği için).
  Bizim birleşim kümesindeki tavan sorununa (özetlerin %94–97'si) bir
  çıkış olabilir → öneri, karar bekliyor.
- **Belirsizlik:** Lee dergi kümeli bootstrap (dergiler yeniden örneklenir,
  her dergi tüm özetleriyle). Bizde yok → öneri, karar bekliyor.
- **Tanımlama varsayımları (Lee'nin dili; makaleye uyarlanacak):**
  A1 karşı-olgusal eğilim doğru; A2 fazlalık LLM'den (aynı dönemde üslup
  değişimi, dergi kuralı ya da model üslubunu taklit eden insan değil;
  ölçülemez, yalnızca dolaylı sınanır); A3 bir öz bir kez sayılır (tanım
  gereği). Sonuç "koşullu alt sınır".
- **Senaryo hesabı:** P = πs + (1−π)q → π = (P−Q)/(s−Q). s = model
  çıktılarında en az bir işaretçi içeren oran (bizim deneyden). Bizde Q çok
  yüksek (birleşim) → s−Q küçük → alt sınır π'nin çok altında kalır; tavan
  sorununun sayısal karşılığı. Tahmin değil, komut/modele bağlı senaryo.
- **İşaretçi sabitleme:** Lee işaretçileri aynı derlemin önceki bir
  geçişinde sabitlemiş ve "ön kayıttan zayıf" diyor; bizim §6.2 ön kaydımız
  gerçek bir üstünlük (makalede vurgulanacak).

## 6.3 Kılavuz kontrol seti: Kobak vd. etiketleriyle sınama — ÖN KAYIT (2026-11-28)

**Durum: KESİNLEŞTİ (kullanıcı onayı 2026-11-28; "0,6 uygundur" — kappa
0,6 ≈ %80 ham uyum, içerik kelimelerinde yanlış Ü ≤ %30; daha sıkı seçenek
kappa 0,8 ≈ %90 da konuşuldu, seçilmedi). Hiçbir işaretleme yapılmadan
önce kaydedildi.** Öneri ve eşikler dış değerlendirmeden; karar kullanıcıda.
Kobak etiketleri: `analiz/kaynaklar/kobak_excess_words.csv` (MIT lisansı,
`kobak_excess_words_LICENSE.txt`).

- **Amaç:** Kappa yalnızca iki işaretleyicinin tutarlılığını ölçer. Bu set,
  kılavuzun Kobak vd.'nin "style/content" ayrımına ne kadar yakın olduğunu
  ölçer. Asıl şüphe: kılavuz İÇERİK kelimelerini de Ü yapıyor (LLM öncesi
  yıllarda Ü oranı %57–100).
- **Örneklem:** Kobak vd. `results/excess_words.csv` içinden yalnızca
  "style" ve "content" etiketliler (content/style, other vb. hariç);
  **30 style + 30 content**, rastgele (tohum 20261128), tek bir karışık sıra.
- **Dışlama kuralı (önceden):** `notlar/*.md`'de, ikinci işaretleyici
  kılavuzunda ya da sohbette (Claude'un araç çıktılarında) GEÇEN her Kobak
  kelimesi örneklem dışında: `analiz/kaynaklar/kobak_kontrol_dislama.txt`
  (106 kelime; kalan 344 style, 424 content).
- **Örnek cümle:** DergiPark İngilizce özetlerinden (analize giren, her yıl)
  kelimeyi içeren 2 rastgele cümle. 2 cümle bulunamazsa kelime atlanır ve
  aynı türden rastgele sıradaki sonraki kelimeye geçilir.
- **Kör:** Kobak etiketi gösterilmez; aynı kılavuz ve Ü/İ/B/D etiketleri.
- **İşaretleyenler ve zamanlama:** kullanıcı ve hoca, ikisi de kılavuzla.
  Hocaya ancak Türkçe işaretlemesini TAMAMEN bitirip teslim ettikten sonra
  verilir (Türkçe işaretlemenin bağımsızlığı korunur).
- **Raporlanacak (iki ayrı oran + kappa), her işaretleyici için ayrı:**
  (1) Kobak "style" kelimelerinin Ü işaretlenen oranı; (2) Kobak "content"
  kelimelerinin YANLIŞLIKLA Ü işaretlenen oranı (asıl soru); (3) Ü/İ
  ikilisi üzerinden Kobak ile Cohen kappa (B ve D ayrıca sayılır). Wilson
  %95 aralıkları.
- **Önceden yazılan eşikler:** içerik kelimelerinin **%30'undan fazlası Ü**
  işaretlenirse kılavuz "fazla geniş" sayılır ve düzeltilir; Kobak ile genel
  uyum için **kappa ≥ 0,6** ("iyi uyum").
- **Yorum kuralı:** iki işaretleyici bu sette (aynı koşul, kılavuzlu) Kobak'la
  benzer uyumdaysa Türkçe listedeki aralarındaki fark büyük olasılıkla
  kılavuz/koşul farkıdır; bu sette de ayrışıyorlarsa kişi farkıdır.
- **Sınırlılıklar:** İngilizce kelimeler, Türkçe gövdeler değil (yaklaşık
  ölçü); Kobak etiketleri biyomedikal bağlamda verildi (içerik kelimeleri
  kolay olabilir); 30 kelimede güven aralığı ~±15 puan. Bu test işaretleme
  ÖLÇÜTÜNÜ sınar; havuzun δ > 0,01 kuralıyla sık kelimelerden kurulması
  (doygunluk) ayrı bir sorundur ve bununla çözülmez.
- **Ek (2026-12-01, işaretleme başlamadan önce; kullanıcı kararı):**
  Kullanıcının İngilizcesi ileri düzeyde değil (kısaltmalar, terimler);
  hocanınki iyi. İşaretlerken **sözlük / çeviri aracı serbest** (iki
  işaretleyici için de); sözlükle bakılan kelimeye "not" sütununa "sözlük"
  yazılır. Yorumda: kullanıcı ile hoca arasındaki fark kişi farkının yanında
  dil düzeyinden de gelebilir; makalede sınırlılık olarak yazılacak.
  Öneri (Claude; onay bekliyor): kılavuzun Kobak'a uyumu için hocanın sonucu
  ana ölçü, kullanıcınınki ek ölçü olarak raporlansın.

## 6.4 İki işaretleyici uyumu ve ortak karar (2026-12-02)

- **Koşul farkı (dürüstlük notu):** kullanıcının ilk turu 6 satırlık kısa
  açıklamayla (`aciklama` sayfası), hocanınki 47 satırlık kılavuzla
  (`1_kilavuz`) yapıldı. Kılavuz kullanıcının ilk turundan sonra yazıldı.
- **Karar (kullanıcı):** kullanıcı yeniden işaretlemez (hocanın genel
  eğilimini ve Kobak seti yüzdelerini bildiği için bağımsız olmazdı);
  anlaşılamayan gövdeler hocayla birlikte konuşulup **ortak karar** verilir.
  Alt sınır ortak listeyle yeniden hesaplanır.
  **→ DEĞİŞTİRİLDİ (14 Aralık), aşağıya bakınız; ortak karar artık engel değil.**
- **Varsayılanlar (Claude önerisi; kullanıcı "liste yap" dedi):** bağımsız
  uyum ölçüsü kullanıcının İLK KÖR dosyası ↔ hocanın kör dosyası; ana kappa
  yalnızca Ü/İ (Kobak setiyle aynı), ek kappa Ü/İ/B/D (boşlar hariç).
  Anlaşmazlık listesi kullanıcının GÜNCEL (gözden geçirilmiş) etiketiyle;
  sıra: önce 2024/2025'te aşırı çıkan gövdeler, her grupta önce Ü↔İ.
  Kod: `analiz/uyum_tr.py`.
- **Sonuç (ilk kör ↔ hoca):** Ü/İ kappa **0,35** (n=304, ham %80); 4 etiket
  kappa 0,30 (n=358, ham %68). Gözden geçirilmiş ↔ hoca: 0,38 / 0,32.
  Anlaşmazlıkların yönü tek taraflı: kullanıcı İ dediğinde hoca da İ
  (23/23); kullanıcı Ü → hoca İ 61; kullanıcı B/boş → hoca çoğunlukla İ.
  Kobak kontrol setiyle tutarlı: kullanıcı içerik kelimelerine daha çok Ü
  diyor (%33 vs %17). Anlaşmazlık: 131 gövde (öncelik 1: 100).
- **KARAR (kullanıcı, 2026-12-14): Ü listesinde HOCANIN KÖR etiketleri esas.**
  Gerekçeler: (1) kullanıcının ilk işaretlemesi kılavuz yazılmadan, 6 satırlık
  açıklamayla yapıldı; (2) kullanıcı araştırmacı olarak hipotezleri biliyor ve
  veride çalıştığı için bazı kelimelere önyargısı olabilir; hoca kör ve hiçbir
  sonucu görmedi; (3) Kobak kontrol setinde içerik → yanlış Ü: hoca %17,
  kullanıcı %33. Kullanıcı etiketleri ana sonuçta kullanılmaz; ön kayıtlı A'nın
  bu etiketlerle verdiği sonuç (+3,6 / +1,1; daha önce görüldü) şeffaflık için
  ekte verilir. Hoca etiketleriyle sonuç henüz HESAPLANMADI; bu karar ondan önce
  yazıldı. Zamanlama notu (dürüstlük): kullanıcı etiketleriyle A sonucu, kappa
  ve kontrol seti sonuçları karardan önce görülmüştü; "hoca ana ölçü" önerisi
  ilk kez 2026-12-01'de, bu sonuçlardan önce yazılmıştı.
  Makale metni (kullanıcı): "İlk işaretleme, kılavuz yazılmadan ve
  araştırmacının kendisi tarafından yapıldığı için ana analizde
  kullanılmamıştır. Bu etiketlerle elde edilen sonuç karşılaştırma amacıyla
  Ek X'te verilmiştir."
  Uygulama: hoca dosyası (`2_isaretleme` sayfası, sütun `etiket (Ü/İ/B/D)`,
  karışık sıra) "aşırı yıllar" içermez; `alt_sinir_govde.py` etiketi hoca
  dosyasından, aşırı yılları kullanıcı dosyasının `bilgi` sayfasından alır
  (aynı 379 gövde; eşleşme gövde adıyla, kümeler farklıysa program durur).
  Hocanın B (4) ve D (1) etiketleri Ü sayılmaz (kullanıcı etiketlerindeki
  B ile aynı muamele; kullanıcı onayı 2026-12-16). Bu Ü listesi deney sayımında (§9.1 kural 4 ikinci
  ölçü, ters yön ve K3) da kullanılır.



- Geç katılan dergiler (ör. `gazimmfd` 2023) tabanda yok, hedef yılda var →
  dergi karışımı değişimi sahte artış üretebilir. Panel: 2021–2025'in her
  yılında ≥5 makalesi olan dergiler. Tüm sonuçlar hem tüm veride hem panelde
  raporlanacak.
- **Panel tanımı ve eşik (kullanıcı kararı, 2026-11-12):** yılda **en az
  12 makale** (analize giren, 250–4000 karakter Türkçe özet). Dış gerekçe:
  TR Dizin sağlık bilimleri dergilerinden yılda ≥12 araştırma makalesi
  bekliyor (ULAKBİM belgeleri, 2013/2021; güncel kriterden doğrulanacak);
  DOAJ'ın alt sınırı yılda 5. İki panel:
  - **kısa** 2021–2025 her yıl ≥12 (`dergi_paneli_tr_kisa.txt`): 2024–2025
    sonucunun kontrolü;
  - **uzun** 2015–2025 her yıl ≥12 (`dergi_paneli_tr_uzun.txt`): yıllık
    tablonun tamamı (2018 satırı 2015'i kullanır), 2018–2019 yüksekliği.
  Her ikisi üç düzeyde: biçim (`kelime_siklik --dergiler`), gövde ve ek
  zinciri (`govde_siklik birlestir --dergiler`; Zemberek'i yeniden
  çalıştırmadan, makale başına saklanan sonuçlardan).
- `dergi_paneli.py` ayrıca yıllara göre aktif/yeni dergi sayısı ve dergi
  başına yıllık makale dağılımını (çeyrekler; ≥5, ≥12 sayıları) yazar.
- TR Dizin'de dizinli dergilerden panel (ULAKBİM resmi listesi) fikri
  ertelendi (kullanıcı).

### 6.5 En kısa kelime/gövde uzunluğu — DUYARLILIK (2026-12-04, SONUÇLAR GÖRÜLDÜKTEN SONRA)

- **Soru:** Kobak vd. yalnızca ≥4 harfli kelimeleri sayar; bizde sınır
  ≥2 (`kelime_siklik.kelime_listesi`). Kullanıcı 3'ü önerdi.
- **Bulgu (işaretleme dosyası):** Ü etiketli 283 gövdenin 9'u 3 harften
  kısa: aç, bu, el, en, et, i, iç, iş, ön. "bu" 2024 ve 2025'te, "el" 2024
  ve 2025'te, "aç/iç/ön" 2025'te, "iş" 2024'te aşırı; yani A ve C'ye
  giriyorlar. de, da, al zaten D etiketli.
- **Karar (kullanıcı, Claude önerisi):**
  1. **Ana sonuç değişmez** (ön kayıttaki hal, uzunluk sınırı yok).
     Gerekçe: Türkçede iki harfli kökler (al, et, ol, aç, el, iş) tam
     anlamlıdır ve fiillerin çoğu zaten üç harflidir (yap, gör, ver, gel);
     İngilizce için konmuş ≥4 kuralı Türkçeye aktarılamaz. Kısa işlev
     kelimelerini ayıklama işini elle etiketleme (D) zaten yaptı. Ayrıca
     sonuç görüldükten sonra ana kuralı değiştirmek çatallanan yollar
     sorunudur.
  2. **Duyarlılık analizi:** `alt_sinir_govde.py --en-kisa-govde 3`,
     3 harften kısa gövdeleri Ü kümesinden çıkarır, A, C ve plaseboyu aynı
     adımlarla yeniden hesaplar. Zemberek yeniden çalışmaz. Makalede ana
     sonuçla yan yana, "sonradan eklendi" notuyla raporlanır.
  3. **Kelime (yüzey) düzeyinde** sınır gövdeye UYGULANMAZ: "bu"yu atıp
     "bunu"yu tutmak aynı gövdeyi özetin yazılışına göre bazen sayar bazen
     saymaz (ölçüm tutarsızlığı).
  4. **Yüzey kelime sayımı** (`kelime_siklik.py --en-kisa 3`, yalnızca
     n=1): temizlik amaçlı ayrı çıktı (`siklik_tr_min3.tsv.gz`); ön kayıtlı
     `siklik_tr.tsv.gz` korunur. Kelime grupları (n>1) için kapalı: arada
     kelime silmek yan yana olmayan kelimeleri bitiştirir.
- **Eşik:** 3 (kullanıcının seçimi).
- **Dayanak (2026-12-07):** Lee (2026) İngilizce özetleri küçük harfli,
  ≥3 harfli kelime biçimleriyle sayıyor (kök bulma yok); Kobak vd. ≥4.

## 8. İşaretçi listeleri

- `analiz/aday_liste_tr.txt`: veriye bakmadan önce yazıldı (2026-10-24, git
  geçmişinde tarihli).
- `analiz/aday_liste_tr_llm.txt`: 3 özetin ChatGPT ile yeniden yazımından
  (2026-10-24); keşif amaçlı.
- `analiz/aday_liste_en.txt`: Kobak vd. kelimeleri (hafızadan; makalenin ek
  listesiyle karşılaştırılacak).
- Planlanan: geleneksel kalıplar kontrol listesi (kullanıcı katkısıyla).

## 9. LLM yeniden yazım deneyi (`deney/`)

- 2018–2021'den 200 özet (her dergiden ≤1, 400–1500 karakter, birleşik
  kelimesiz, Türkçe olduğu doğrulanmış, sabit tohum 20261024).
- ChatGPT, Claude, Gemini'ye aynı komutla, 10'arlı paketler halinde, her
  pakette yeni sohbet; hafıza kapalı.
- Amaç: modellerin eklediği kelime, kalıp, ek ve imla tercihlerini çıkarmak;
  ortak olanlar asıl işaretçiler.
- **Değişiklik (kullanıcı, 2026-11-07): elle yapıştırma yerine API**
  (`deney/api_yeniden_yaz.py`). Gerekçe: hız ve tekrarlanabilirlik (tam model
  sürümü, zaman ve ham cevap kayıtlı). Her istekte tek özet (10'arlı paket
  yok; her özet bağımsız), komut aynı, sıcaklık vb. gönderilmez (servis
  varsayılanı; Claude'un önerisi), her özet 1 kez. Modeller: OpenAI (ücretli
  API), Gemini (ücretsiz katman: Flash), Anthropic (kullanıcının tez için
  aldığı API). Model sürüm adları çalıştırma anında belirlenip
  `deney/README.md`'ye yazılacak. Sınırlılık: API ≠ web arayüzü.

- **Ek koşullar (2026-11-28; dış değerlendirme önerisi):** K1 düzenle (eski
  komut), K2 düzelt (nötr: yalnızca yazım/noktalama/dil bilgisi), K3 çeviri
  (aynı makalenin İngilizce özeti → Türkçe; yazarın kendi Türkçe özetiyle
  karşılaştırılır). K2'de de LLM kelimeleri ekleniyorsa kelimeler komuttan
  değil modelden gelir. Komut metinleri Claude taslağı; kullanıcı açık onayı
  bekleniyor (kullanıcı kodun yazılmasını istedi). Claude: Message Batches
  (%50 fiyat; `claude_batch.py`); Gemini: ücretsiz katman (`api_yeniden_yaz.py`).
  Sınırlılıklar: 2026 modelleri ≠ 2023–2024'te kullanılan modeller; API ≠ web
  arayüzü; örnekler Ekim 2026 ayrıştırmasından (dondurma öncesi) alındı.
- **Claude modeli ve sıra (kullanıcı, 2026-12-03):** `claude-sonnet-5-5`
  (Message Batches, %50 fiyat; ayar gönderilmez, servis varsayılanı).
  Gerekçe (Claude önerisi, kullanıcı kabul): kullanıcıların en çok
  kullandığı model sınıfı. Önce yalnızca K1; K2/K3 metinleri sonra.
- **Zamanlama ve bütçe (kullanıcı, 2026-11-28):** Gemini ücretsiz katmanı
  (Flash: günde 20 istek) 600 istek için yetersiz (~30 gün). Karar: üç model
  de (ChatGPT, Claude, Gemini) ücretli API ile, ay başında bütçe ayrılınca
  çalıştırılacak; kullanıcı tahmini toplam ~30 $. Gemini'nin düşmesi
  durumunda en az iki model (ChatGPT + Claude) şartı korunur (ortak
  işaretçi kuralı).
- **İngilizce orijinalli 13 örnek (kullanıcı, 2026-12-06):** Otomatik
  kontrol 200 örneğin 13'ünde (%6,5; no 9, 49, 66, 71, 73, 75, 107, 110,
  121, 130, 159, 169, 183) "Türkçe özet" alanında İngilizce metin buldu
  (dergi yanlış alana girmiş; örnekler Ekim'de, dil temizliğinden önce
  seçilmişti). Karar: bu 13 örnek `deney_hazirla.py --degistir` ile aynı
  seçim kuralına göre kullanılmamış dergilerden yenileriyle değiştirilir.
  200 örnek baştan GÖNDERİLMEZ: Claude K1'e yalnızca yeni 13 örnek sorulur
  (187 cevap 2026-12-04 tarihli kalır). Aynı model adı ve komut; her cevabın
  dönen model sürümü kayıtlıdır ve iki günün sürümü aynı mı diye kontrol
  edilir (`claude_batch.py durum`). Göndermeden önce yeni örnekler
  `ornek_kontrol.py` ile ve kullanıcının gözüyle kontrol edilir (Türkçe mi,
  İngilizce özeti var mı). K2, K3 ve ikinci model yalnızca değiştirilmiş
  200 örnekle çalıştırılır; İngilizce orijinaller hiçbir yere gönderilmez.
- **Değişiklik sonucu ve K3 örneklemi (kullanıcı, 2026-12-07):**
  `--degistir` 13 değil **19** örnek değiştirdi: 13 İngilizce + 6 Türkçe
  örnek (8, 61, 63, 70, 145, 197); bu 6'sı büyük olasılıkla "boşluk kaybı
  ≥ 2" kuralına takıldı (Ekim'de sözlük yoktu, kontrol yapılamamıştı).
  Değişiklik korundu (kural tutarlı uygulandı); Claude K1'e 19 örnek
  yeniden sorulur. 200 örneğin yalnızca **128'inde İngilizce özet var**
  (dergiler girmemiş; örnekler K3 koşulu yokken seçilmişti). Karar: K3 ek
  örnekle 200'e TAMAMLANMAZ; İngilizce özeti olan ve gözle kontrolde gerçekten
  İngilizce çıkan örneklerle (~122–128) yapılır. Sınırlılık: K3 örneklemi
  K1/K2'den küçük ve İngilizce özet giren dergilerle sınırlı.
- **K2 değişti (kullanıcı, 2026-12-07; hiç gönderilmeden):** Eski K2
  ("yalnızca yazım, noktalama ve dil bilgisi hatalarını düzelt") yerine,
  K1 komutunun "akademik" sözleri çıkarılmış hali (kullanıcının metni):
  "Aşağıdaki özeti, anlamını ve bulgularını değiştirmeden yeniden düzenle.
  Sadece düzenlenmiş özeti yaz; başlık, açıklama veya not ekleme."
  Gerekçe: K1 ile K2 arasındaki TEK fark "akademik" isteği → eklenen
  kelimeler bu istekten mi, modelin kendi yeniden yazma alışkanlığından mı
  geliyor, ayrılabilir. Bedeli: "yalnızca düzelt" türü en hafif kullanım
  ölçülmüyor. Kod adı `notr` (alan `cevaplar[<model>_notr]`).
- **K3 hakkında açık sorunlar (kullanıcı, 2026-12-07; karar bekliyor):**
  (1) yön gerçekçi değil (Türk yazarlar çoğunlukla TR→EN çevirtir; Lee 2026
  çeviri yolunun kaymayı açıklamadığını bildiriyor — kaynak sayfası
  kullanıcı tarafından kontrol edilecek); (2) karşılaştırma tabanı: yazarın
  Türkçe özeti İngilizcenin çevirisi değil → yalnızca Ü gövdelerinin oranı
  (ortak etiket listesi) karşılaştırılır, ayrıca K3 ↔ K1; analizden önce
  yazılmalı; (3) İngilizce özetlere uzunluk/kesiklik kontrolü eklenmeli.
  Claude önerisi: K3 bu makaleden çıkarılsın (ikinci çalışmaya).
- **K3 tutuldu, metin değişti (kullanıcı, 2026-12-07; hiç gönderilmeden):**
  "Aşağıdaki İngilizce özeti Türkçeye çevir. Sadece çeviriyi yaz; başlık,
  açıklama veya not ekleme." ("akademik" sözü çıkarıldı.) Makalede
  "gerçek dünyadaki en olası yol" olarak DEĞİL, yan deney olarak sunulur.
  **K3 analiz kuralı (ÖNERİ, sayımdan önce onaylanmalı):** eklenen kelime
  sayılmaz; yalnızca ortak etiket listesindeki Ü gövdelerinin 1000 kelimede
  sıklığı karşılaştırılır: (a) K3 çıktısı ↔ yazarın kendi Türkçe özeti
  (kullanıcı önerisi), (b) K3 ↔ K1 aynı örneklerde (Claude ekledi; ikisi de
  LLM çıktısı, "çeviri olmak" etkisini kısmen ayırır). İngilizce özet
  kontrolü genişletildi (`ornek_kontrol.py`): 400 karakterden (kullanıcı: Türkçe özetle aynı alt sınır) kısa ve
  noktalama ile bitmeyen (kesik olabilir) özetler işaretlenir; eşikler
  Claude'un seçimi, otomatik çıkarma yok, gözle bakılır.
- **Kesik İngilizce özetler K3'ten çıkarıldı (kullanıcı, 2026-12-07):**
  Kontrol 128 özetin 8'ini "kesik olabilir" diye işaretledi (kısa yok).
  6'sı net kesik → K3 dışı: #25, 60, 100, 191, 193 "(p" ile bitiyor
  ("p<0,05" gibi ifadenin "<" işaretinde kesilmiş olmalı; bizim ayrıştırıcı
  bu hatayı Kasım'da düzeltmişti → kesinti büyük olasılıkla DergiPark
  kaydında), #11 cümle ortasında bitiyor. #184, 196 yalnızca son nokta
  eksik → kaldı. İngilizce özet silinmez; örneğe `k3_haric` notu (gerekçeli)
  düşülür, gönderme programları K3'te atlar. **K3 = 122 örnek.**
  Sınırlılık notu: aynı "<" kesintisi DergiPark'taki bazı Türkçe özetlerde
  de olabilir (ana analizde birkaç kelime kaybı; sonucu değiştirmesi
  beklenmez, ölçülmedi).
- **İkinci model (2026-12-07):** OpenAI `gpt-6.2-sol` (Claude önerisi;
  kullanıcı OpenAI model sayfasının ekran görüntüsüyle teyit etti: "go-to
  model for everyday work", $2 / $10 milyon token giriş/çıkış = Sonnet 5.5
  normal fiyatıyla aynı → aynı sınıf). Bu model her zaman "düşünür"
  (reasoning: low…max; "none" yok); ayar gönderilmez, servis varsayılanı
  (Claude ile aynı karar). Düşünme token'ları çıkış olarak faturalanır ve
  kaydedilir. `api_yeniden_yaz.py` tek tek gönderir (Batch indirimi yok).
  Dönen tam sürüm adı her cevapta kayıtlı (`api.chatgpt.donen_model`).
  Önce 3 örnekle deneme ve maliyet hesabı.

- **Lee (2026) pozitif kontrolüyle karşılaştırma (2026-12-07):** Lee 2019
  malzemesiyle 16 koşul: taslak (başlıktan, 300–400 ve 600–700 karakter),
  düzenleme ("içeriği değiştirmeden cilala"), yeniden yazma ("kaba
  taslağı gönderim standardına göre yeniden yaz"), çeviri (İngilizce
  özetten "gönderim standardında Korece öz" = çeviri + düzenleme); 5 model
  (gpt-4o-mini, gpt-5.6-luna/terra, Claude Sonnet 5, EXAONE 3.5). Yalın
  dil bilgisi düzeltme koşulu yok. Ölçü: model özetlerinin yüzde kaçında
  işaretçi var, gerçek 2019 ve 2026 oranlarıyla kıyas (çiftli koşullarda
  özgün özetle de).
  Bizde: K1 ≈ düzenleme ile yeniden yazma arası; taslak koşulu yok.
- **K2/K3 komutları — ÖNERİ (2026-12-07; SONRA KARARLAŞTIRILDI, bkz. §9 "K2 değişti" ve "K3 tutuldu"; kullanıcı tartışması, son onay ve
  `deney_ornekleri.json` kontrolü bekleniyor):**
  - K1 değişmez (gönderildi). Kullanıcı: "akademik" Türkçede bu tür
    komutlarda çok kullanılır → K1 gerçekçi ana koşul.
  - K2 = K1'den yalnızca "akademik" sözleri çıkarılmış: "Aşağıdaki özeti,
    anlamını ve bulgularını değiştirmeden yeniden düzenle. Sadece
    düzenlenmiş özeti yaz; başlık, açıklama veya not ekleme." Gerekçe: eski
    katı K2 ("yalnızca yazım/noktalama/dil bilgisi, başka değişiklik yok")
    kendi sorusunu sınayamaz; tek fark ilkesi. "Cilala" Türkçede doğal
    değil (kullanıcı), bu yüzden Lee'nin sözü çevrilmedi.
  - K3 = "Aşağıdaki İngilizce özeti Türkçeye çevir. Sadece çeviriyi yaz;
    başlık, açıklama veya not ekleme." ("akademik" çıkarıldı; Lee'den farklı
    olarak yalın çeviri, bilinçli tercih.)
  - K3 ölçüsü (öneri): eklenen kelime değil, Lee gibi Ü gövdelerinin geçtiği
    özet oranı; yazarın kendi Türkçe özetiyle kıyas. Sınırlılık: yön
    (Türk yazarlar çoğunlukla Tr→İng çevirtir).
  - İngilizce özet kontrolü (öneri, eşik Claude'un): ≥80 Latin harfi ve dil
    tespiti "en".

### 9.1 Deney çıktılarının analizi — ilk öneri Claude 2026-12-04; elle kontrol tasarımı ve sayım kuralları ONAYLANDI 2026-12-14, uygulama ayrıntıları ONAYLANDI 2026-12-16 (hepsi sayımdan önce; aşağıdaki işaretli maddeler geçerli)

**Kalite kontrolü (kelime saymadan önce; `deney/cikti_kontrol.py`):**
- Otomatik: boş cevap; uzunluk oranı %70–140 dışı; orijinalde olup cevapta
  olmayan ya da sonradan eklenen SAYILAR (bulgu değişmiş olabilir); başlık /
  açıklama izi; İngilizceye kayma (sık İngilizce kelime oranı > %5). Eşikler
  Claude'un seçimi; yalnızca "bakılacaklar" listesi üretir.
- Elle: rastgele 20 örnek (tohum 20261204); S1 anlam ve bulgular korunmuş mu
  (E/H/K), S2 bilgi eklenmiş/çıkarılmış mı (E/H). Oranlar Wilson %95 ile
  makaleye girer.
- **Elle kontrol tasarımı — ONAYLANDI (kullanıcı, 2026-12-14; hiçbir cevap
  elle okunmadan, sayım yapılmadan).** Yukarıdaki "Elle" maddesinin yerine geçer:
  - Kapsam: (a) düzenleme: K1 ve K2'nin dört cevap alanında da (claude,
    claude_notr, chatgpt, chatgpt_notr) cevabı olan örneklerden rastgele
    **20**; aynı 20 orijinal dört cevapla birlikte okunur. (b) çeviri: K3'ün
    iki alanında da (claude_ceviri, chatgpt_ceviri) cevabı olan ve `k3_haric`
    notu olmayan örneklerden ayrı rastgele **20**. Toplam 120 değerlendirme.
    Örnek sayısı 20 Claude'un seçimi (20/20 doğru → Wilson %95 alt sınır
    ~%84).
  - Sorular: S1 anlam ve bulgular korunmuş mu (K3: çeviri İngilizce özetin
    anlamını doğru aktarıyor mu) **E / K / H**; K = ana bulgu doğru, bir
    ayrıntı kaymış (ör. olasılık → kesinlik, kapsam genişlemesi, ilişki →
    neden); K seçilince "not"a neyin kaydığı yazılır. S2 orijinalde olmayan
    bilgi **eklenmiş** mi E/H. S3 orijinaldeki bilgi **çıkarılmış** mı E/H
    (eski tek S2 ikiye bölündü: ekleme ve kısaltma ayrı raporlanır). İfade
    değişikliği (eş anlamlı kelime, cümle yapısı) bilgi değişikliği değildir;
    kelime seçimine bakılmaz.
  - **Kör düzen:** cevaplar A/B/C/D (çeviride A/B) diye etiketlenir, sıra her
    örnekte rastgele; eşleşme gizli "anahtar" sayfasında, değerlendirici
    doldururken açmaz. (Üsluptan tahmin tamamen önlenemez.)
  - Tohumlar: örnek seçimi 20261204 (iki küme ayrı ayrı), etiket sırası
    20261205. Raporlama: her model × koşul ayrı; S1 katı (E) ve geniş (E+K)
    oran, S2 ve S3 "hayır" oranı; hepsi Wilson %95.

**Eklenen kelimelerin sayımı (öneri; eşikler Claude'un seçimi):**
- Birim: gövde (DergiPark analiziyle aynı, Zemberek); ek olarak kelime düzeyi.
- Her örnek bir çift (orijinal, model cevabı). Her gövde için:
  EKLENEN = cevapta var, orijinalde yok olan çift sayısı;
  ÇIKARILAN = orijinalde var, cevapta yok olan çift sayısı.
- "Model işaretçisi": EKLENEN ≥ 10 (200 çiftin %5'i) ve EKLENEN ≥ 3 ×
  ÇIKARILAN. (Kobak vd.'nin "frekans artışı" mantığının çiftli karşılığı.)
- Karşılaştırma: model işaretçilerinin kaçı DergiPark'ta 2024/2025'te aşırı
  çıkan ve ortak listede Ü olan gövdeler; aynı sıklıktaki rastgele gövdelerle
  kıyas.
- **SAYIM KURALLARI — ONAYLANDI (kullanıcı, 2026-12-14; sayım yapılmadan,
  elle kontrol yapılmadan, model cevapları okunmadan; yalnızca otomatik
  kontrolün örnek no + sorun türü listesi görüldü). Yukarıdaki öneriyi
  aşağıdaki şekilde değiştirir:**
  1. *Model işaretçisi (ana kural):* her gövde için eşleştirilmiş McNemar
     testi (b = EKLENEN, c = ÇIKARILAN çift sayısı) + Benjamini–Hochberg
     düzeltmesi; ayrıca EKLENEN ≥ 10 (çok seyrek gövdeleri elemek için).
     Model × koşul ayrı. *Sağlamlık kontrolü:* eski "EKLENEN ≥ 10 ve ≥ 3 ×
     ÇIKARILAN" kuralı da uygulanır, iki listenin örtüşmesi raporlanır
     (büyük örtüşme = eşik seçimi sonucu değiştirmiyor).
  2. *Ortak işaretçi:* K1'de iki modelde de işaretçi olan gövdeler (asıl
     liste); tek modelde olanlar "modele özgü" olarak ayrı raporlanır.
     Gemini eklenirse: üç modelden en az ikisi.
  3. *K1 ↔ K2 ("akademik" sözünün etkisi):* "birinde eşiği geçti, öbüründe
     geçmedi" sınıflaması YAPILMAZ (anlamlılık farkı ≠ anlamlı fark). Aynı
     200 özette gövdenin K1 çıktısında ve K2 çıktısında bulunup bulunmadığı
     doğrudan McNemar ile karşılaştırılır; fark anlamlıysa "akademik"
     sözünün etkisi var.
  4. *DergiPark ile karşılaştırma:* ana ölçü = ortak işaretçilerin kaçı
     DergiPark'ta 2024 ya da 2025'te aşırı çıktı (Ü şartı YOK; Ü etiketi
     yalnızca aşırı gövdelerde olduğu ve model kelimeleri çoğunlukla üslup
     olduğu için tabanı bozar). Ü şartlı oran ikinci ölçü. Taban: 2018–2021
     sıklık dilimlerine göre eşleştirilmiş rastgele gövdeler, 1000 çekim,
     sabit tohum; raporlanan değer = rastgele çekimlerin gözlenen örtüşmeye
     ulaşma oranı (permütasyon p). Ters yön de raporlanır: DergiPark'ta
     artan Ü gövdelerinin kaçı model işaretçisi.
  5. *K3:* Ü gövdelerinin 1000 kelimedeki sıklığı (özet başına "en az bir
     Ü" ölçüsü değil: "bir, için, bu" gibi gövdeler yüzünden tavan sorunu)
     + gövde gövde tablo (etki birkaç gövdeden mi geliyor). Ana
     karşılaştırmalar: (a) K3 ↔ yazarın Türkçe özeti, (b) **K3 ↔ K2** (ikisi
     de "akademik"siz; tek fark düzenlemek / çevirmek); K3 ↔ K1 ek olarak.
     K3 dışı kalan 78 örneğin nedenleri dökülür, dergi ve yıl dağılımına
     bakılır (yoğunlaşma var mı); makaleye yazılır.
  - *Uygulama ayrıntıları — Claude önerisi; kullanıcı ONAYLADI 2026-12-16 (sayımdan önce; elle kontrol bitmişti):* (i) McNemar tam
    (binom) ve tek yönlü (b > c); (ii) BH yanlış keşif oranı q = 0,05;
    (iii) BH ailesi = uyumsuz çift sayısı b + c ≥ 10 olan gövdeler (süzgeç
    yöne bağlı değil), işaretçi = q < 0,05 ve b ≥ 10; (iv) K1↔K2 testi her
    modelde, o modelin K1 ya da K2 işaretçisi olan gövdelerde, iki yönlü,
    ayrı BH; (v) permütasyon p = (k + 1) / (1000 + 1); ters yönün tabanı da
    aynı eşleştirmeyle; (vi) K3 testleri örnek başına sıklıklarla Wilcoxon
    eşleştirilmiş işaretli sıralar testi.
  - *Önceden not (2026-12-16, sayımdan önce):* rakamlar kelime sayılmadığı
    için modelin rakamı yazıya çevirmesi ("8 haftalık" → "sekiz haftalık";
    otomatik kontrolde görüldü) sayı kelimesini EKLENMİŞ gösterir. İşaretçi
    için ≥ 10 özet gerektiğinden sonucu büyük olasılıkla etkilemez; listede
    sayı kelimesi ("iki", "sekiz") çıkarsa nedeni budur, ayrıca işaretlenir.
  - *Gövdeleme kalitesi:* Zemberek'in tanımadığı kelime oranı orijinal ve her
    model cevabı için ayrı raporlanır (`sayim.py isaretci`); model metinlerinde
    gövdelemenin aynı kalitede çalıştığını göstermek için.
  - **Kural 4 ve 5 için uygulama ayrıntıları — dış değerlendirme eleştirisi
    üzerine, Claude önerisi, KULLANICI ONAYLADI 2026-12-26; kural 4 ve 5
    HESAPLANMADAN ÖNCE yazıldı** (kural 1–3 sayımı 17 Aralık'ta yapılmıştı;
    kural 4 ve 5 çıktısı hiç görülmedi). Kuralın kendisi (yukarıdaki madde 4
    ve 5) değişmez; aşağıdakiler kuralın bıraktığı boşlukları doldurur:
    1. *Taban eşleştirmesi (kural 4):* "2018–2021 sıklık dilimleri" yerine
       **yakın-sıklık eşleştirmesi**. Gerekçe: Zipf dağılımında eşit sıralı
       dilimlerin en üstü aşırı geniştir; 21 işaretçi sık gövdeler olduğundan
       kendilerinden çok daha seyrek gövdelerle eşleşip tabanı yapay olarak
       düşürebilir ve p'yi olduğundan küçük gösterebilir. Yöntem: her işaretçi
       için 2018–2021 ortalama özet-oranı (ham) log ölçeğinde kendisine en yakın
       **50 gövde** aday olur (adaylar: yalnızca harflerden oluşan, hiçbir
       koşulda/modelde işaretçi olmayan gövdeler); her çekimde her işaretçiye
       aday kümesinden bir gövde (çekim içinde tekrar yok), 1000 çekim, sabit
       tohum, p = (k + 1)/(1000 + 1). *Makale cümlesi (kullanıcı):* "yerel
       sıklık eşleştirmesi ile yeterli aday çeşitliliği arasında denge kurmak
       amacıyla 50 en yakın komşu seçilmiştir." (50 Claude'un seçimi, kullanıcı
       onayladı.) *Şeffaflık:* en sık birkaç işaretçinin 50. komşusunun
       sıklığı ve işaretçiyle oranı hesaplanıp raporlanır; çok uç bir sıçrama
       varsa makalede dipnotta belirtilir. *Sağlamlık:* log10 sıklıkta 0,1
       genişliğinde dar dilimlerle eşleştirme de raporlanır.
    2. *Ham sayılar:* her oran ham sayıyla ve Wilson %95 aralığıyla birlikte
       verilir (ör. 14/21). 21 gövdede tek bir gövde oranı ~%4,8 oynatır;
       makale metninde yazılır. Ü şartlı oran (ikinci ölçü) için ek eşik
       konmadı; ham sayı olarak raporlanır.
    3. *K3 örneklem temsil edilebilirliği (kural 5):* K3 yalnızca İngilizce
       özeti olan ve kesik olmayan örneklerde var (122/200). Dışlanan 78 ile
       kalan 122 şu açılardan karşılaştırılır: Türkçe özet uzunluğu (Mann–
       Whitney), yıl dağılımı (permütasyon ki-kare), dergi yoğunlaşması,
       dışlama nedenleri. Ek olarak K1/K2 işaretçi listesi (kural 1–3) yalnız
       122'de yeniden hesaplanıp 200'lük sonuçla karşılaştırılır. Sonuç
       makalede yorumlanır; K3 bulguları "İngilizce özeti olan makalelere"
       genellenebilir diye sınırlılığa yazılır. *Zamanlama notu:* dışlama
       nedenlerinin dökümü ve uzunluk/yıl/dergi sayıları kural 5 çıktısından
       ÖNCE kabaca görüldü (72 İngilizce özet yok, 6 kesik; uzunluk medyanı
       121 ↔ 122; yıllar benzer; dergi başına ≤ 1 özet); K3 sıklık sonucu
       görülmedi.
    4. *Çoklu test (kural 5):* 6 Wilcoxon testi (2 model × 3 karşılaştırma).
       Ham p ve **Holm** düzeltmeli p birlikte verilir; Bonferroni eşiği
       0,05/6 ≈ 0,0083 not edilir. Yorum Holm değerine göre yapılır.
    5. *Etki büyüklüğü (kural 5):* her Wilcoxon'un yanında eşleştirilmiş
       farkların **medyanı** (1000 kelimede) ve eşleştirilmiş sıra-çift
       korelasyonu **r = (W⁺ − W⁻)/(W⁺ + W⁻)**; her koşulun ham medyanı da
       tabloda. Testler iki yönlü, sıfır farklar atılır (Wilcoxon'un standart
       davranışı).
    6. *Diğer Claude seçimleri (kuralda yok):* "aşırı" = `asiri_kullanim.py`
       Kobak kuralı (δ > 0,01 ya da sıklığa bağlı kat eşiği), taban T−2;
       değerlendirilemeyen (hedef ya da önceki yılda sıklığı < 1e-4) gövde
       "aşırı değil" sayılır, işaretçi ve rastgele gövdelerde aynı;
       kural 4 ana ölçüsü 2024 **ya da** 2025 (birleşim); ters yön ana oranı
       ortak 21'e göre, ikinci satır iki modelden herhangi birinin K1
       işaretçisine göre, ters yönün tabanı aşırı olmayan gövdeler arasından
       aynı eşleştirmeyle; Ü kümesi = hocanın 241 Ü gövdesi; K3 sıklığı =
       Ü gövde tokenı / kelime sayısı × 1000; karşılaştırmalarda üç koşulda da
       cevabı olan örnekler (aynı örneklem).
  - **Kod incelemesi sonrası notlar (2026-12-26, kural 4/5 hâlâ HESAPLANMADAN;
    kuralların hiçbiri değişmedi):** (i) *Uzunluk:* McNemar'da "gövde metinde
    var mı" ölçüsü metin uzadıkça artar; cevap/orijinal kelime oranı
    raporlanır (`sayim.py isaretci`; betimleyici). 17 Aralık verisinden
    medyanlar 0,93–1,01; belirgin uzama az (cevap > %10 uzun: en çok 13/200,
    Claude K1'de 12/200, ChatGPT K1'de 13/200), kısalma daha yaygın (cevap
    < %10 kısa: ChatGPT K1 39/200, K2 72/200): uzunluk etkisi işaretçi
    bulmayı zorlaştırır, kolaylaştırmaz. Uzunluğa göre ayarlı
    duyarlılık analizi kapsam dondurmasına (kapsam.md) girmedi; sınırlılık.
    (ii) *K1↔K2 testi (kural 3):* test edilen gövdeler zaten "K1 ya da K2
    işaretçisi" diye seçilmiş; seçim sonrası karşılaştırma iyimser olabilir,
    makalede "keşif amaçlı" diye etiketlenir. (iii) *Taban sıfır:* 2018–2021'de
    hiç geçmeyen işaretçi log ölçekte eşleştirilemez; `dergipark` bunları
    "dosyada yok / taban sıfır / harf dışı" diye ayrı sayıp yazar (sayı
    makalede verilir). (iv) *Dar dilim sağlamlığı:* sabit kutu yerine
    işaretçiyi ortalayan ±0,05 log10 penceresi (genişlik yine 0,1). (v) Kod:
    Wilcoxon farkları 9 basamağa yuvarlanır (kayan nokta beraberliği), satır
    sıraları sabitlendi (sonuç değişmedi; `isaretci`/`k1k2` çıktısı 17 Aralık
    ile aynı, yalnız eşit q/b'li satırların sırası değişti), tohum tüm
    permütasyon testlerinde aynı (20261226) — makalede belirtilir.
  - **`alt_sinir_govde.py` kod incelemesi (2026-12-26; hesaplama ve kurallar
    DEĞİŞMEDİ, yalnızca denetim/çıktı):** etiket sayımı basılır ve
    {Ü, İ, B, D, boş} dışı etikette durulur; tek harften uzun ham etiket
    uyarısı; `asiri yillar` hücresi boşsa/ondalıksa hata vermez, boşlar
    sayılıp uyarılır; C plasebo ve C/A ana satırlarında küme boyutu
    (gövde sayısı) basılır; yıl başına özet sayısı 2015–2025 basılır;
    `assert` yerine `SystemExit`; Excel dosyaları kapatılır. Makalede söylenecek
    (kodla ilgisiz, yöntem notu): (a) plasebo kümeleri ana kümelerden küçük
    (A: 2–19 gövde; ana 49 ve 101) ve Δ'nın mutlak değeri küme boyutuyla
    ölçeklendiğinden "plaseboyu geçti" yorumu boyutlarla birlikte verilir;
    (b) 2025 ölçümünde karşı-olgusal taban 2023 (ChatGPT sonrası), seçim
    tabanı ise 2022: 2023 etkilenmişse q büyür, Δ küçülür (muhafazakâr);
    (c) Δ için güven aralığı verilmez; dergi kümeli bootstrap (Lee 2026
    önerisi) kullanıcı kararıyla (2026-12-25) kapsam dışı, Sınırlılıklar'da.
- Ön bilgi notu: 3 deneme örneğinden "öne çıkmak" ve "çerçeve" Claude
  tarafından kullanıcıya gösterildi (2026-12-03); bu gövdeler için ayrı bir
  beklenti kurulmayacak.

 (kullanıcı onayı, 2026-11-05)

Veri temizliğinde bilerek düzeltilmeyen ya da düzeltilemeyen sorunlar.
Ortak gerekçe: her biri verinin küçük bir kısmını etkiliyor; daha fazla
temizliğin getirisi azalırken yeni hata ekleme riski artıyor.

1. **OCR kaynaklı bozuk metinler.** Taranmış PDF'ten çıkarılmış bazı
   özlerde harf hataları ve anlamsız diziler var. Bunları otomatik düzeltmenin
   güvenilir bir yolu yok; dokunulmadı.
2. **Bozuk karakter kodlaması (mojibake).** Örn. `2008â"2009` (tire yanlış
   kodlamayla okunmuş). Geri çevirme hatalı olabileceğinden yapılmadı;
   kelime kuralı yalnızca harf dizilerini aldığı için etkisi sınırlı.
3. **Kalan birleştirici işaretler.** NFC sonrasında harfe bitişik kalan
   işaretler çoğunlukla meşru (istatistikte X̄, transliterasyon alt
   çizgileri: `dj̲ihād`, `Os̠māniyye`); fazladan işaretli birkaç kelime
   (`gö̈revleri`) bölünmüş sayılabilir. Fazladan noktalı i (`i̇`) ayrıca
   ölçülecek (bkz. 2026-11-06 günlüğü).
4. **İngilizcede birleşik (yapışık) kelime onarımı kapalı.** Onarım
   yalnızca Türkçe için doğrulandı (§5). İngilizce özler ikincil rolde
   (yöntemin çalıştığını gösteren kontrol); ek temizlik yapılmadı.
5. **İki dilli alanlar analiz dışı.** Aynı alanda Türkçe ve İngilizce
   birlikte olan özler bölünmeye çalışılmadı, dışarıda bırakıldı (§4.4).
6. **Üç ve daha çok parçalı yapışmalar bölünmüyor.** Birleşik kelime
   onarımı yalnızca iki parçaya bölüyor; daha uzun yapışmalar tek "kelime"
   olarak kalıyor (nadir oldukları için aşırı kelime hesabına girmezler).

7. **Başlık silme kuralının yan etkisi (2026-11-23, kullanıcı kararı:
   sınırlılık; veri dondurması açılmadı).** `oai_ayristir.py` `BASLIK`, "ÖZ"
   ya da "ÖZET"ten sonra büyük harf gelince başlık sayıyor; tamamı büyük
   harfli "ÖZ…" kelimeleri (ÖZEL → EL, ÖZELLİKLE → ELLİKLE) ve rakama bitişik
   başlıkları (ÖZET1960 → ET1960) bozuyor. Ölçüm (`toplama/hata_etkisi.py
   baslik`): başlığı silinen 23.295 öz alanından en fazla 228'i (bir kısmı
   aslında doğru silinmiş büyük harfli bitişik başlık: ÖZETAMAÇ); tüm öz
   alanlarının ~%0,02'si, her birinde yalnızca ilk kelime. Bulan: dış
   değerlendirme (2026-11-22).
8. **Büyük harfli Türkçe kelimelerin küçültülmesi (2026-11-23, kullanıcı
   kararı: sınırlılık).** `kelime_siklik.py` tamamı büyük harfli ve ÇĞİÖŞÜ
   içermeyen kelimeleri İngilizce kısaltma sayıp İngilizce kurala göre
   küçültüyor (COVID → covid doğru; AMACI → amaci, ISI → isi yanlış).
   Ölçüm (`hata_etkisi.py harf`; "Türkçe" = küçük harfli metinde Türkçe
   küçültmesi daha sık): etkilenen TR özet yılda %0,4 (2015) – %0,9 (2025).
   Ayrım nadir kısaltmaları da (ICC, ARIMA, MRI) Türkçe saydığı için bu
   oranlar üst sınır. Tek bir kelimenin δ > 0,01 olması için özetlerin %1'i
   gerekir; etki bunun çok altında.

### 10.1 İlgili düzeltme: İngilizce küçük harfe çevirme (2026-11-05)
- `kelime_siklik.py` İngilizce özlerde `.lower()` kullanıyordu; Python bu
  komutla "İ"yi "i" + ayrı nokta (U+0307) yapar ve kelime bölünür
  ("İstanbul" → `i` + `stanbul`; Türk yer/kişi adları İngilizce özlerde sık).
  Düzeltme (kullanıcı onayı): küçültmeden önce "İ" → "i". "I" İngilizcede
  "i" kalır. Türkçe taraf zaten tezdeki `turkce_kucuk_harf` yöntemiyle
  doğruydu.
- Kaynaktan bozuk gelen `i` + U+0307 (`Ni̇ghti̇ngale`) için ayrı sayım
  türü eklendi: `karakter_kontrol.py --tur fazla_noktali_i` (yalnızca
  sayar). NFC bunu düzeltemez (tek parçalı karşılığı yok). Sayıma göre
  `temiz()`'e "i + U+0307 → i" kuralı önerilecek; eşik yok, karar kullanıcıda.
- **Sayım (kullanıcı, 2026-11-10, yalnızca TR, 667.474 öz):**
  `fazla_noktali_i` 50 öz (%0,0075), 162 kez; yıllara göre 0–2,2/10.000,
  belirgin eğilim yok. `nfc_sonrasi_isaret` 779 öz (%0,12), 1.704 işaret;
  2013–2022 artıyor (1,3 → 25/10.000), 2022 sonrası düz (17–21) → LLM
  dönemiyle çakışan sahte artış üretmez; dokunulmadı (sınırlılık, §10 madde 3).
- **Karar (kullanıcı, 2026-11-10):** `temiz()`'e "i + U+0307 → i" kuralı
  eklendi, TR ve EN (bütün alanlar). NFC'den ÖNCE uygulanır (i + nokta + ´
  gibi durumlarda kalan işaret NFC ile tek harfe birleşsin). Raporda "fazla
  noktali i duzeltildi" sayılır. Doğrulama: tüm vakalar elle kontrol
  (≤73 ise hepsi; kullanıcı, `karakter_kontrol_fazla_i.xlsx`).
- **Sonuç (kullanıcı, 2026-11-10):** TR + EN tüm vakalar (64 öz; ≤73
  olduğu için örneklem değil tam sayım): 62 doğru, 0 yanlış, 2 boş →
  **62/62 = %100 (%95 Wilson 94,2–100)**.
