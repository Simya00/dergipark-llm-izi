# Gelecek için fikirler (karar değil; yalnızca not)

Her fikir tarihli. Ekleme yapılabilir, eski kayıtlar değiştirilmez.

## 2026-12-26 (kullanıcı fikri): makale okuma için yerel bot
**Fikir:** Yerel bir dil modeli (kullanıcının bilgisayarında) kurup makaleleri ona
inceletmek ve makale içeriklerini ayırtmak (ör. yöntem, veri, bulgu, sınırlılık
bölümlerini ayırma; okuma kartı taslağı çıkarma).

**Claude'un notları (öneri, karar kullanıcıda):**
- Projede yerel model zaten kullanıldı: Ollama üzerinden `gemma4:latest` ve
  `llama3.1:latest` (iki dilli alan bölme pilotu, yontem.md §4.4). Orada gemma4
  llama3.1'den belirgin iyi çıktı (harf kontrolünden geçme 43/52 vs 20/52), yani
  model seçimi sonucu çok etkiler.
- Riskler: küçük yerel modeller sayı ve künyeyi uydurabilir ya da karıştırabilir;
  bu projede sayılar makalede doğruluğu kritik. Bu yüzden bot çıktısı yalnızca
  TASLAK olmalı; her sayı ve alıntı kullanıcı tarafından özgün metinle
  doğrulanmalı (CLAUDE.md kural 3: doğrulama kullanıcıya dayanır).
- Güvenli kullanım biçimi: botun cümleyi nereden aldığını gösterdiği ("alıntı +
  sayfa/paragraf") çıktı; alıntı özgün metinde birebir aranarak kontrol edilir
  (mekanik kontrol, model değil).
- Bölüm ayırma (yöntem/bulgu/sınırlılık) düşük riskli; sayı ve iddia çıkarma
  yüksek riskli. İlk denemeyi bölüm ayırmayla yap.
- Telif/erişim: yalnızca kullanıcının erişebildiği ve paylaşmasının sakıncası
  olmayan metinler; dergi PDF'leri için kullanım şartlarına bakılmalı.
- Doğrulama önerisi (yapılırsa, sonuçlardan önce yazılır): okunmuş 3–4 makale
  (Kobak, Lee, Geng & Trotta, Liang) için botun çıkardığı kartı bizim elle
  yazdığımız kartla karşılaştır; eksik/yanlış sayısını raporla. Bu, botun
  güvenilirliğini ölçer.
- Zamanlama: şu an makale yazımı öncelikli; bu fikir makalenin bir parçası değil,
  çalışma aracı. Ocak çekimi ve ikinci makale döneminde değerlendirilebilir.
