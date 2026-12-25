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
