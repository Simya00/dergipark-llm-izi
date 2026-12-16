# Karar dökümü (2026-12-04 çıkarıldı; makale eki taslağı)

Amaç: Her yöntem kararının **sonuç görülmeden önce mi sonra mı** verildiğini
tek tabloda göstermek. Kaynak: `yontem.md` (§) ve `gunluk_ilerleme.md`.
Claude notlardan çıkardı; "?" işaretli satırlar notlardan kesin
anlaşılamadı, kullanıcı kontrol edecek.

Sütunlar: **Ö** = ilgili sonuç görülmeden önce · **S** = sonra · **K** = karışık
(bir kısmı görülmüştü) · **B** = onay bekliyor.
"Ana sonuç" = Türkçe gövde alt sınırı (A) ve yıllara göre aşırı kelime.

| # | Tarih | Karar | Kim | Ö/S | Ana sonucu etkiler mi? | § |
|---|---|---|---|---|---|---|
| 1 | 10-24 | Ön kayıtlı aday listeler (TR, EN) | kullanıcı | Ö | Liste sonucu (ayrı test) | 8 |
| 2 | 11-01 | İki dilli alanlar analiz dışı | kullanıcı | Ö (veri temizliği) | Dolaylı (örneklem) | 4.4 |
| 3 | 11-05 | Birleşik kelime v2 kuralları, onaylı bölme listesi | kullanıcı | Ö | Dolaylı (sayım) | 5 |
| 4 | 11-10 | Veri dondurma | kullanıcı | Ö | Hayır (koruma) | 5.1 |
| 5 | 11-11 | Kobak vd. ile birebir uyum (250–4000 karakter, yumuşatma, aşırılık kuralı) | kullanıcı | K — ilk keşif sonuçları görülmüştü; gerekçe yöntem uyumu | Evet | 6 |
| 6 | 11-11 | Her sonuç iki biçimde (Kobak + ≥30 özet) | kullanıcı | K | Hayır (ek sütun) | 6 |
| 7 | 11-12 | Türkçe ana analiz gövde düzeyinde | kullanıcı | S (kelime düzeyi sonuçları görülmüştü); gerekçe dilbilimsel | Evet | 6.1 |
| 8 | 11-12 | Dergi paneli ≥12 makale/yıl (kısa, uzun) | kullanıcı | K — tüm veri sonuçları görülmüştü, panel sonuçları görülmemişti; dış gerekçe (TR Dizin) | Sağlamlık | 7 |
| 9 | 11-22 | Alt sınır: A çapraz seçim (ana), C Kobak birebir; Δ = p − q; X = %10; tüm veri ana, kısa panel sağlamlık | kullanıcı (X Claude önerisi) | Ö — işaretleme ve alt sınır hesabı başlamamıştı | Evet | 6.2 |
| 10 | 11-22 | H-İng hipotezi | kullanıcı | Ö — İngilizce sonuçlar görülmeden | İngilizce bulgu | 6.2 |
| 11 | 11-26 | Kullanıcının Ü/İ/B etiketleri (önce kör, sonra gözden geçirme: 7 değişiklik, 6 doldurma) | kullanıcı | K — gözden geçirme Ü oranı tablosundan sonra? | Evet (işaretçi listesi) | 6.4 |
| 12 | 11-26 | de / da / en etiketleri | kullanıcı | S — ertelendi, karar bekliyor | Evet (sık gövdeler) | günlük 11-26 |
| 13 | 11-28 | Plasebo kuralı (en büyük plasebo değerini geçmeli) | kullanıcı | K — ana A/C sonuçları görülmüştü, plasebo hesaplanmamıştı | Yorum kuralı | 6.2.1 |
| 14 | 11-28 | Kobak kontrol seti eşikleri (içerik→Ü ≤ %30, kappa ≥ 0,6) | kullanıcı | Ö — işaretleme öncesi | Kılavuz geçerliliği | 6.3 |
| 15 | 11-27/28 | Yıl = çevrim içi yayın yılı; arşiv kuralı sınırlılık | Claude önerisi | B — doğrulama sonuçları görülmüştü | Dolaylı | 3.4 |
| 16 | 12-01 | Kontrol setinde sözlük serbest | kullanıcı | Ö — işaretleme öncesi | Hayır | 6.3 |
| 17 | 12-01 | "Hoca ana ölçü" (kontrol seti) | Claude önerisi | B — öneri sonuçtan önce yazıldı, onay sonrasına kaldı | Kılavuz yorumu | 6.3 |
| 18 | 12-02 | İngilizce için dil içi okuma kuralı (2018–2022 ortalamasına oran) | Claude önerisi | S — onaydan önce sonuçlar görüldü | İngilizce bulgu | günlük 12-02 |
| 19 | 12-02 | Türkçe uyum: yeniden işaretleme yok, hocayla ortak karar; ana kappa Ü/İ, ilk kör dosya | kullanıcı (varsayılanlar Claude) | K — iki tarafın toplam etiket sayıları ve kontrol seti sonucu görülmüştü | Evet (son işaretçi listesi) | 6.4 |
| 20 | 11-28 → 12-03 | Deney: K1/K2/K3 koşulları; Claude Sonnet 5.5, Batch, ayar yok; önce yalnız K1 | kullanıcı | Ö — deney sonuçlarından önce | Deney | 9 |
| 21 | 12-04 | Deney sayım kuralı (eklenen ≥ 10 ve ≥ 3 × çıkarılan) | Claude önerisi | B — sayımdan önce; 3 deneme çıktısı görülmüştü | Deney | 9.1 |
| 22 | 12-14 | Deney elle kalite kontrolü: K1+K2 20 (4 cevap), K3 20; S1 E/K/H, S2 ekleme, S3 çıkarma; kör A–D | kullanıcı (taslak Claude) | Ö — hiçbir cevap okunmadan | Deney | 9.1 |
| 23 | 12-14 | Deney sayım kuralları: McNemar + BH, EKLENEN ≥ 10; 10/3 sağlamlık; K1↔K2 doğrudan; DergiPark tabanı (Ü şartsız) + ters yön; K3 ↔ K2 (21'in yerine) | kullanıcı | Ö — sayımdan önce; yalnızca otomatik kontrolün örnek no/sorun türü listesi görülmüştü | Deney | 9.1 |
| 24 | 12-14 | Ü listesi: hocanın kör etiketleri esas; kullanıcının etiketleri yalnızca ekte | kullanıcı | K — kullanıcı etiketleriyle A (+3,6/+1,1), kappa ve kontrol seti görülmüştü; hoca etiketleriyle sonuç hesaplanmadan; "hoca ana ölçü" önerisi 12-01'de sonuçlardan önce yazılmıştı | Evet (A ve tüm Ü'ye bağlı sonuçlar) | 6.4 |
| 25 | 12-16 | Sayım uygulama ayrıntıları: tam McNemar tek yönlü, BH q = 0,05, BH ailesi b+c ≥ 10, K1↔K2 iki yönlü + ayrı BH, permütasyon p = (k+1)/(1000+1), K3 Wilcoxon; hocanın B/D etiketleri Ü sayılmaz; rakam→yazı notu; tanınmayan kelime raporu | kullanıcı (taslak Claude) | Ö — sayımdan önce; elle kontrol bitmişti, kelime sayımı yapılmamıştı | Deney | 9.1 |

## Özet (Claude değerlendirmesi)

- Ana sonucun **seçim kuralları** (#9) işaretleme ve hesaplamadan önce
  yazıldı; bu en güçlü kısım.
- Sonradan ya da karışık verilen kararlar ana sonucu en çok **etiketler**
  üzerinden etkiliyor (#11, #12, #19). Önerilen önlem: alt sınırı üç etiket
  setiyle (kullanıcı / hoca / ortak) hesaplayıp hepsini raporlamak.
- #5 ve #7 sonuçtan sonra ama yöntem gerekçesiyle verildi; makalede
  gerekçeleriyle birlikte yazılmalı.
