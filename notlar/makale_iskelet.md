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
- [ ] Katkı cümlesi — **Lee (2026) okunduktan sonra** (Korece: biçimbilim, iki dilli, alt sınır zaten yapılmış)

## 2. Veri
- [~] DergiPark OAI-PMH, ayrıştırma, dil temizliği, birleşik kelime onarımı (yontem §1–5)
- [~] Yıl tanımı ve elle doğrulama; arşiv kuralı (§3)
- [ ] Tablo 1: yıllara göre özet sayısı (TR, EN), panel dergi sayıları

## 3. Yöntem
- [~] Aşırı kelime (Kobak vd. birebir), karşı-olgusal T−2 (§6)
- [~] Gövde düzeyi (Zemberek), gerekçe (§6.1)
- [~] Ü/İ işaretleme: kılavuz, iki işaretleyici, kappa, ortak karar, Kobak kontrol seti (§6.3–6.4)
- [~] Alt sınır A/C, plasebo kuralı — ön kayıt tarihleriyle (§6.2, 6.2.1)
- [~] Deney (§9, 9.1)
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
- [ ] İngilizce vs Türkçe; Lee (2026), Koo vd. (2026) ile karşılaştırma
- [ ] Bağlam (yalnızca bağlam): TÜBİTAK yayın sayısı, doçentlik kuralları — neden-sonuç yok

## 6. Sınırlılıklar
- [~] yontem §10 (1–8); yıl doğrulaması; kappa 0,35 ve koşul farkı; tek/iki model; 2026 modelleri ≠ 2023–2024

## 7. Sonuç
- [ ] 3–4 cümle

## Kaynaklar (durum)
Ayrıntı ve okuma notları: `literatur.md` (diğer oturumda tartışılıyor).

| Kaynak | Kullanıldığı yer | Durum |
|---|---|---|
| Kobak vd. (2025), *Science Advances* | Yöntem, Tartışma | Kod okundu; makale metni okunmalı |
| Lee (2026), arXiv:2609.07447 | Giriş (katkı), Tartışma | **Okunmadı — öncelik 1** |
| Koo, Kim, Kim (2026) | Tartışma | Okunmadı |
| Liang vd. (2024); Gray (2024); Geng & Trotta (2024) | Giriş | Okunmadı |
| Tübingen PMC tam metin çalışması | Tartışma | Asıl kaynak bulunmadı |
| Er & Çoğalmış (2024); İZÜ tezi; MDPI *Appl. Sci.* 15(10):5541 | Giriş (dedektör) | Künye var, okunmadı |
| Zemberek (Akın & Akın 2007) | Yöntem | Künye eklenecek |
| Cohen (1960) kappa; Wilson (1927) aralığı | Yöntem | Künye eklenecek |
| TÜBİTAK yayın sayısı; 7100 s. Kanun; YÖK 07.03.2019 | Tartışma (bağlam) | Künye `literatur.md`'de |
| arXiv:2602.03864 (inşaat/çevre müh.) | Giriş | Okunmadı |
