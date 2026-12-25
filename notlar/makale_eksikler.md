# Makale: eksikler ve yarın düzenlenecekler (2026-12-25)

Kaynak: yazım sırasında açık kalan yerler. Yazıldıkça işaretlenir. Makale
metni `makale/makale_taslak.docx`; gri köşeli parantezli "yazılacak" notları
ve [KAYNAK] / [eklenecek] işaretleri bu listenin karşılığıdır.

## Yazılmamış bölümler
- [ ] Öz / Abstract (~200 kelime)
- [ ] 1. Giriş
- [ ] 3. Bulgular (3.1–3.6; Tablo 1 ve Tablo 2 dahil)
- [ ] 4. Tartışma
- [ ] 5. Sınırlılıklar (2.1–2.5'te "Bölüm 5" diye atıf verilen maddeler:
      kalan veri hataları, kappa/koşul farkı, Lee'nin iki yöntemi uygulanmadı,
      Zemberek tutarsızlığı, plasebo negatif sapmaları, yıl doğruluğu %68,5)
- [ ] 6. Sonuç, Kaynaklar (biçim dergiye göre), Ekler (Ek 1 karar dökümü,
      Ek 2 uzun panel, Ek 3 ilk işaretleyicinin etiketleriyle sonuçlar)

## Hesaplanmamış / bulunamamış sayılar
- [ ] Kobak kontrol seti kappa değerleri (2.3'te [eklenecek]; notlarda yok)
- [ ] %5 ve %20 eşikleriyle sağlamlık (2.4'te [eklenecek]; hesaplandı mı belli değil)
- [ ] Deney kural 4: ortak işaretçilerin DergiPark 2024/2025 örtüşmesi,
      permütasyon p, ters yön (sayim.py'de yok/çalıştırılmadı)
- [ ] Deney kural 5: K3 Ü gövdesi sıklığı (Wilcoxon)
- [ ] Tablo 1 (yıllara göre özet sayısı), Tablo 2 (A/C/plasebo)

## Kaynak / doğrulama (kullanıcı)
- [ ] Kobak vd. 2025 künyesi; Zemberek künyesi (Akın & Akın 2007)
- [ ] Lee (2026) künyesi (2.4)
- [ ] ULAKBİM TR Dizin ölçütü: "sağlık bilimleri dergilerinden yılda ≥12
      araştırma makalesi" güncel ölçütten doğrulanacak (2.2)
- [ ] Model sayfaları (claude-sonnet-5-5, gpt-6.2-sol) (2.5)
- [ ] ULAKBİM "DergiPark hakkında" sayfası içeriği ve erişim tarihi; Tamer
      vd. (2020) tam metni (şimdilik yalnızca öz görüldü)

## Karar / kontrol bekleyenler
- [ ] 2.2 birleştirme listesi önerisi (kurulmasın, sınırlılık) onayı
- [ ] "%10 eşiği" makalede kimin seçimi diye yazılacak (notlarda Claude
      önerisi, kullanıcı onayı)
- [ ] A2 cümlesi (2.4) daha net yazılacak
- [ ] 2.3'te "yazar hipotezleri bilen ve önyargılı olabilir" ve İngilizce
      düzeyi cümleleri makalede kalacak mı
- [ ] Hedef dergi (Türkbilig değerlendiriliyor); gönderim biçimi şablonu
- [ ] Hoca raporu: gönderilen eski sürümde K2 yanlış yazılmıştı (düzeltildi)

## Ek: deney komutları ve örnek cevaplar (kullanıcı önerisi, 2026-12-25)
- [ ] Ek 4: K1, K2, K3 komutlarının tam metni (K2 2.5'te "…" ile kısaltıldı),
      model sürüm adları ve deney tarihleri
- [ ] Ek 5: örnek özetler: orijinal + Claude K1 + ChatGPT K1 + K2; ortak
      işaretçi kelimeler kalın. Karar bekliyor: kaç örnek (2–3), seçim kuralı
      (öneri: sabit tohumla rastgele, kural Ek'te yazılı; alternatif
      "açıklayıcı" seçim → seçim yanlılığı notu), kimlik: orijinal özet kelimesi
      kelimesine gösterilecekse ATIF VERİLİR (yazar, yıl, başlık, dergi; Kaynaklar'a
      "deney örneği"); anonimleştirme atıf yerine geçmez; ilk öneri (anonim)
      geri alındı, 2026-12-25; dergi etik politikası ve alıntı koşulları
      kullanıcı/danışman tarafından kontrol edilecek
- [ ] Ham cevapların tamamı (`deney/api_ham_*.jsonl`) veri/kod paylaşım
      paketine konsun mu (kullanıcı kararı)

### Durum (2026-12-25 akşam)
- [x] Ek 4 (komutlar) ve Ek 5 (örnek no 189, iki model × K1/K2/K3) yazıldı;
      atıf: Aslan ve Özbilgin (2021), kaynakçaya eklendi. Seçim: tohum 20261225
      (Claude seçti, tek çekiliş; kullanıcı ONAYLADI 2026-12-25: "rastgele
      seçmekte problem yok", üç koşulda ortak olma şartı yeterli). Orijinal özetin
      İngilizcesi de eklendi (kullanıcı: "herşeyi koyalım, venue formatına
      sığmazsa çıkarırız"). İşaretçi kelimeler kalın yapılmadı.
- [ ] Kaynakça biçimi: kullanıcının verdiği künye aynen girildi (başlık Title
      Case, "&"); dergi biçimi belli olunca düzenlenecek. Atıf bağlantısı
      (izlik.org) Claude tarafından doğrulanamadı.
- [ ] Yazarların örneği kullanma/alıntı koşulları (dergi etik politikası)
- [ ] Venue formatına göre Ek 3–5 kısaltılacak/çıkarılacak (kullanıcı kararı: önce hepsi konur)

## K4 (Türkçe → İngilizce çeviri koşulu): karar 2026-12-25
- Kullanıcı sordu; Claude önerisi (kabul edildi, "tamam devam edelim"): şimdi
  eklenmez (kapsam 16 Aralık'ta donduruldu, İngilizce tarafın sayım planı yok).
- [ ] Sınırlılıklar'a cümle: "K3 İngilizceden Türkçeye çevirmedir; Türk
      yazarların daha olası yolu olan Türkçeden İngilizceye çeviri
      sınanmamıştır."
- [ ] "Gelecek çalışma"ya K4 yazılacak (komut, örnek, sayım kuralı sonuçtan
      önce); hocaya sorulacak: K4 eklensin mi? (hoca isterse ve zaman varsa)
- [ ] K4 tasarım notu henüz yazılmadı (hocanın cevabına bırakıldı)

## Tartışma/Sınırlılıklar: yazım–yayın gecikmesi ve alan farkı (kullanıcı sorusu, 2026-12-25)
- [ ] Tartışma: hipotez (TEST EDİLMEDİ): 2024 yayımlanan özetlerin çoğu 2023'te
      yazılmış olabilir (LLM yeni yaygınlaşıyor); alanlara göre benimseme farkı
      (bilgisayar/mühendislik daha erken, teknolojiyle iç içe olmayan alanlar
      geç) olabilir. Lee (2026): Korece 2023'te hareket yok, 2024 ılımlı, 2025
      iki katı (tutarlı, kanıt değil). Karşıt açıklamalar: tavan etkisi
      (p %90–94), gövde seçimi, 2023'ün 2025 tabanına girmesi.
- [ ] Sınırlılıklar: yıl = çevrim içi yayın yılı; yazım–yayın gecikmesi
- [ ] Gelecek çalışma: alan bazlı analiz (kapsam.md "sonraya")
- [ ] Kaynak gerekli: yazım–kabul gecikmesi hakkında genel bir kaynak (tek
      derginin istatistiği yeterli değil); alanlara göre LLM benimsemesi

## 2026 doğrulaması (kullanıcı fikri, 2026-12-25)
**KARAR (kullanıcı, 2026-12-25): ana makaleye "ek doğrulama" olarak girer; Ocak'ta
yetişmezse ikinci makale olarak yazılır. Ana makale 2026'yı beklemez.**
Kullanıcı: Ocak başında DergiPark'ı yeniden çek, 2026 olmayanları çekerken
temizle (at), kalan 2026'ya aynı işlemleri uygula, sonra tek kontrol.
- Claude'un değişikliği: arşiv kuralı (oai_ayristir.py `arsiv_bilgisi`,
  cilt ≤ toplu yüklenen en büyük cilt) dergi başına TÜM kayıtlara bakıyor →
  2026 olmayan kayıtlar için yalnızca (dergi, tarih, cilt) hafif tablosu
  saklanmalı; özet atılmalı. Aksi halde arşiv ayıklaması donmuş veriden
  farklı çalışır.
- [ ] Temizlik: yalnız 2026'ya, donmuş sözlük ve onaylı bölme listesiyle
      (yeni sözlük kurulmayacak); listede olmayan yeni kelimeler raporlanır.
- [ ] Tek kontrol: Ocak–Ekim 2026 çakışan kayıtlar (donmuş veride 22.149
      güvenilir yıllı makale): yeni boru hattı çıktısı ↔ donmuş çıktı.
- [ ] Çekme süresi kısalmaz (tüm arşiv gezilir, Ekim'de ~3 gün).
- [ ] İKİNCİ ÖN KAYIT sonuçlardan önce: işaretçi listesi, taban (2026 için
      T−2 = 2024, LLM dönemi → alt sınır küçülür), plasebo.
- [x] Soru yanıtlandı (kullanıcı 2026-12-25: "baktığımı hatırlamıyorum"). Notlarla
      kontrol: 2026 için yalnızca makale sayısı (22.149 güvenilir yıllı) ve
      ortalama özet uzunluğu (186 kelime) görülmüş; kelime/işaretçi sonucu
      görüldüğüne dair iz YOK (yıllara göre aşırı kelime tabloları 2018–2025;
      günlükteki "2026: %22" sahte veriyle kod denemesi). Ön kayıtta
      "sayı ve ortalama özet uzunluğu görüldü, işaretçi sonuçları
      görülmedi" diye açıkça yazılacak.
- [ ] KARAR (kullanıcı, 2026-12-25): Ocak'ta veri çekilecek; ne olarak
      (ek / ikinci makale) yazılacağına DANIŞMAN karar verecek → hocaya
      sorulacaklar listesine eklendi (gönderilen PDF'lerde yok, ayrıca sorulacak).
- [ ] Zaman: Ocak sonu gönderim hedefi kayabilir → 2026 "ek doğrulama" olarak
      hazırsa eklenir, değilse ikinci sürüm.

## İkinci makale fikri (kullanıcı, 2026-12-25)
Kullanıcı: ikinci makale = 2026 verisi + "belki dergileri bu sefer Türk(ler)ine
göre de bakarız". (Danışman kararı hâlâ bekliyor: ek mi ikinci makale mi.)
- [ ] Netleşecek: "Türklerine göre" ne? (a) yazarın Türk/Türkiye kurumlu olması,
      (b) derginin Türkiye kaynaklı/Türkçe yayın yapması, (c) başka.
- [ ] Veride böyle bir alan var mı bakılmadı (yazar kurumu/ülkesi OAI'de
      bulunmayabilir; bulunmuyorsa ölçüt kuralla türetilir ve doğrulanır).
- [ ] Yeni bir ayrım = yeni analiz: sonuçlara bakmadan ön kayıt, eşikler ve
      kimin seçimi olduğu yazılacak (CLAUDE.md kural 1).
- [ ] Bu ayrım ana makalede YOK ve eklenmeyecek (kapsam 16 Aralık'ta donduruldu).

## KARAR (kullanıcı, 2026-12-25, daha sonraki): 2026 = İKİNCİ MAKALE
Önceki "ek doğrulama" kararının yerine: 2026 verisi ayrı bir ikinci makalede;
"belki dergileri bu sefer türlerine göre de bakarız" (alan/tür analizi).
Danışmana soru artık "ikinci makale için uygun mu?".
- Ana makale 2026'yı beklemez; Giriş/Sınırlılıklar'a "2026 ve alan farkları ayrı
  çalışmada" cümlesi.
- [ ] Dergi türü/alan bilgisi ŞU AN YOK (yalnız dergi kodu, cilt, sayı, tarih).
      Seçenekler: (1) DergiPark dergi sayfası konu etiketi (kullanıcı bakacak),
      (2) dergi adından kural, (3) 710 panel dergisini elle sınıflama
      (doğruluk oranı hesaplanır), (4) TR Dizin/ULAKBİM alan listesi.
      Yöntem seçimi sonuçlardan ÖNCE, ön kayıtla; Ocak çekiminde dergi
      sayfasından alan bilgisi alınabilir mi, ona göre.
- [ ] Yazım–yayın gecikmesi ve alan benimseme hipotezi (yukarıda) bu makalenin
      ana sorusu olabilir.
- [ ] İkinci ön kayıt (işaretçi listesi, taban 2024, plasebo, alan kategorileri).

### Durum (2026-12-25 gece): Bölüm 3.3 + Tablo 2 yazıldı
- [ ] 3.3'teki "Korece'den küçük ve daha geç" ifadesi: Lee (2026) sayılarıyla
      Bölüm 4'te doğrulanacak (ön kayıtlı cümle aynen kullanıldı)
- [ ] Ek 3: yazar etiketleriyle C, plasebo ve kısa panel değerleri (şimdilik
      yalnız A tüm veri: +3,6/+1,1, plasebo +0,2 günlükten)
- [ ] Tablo 2 gövde sayısı sütunu C için "en büyük Δ eşiğindeki" gövde sayısı
      (25 ve 41); kısa panel gövde sayıları ayrıca verilmedi
