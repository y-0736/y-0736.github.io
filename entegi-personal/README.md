# PazarPilot — Kişisel Ticaret Paneli

Entegi'deki çok kanallı operasyon fikrinden esinlenen, özgün arayüz ve kodla geliştirilmiş ücretsiz kişisel panel.

## Özellikler
- Ürün kataloğu: SKU, maliyet, fiyat, stok ve kanal
- Sipariş kaydı, tahmini kâr ve stok azaltma
- Komisyon/kargo/vergi varsayımlarıyla fiyat ve kâr hesaplama
- CSV içe/dışa aktarım ve JSON yedekleme
- Ürün kartlarında barkod, marka, açıklama, HTTPS görsel URL'leri ve pazaryerine özel kategori/özellik alanları
- Trendyol Product V2 JSON dışa aktarımı
- Hepsiburada ürün alanları için eşleştirme CSV'si
- Etsy taslak ilan alanları için API JSON çalışma dosyası
- Mobil uyumlu PWA; veriler tarayıcıda yerel saklanır

## Pazaryeri dışa aktarımları
- **Trendyol:** Product V2 `items` yapısında JSON üretir. Barkod, başlık, model kodu, marka/kategori ID, stok, açıklama, fiyat, KDV, görseller ve kategori attribute JSON'u ister. Trendyol kategori/marka/attribute ID'leri satıcı hesabından ve güncel katalog servislerinden alınmalıdır.
- **Hepsiburada:** Ürün temel alanlarını CSV'ye aktarır. Bu dosya Hepsiburada'nın nihai feed şeması olarak garanti edilmez; satıcı hesabının kategori ve zorunlu özellik eşleştirmesine göre uyarlanmalıdır.
- **Etsy:** Fiziksel ilan için gerekli alanları taslak JSON'a çıkarır. Etsy API, ilan oluştururken OAuth ve API anahtarı ister; görsellerin ayrıca Etsy'ye yüklenip image ID'lerinin alınması gerekir. Üretilen JSON doğrudan API isteği değildir.

## Canlı entegrasyon sınırı
Bu sürüm doğrudan pazaryeri hesabına bağlanıp ürün yayınlamaz; sipariş çekmez ve canlı stok/fiyat senkronizasyonu yapmaz. Bunun için resmi API erişimi, OAuth/kimlik doğrulama, mağaza izinleri ve güvenli backend gerekir. API anahtarlarını GitHub'a veya tarayıcı tarafındaki koda koymayın.

## Yayın ve veri
GitHub Pages üzerinde `/entegi-personal/` yolundan açılır. Veriler tarayıcı `localStorage` alanında tutulur; tarayıcı verilerini temizlemeden önce JSON yedeği alın.


## Mağaza açılmadan önce fiyat simülasyonu

PazarPilot'un fiyat laboratuvarında ürün alış maliyeti, kargo, paketleme ve diğer sabit giderleri girerek Trendyol, Hepsiburada ve Etsy için ayrı satış fiyatı tahmini alınabilir. Her kanalın komisyon ve ek sabit kesinti varsayımları kullanıcı tarafından değiştirilebilir; hedef net kâr marjı üzerinden önerilen fiyat, tahmini toplam gider ve birim net kâr karşılaştırılır.

**Önemli:** İlk açılış değerleri yalnızca örnek simülasyon girdileridir; pazaryerlerinin resmî/güncel komisyon tarifesi değildir. Gerçek kategori, satıcı sözleşmesi, kampanya, kargo, ödeme, iade ve vergi koşullarıyla güncellenmelidir. Simülasyon doğrudan pazaryerinde fiyat yayınlamaz.
