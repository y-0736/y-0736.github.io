# PazarPilot — Kişisel Ticaret Paneli

Entegi gibi pazaryeri operasyonlarını tek yerde toplama fikrinden esinlenen, ancak kendi arayüzü ve koduyla geliştirilmiş ücretsiz/kişisel bir araçtır.

## Özellikler
- Ürün kataloğu: SKU, kategori, maliyet, satış fiyatı, stok ve kanal
- Sipariş kaydı: adet, satış, kesinti, durum ve tahmini sipariş kârı
- Stokların siparişle otomatik azaltılması ve düşük stok uyarıları
- Komisyon, kargo, paketleme, reklam ve vergi varsayımlarıyla birim kâr hesabı
- Hedef kâr marjı ve hedef tutara göre fiyat hesaplama
- CSV ürün içe/dışa aktarımı; JSON tam yedekleme/geri yükleme
- Mobil uyumlu PWA kabuğu
- Hesap, abonelik veya sunucu gerektirmeyen yerel saklama

## Yayın
GitHub Pages üzerinde `/entegi-personal/` yolundan açılır.

## Önemli entegrasyon sınırı
Bu proje şu an gerçek pazaryeri API entegrasyonu değildir. Trendyol/Hepsiburada vb. canlı ürün-sipariş-stok senkronizasyonu, kargo etiketi ve e-fatura işlemleri için platformların API erişimi, kimlik doğrulama ve güvenli bir backend gerekir. API anahtarlarını GitHub'a veya tarayıcı koduna koymayın. Mevcut sürüm manuel CSV/JSON veri akışıyla çalışan kişisel operasyon panelidir.

## Veri
Veriler bu tarayıcı profilinin `localStorage` alanında tutulur. Tarayıcı verilerini temizlemeden önce JSON yedeği alın. Bu sürüm tek kişisel kullanıcı içindir.
