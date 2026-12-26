# Makale iskeleti — TASLAK (Claude, 2026-12-04)

**Başlık:** Kelimeleri Ayarlama Enstitüsü: DergiPark Özetlerinde Büyük Dil
Modeli İzleri *(makale.md: bulgu gücüne göre yeniden bakılacak)*

Her bölümde 2–3 madde; `[ ]` = yazılmadı, `[~]` = notlarda var, yazıya
dökülecek. Rakamlar ortak etiket listesi bitince güncellenecek.

## Özet (TR / EN)
- [ ] Sorun, veri, yöntem, ana sayı (alt sınır A), plasebo, deney — 200 kelime

## 1. Giriş
- [ ] LLM'lerin akademik yazımda yaygınlaşması; İngilizce literatürde ölçüm (Kobak vd. 2025)
- [ ] Türkçe için dağılım düzeyinde ölçüm yok; dedektör çalışmaları farklı (Er & Çoğalmış 2024 vb.)
- [ ] Katkı cümlesi — Lee (2026) Korece için biçimbilimli aşırı kelime, iki dilli kıyas, dergi paneli, plasebo, 16 koşullu pozitif kontrol yapmış. Bizim farkımız: Türkçe ve DergiPark'a özgü veri sorunları (yıl, dil, birleşik kelime), **gerçek ön kayıt** (Lee: işaretçiler önceki geçişte sabitlendi, "ön kayıttan zayıf"), elle iki işaretleyicili üslup/içerik ayrımı (Lee: sözcük türüyle), yıl ayrımlı seçim–ölçüm (Lee: dergi ayrımlı), Türkçe–Korece karşılaştırma

## 2. Veri
- [~] DergiPark OAI-PMH, ayrıştırma, dil temizliği, birleşik kelime onarımı (yontem §1–5)
- [~] Yıl tanımı ve elle doğrulama; arşiv kuralı (§3)
- [ ] Tablo 1: yıllara göre özet sayısı (TR, EN), panel dergi sayıları

## 3. Yöntem
- [~] Aşırı kelime (Kobak vd. birebir), karşı-olgusal T−2 (§6)
- [~] Gövde düzeyi (Zemberek), gerekçe (§6.1)
- [~] Ü/İ işaretleme: kılavuz, iki işaretleyici, kappa, ortak karar, Kobak kontrol seti (§6.3–6.4)
- [~] Alt sınır A/C, plasebo kuralı — ön kayıt tarihleriyle (§6.2, 6.2.1)
- [ ] Tanımlama varsayımları A1–A3 ve "koşullu alt sınır" ifadesi (Lee 2026 §4.7; yontem §6.2.3)
- [~] Deney (§9, 9.1); koşulların Lee (2026) pozitif kontrolüyle eşlenmesi
- [ ] Karar dökümü → Ek (`karar_dokumu.md`)

## 4. Bulgular
- [~] 4.1 Yıllara göre aşırı kelime (Şekil 1: TR gövde, tüm veri + kısa panel)
- [ ] 4.2 Ü/İ dağılımı; örnek üslup gövdeleri
- [ ] 4.3 Alt sınır (Tablo 2, aşağıda)
- [ ] 4.4 İngilizce özetler (H-İng)
- [ ] 4.5 Deney: modellerin eklediği gövdeler ↔ DergiPark artışı
- [ ] 4.6 Ön kayıtlı aday listeler

**Tablo 2 (boş hali): Alt sınır, %**

| | Tüm veri | Kısa panel | Plasebo en büyük (tüm / kısa) | Geçiyor mu? |
|---|---|---|---|---|
| A 2024→2025 | | | | |
| A 2025→2024 | | | | |
| C 2024 (Kobak) | | | | |
| C 2025 (Kobak) | | | | |
| Sağlamlık: kullanıcı / hoca / ortak etiketler | | | | |

## 5. Tartışma
- [ ] Kobak vd. (%13,5) ile doğrudan kıyas YOK — farklı tanım; neden
- [ ] 2019 klinik kelimeler: içerik değişimi örneği
- [ ] İngilizce vs Türkçe; Lee (2026), Koo vd. (2026) ile karşılaştırma (Lee: Korece 2023'te hareket yok, 2024 ılımlı, 2025'te iki katı; İngilizce özetlerde artış 2023'te — §5.12 okunacak)
- [ ] Senaryo hesabı π = (P−Q)/(s−Q) ve tavan sorunu (yontem §6.2.3)
- [ ] Bağlam (yalnızca bağlam): TÜBİTAK yayın sayısı, doçentlik kuralları — neden-sonuç yok

## 6. Sınırlılıklar
- [~] yontem §10 (1–8); A2 varsayımı (model üslubunu taklit eden insan ayırt edilemez; Lee 2026); yıl doğrulaması; kappa 0,35 ve koşul farkı; tek/iki model; 2026 modelleri ≠ 2023–2024

## 7. Sonuç
- [ ] 3–4 cümle

## Kaynaklar (durum)
Ayrıntı ve okuma notları: `literatur.md` (diğer oturumda tartışılıyor).

| Kaynak | Kullanıldığı yer | Durum |
|---|---|---|
| Kobak vd. (2025), *Science Advances* | Yöntem, Tartışma | Kod ve tam metin okundu (2026-12-04) |
| Lee (2026), arXiv:2609.07447 | Giriş (katkı), Yöntem (A1–A3, ≥3 harf), Deney, Tartışma | §3–§5.2 okundu (2026-12-07); devamı bekleniyor |
| Koo, Kim, Kim (2026) | Tartışma | BULUNAMADI (2026-12-26): kullanılmayacak |
| Liang vd. (2024); Gray (2024); Geng & Trotta (2024) | Giriş | Okunmadı |
| Tübingen PMC tam metin çalışması | Tartışma | Asıl kaynak bulunmadı |
| Er & Çoğalmış (2024); İZÜ tezi; MDPI *Appl. Sci.* 15(10):5541 | Giriş (dedektör) | Künye var, okunmadı |
| Zemberek (Akın & Akın 2007) | Yöntem | Künye eklenecek |
| Cohen (1960) kappa; Wilson (1927) aralığı | Yöntem | Künye eklenecek |
| TÜBİTAK yayın sayısı; 7100 s. Kanun; YÖK 07.03.2019 | Tartışma (bağlam) | Künye `literatur.md`'de |
| arXiv:2602.03864 (inşaat/çevre müh.) | Giriş | Okunmadı |
