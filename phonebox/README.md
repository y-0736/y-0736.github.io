# PhoneDeck · Yiğit OS

PhoneDeck, [PhoneBox](https://github.com/ersinkoc/phonebox) projesinin telefon-ikinci-ekran fikrinden ilham alan, bu depoya özel hafif bir web panelidir. Kaynak projeden kod kopyalamaz; aynı temel kullanım senaryosunu daha küçük ve geliştirilebilir bir yapıyla uygular.

## Özellikler

- Telefon ve masaüstünde çalışan responsive panel.
- CPU, RAM, disk, ağ arayüzü ve çalışma süresi göstergeleri.
- Yerel Python ajanı üzerinden gerçek sistem verisi.
- Altı haneli eşleştirme kodu ve cihaz token'ı.
- Widget'ları gösterme/gizleme, sayfa filtreleri ve yerel düzen kaydı.
- Cihazda saklanan hızlı notlar.
- PWA manifesti ve çevrimdışı arayüz önbelleği.
- Ajan çalışmıyorsa arayüzü tanımak için örnek veriler.

## Hızlı kurulum (Debian / Ubuntu)

Bilgisayarda Python 3.10+ bulunmalı. Terminali phonebox/agent klasöründe aç:

~~~bash
cd phonebox/agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python server.py
~~~

Ajan terminalde yerel IP adresini ve tek kullanımlık eşleştirme kodunu gösterir. Telefon ve bilgisayar aynı Wi-Fi ağına bağlıyken telefondaki tarayıcıdan terminalde yazan adresi aç. Örneğin:

~~~text
http://192.168.1.25:8765/
~~~

Arayüzde **Bilgisayara bağlan** düğmesine basıp aynı adresi ve terminaldeki altı haneli kodu gir. Eşleştirme tamamlanınca CPU/RAM/disk/ağ verileri yaklaşık dört saniyede bir yenilenir. İstersen tarayıcı menüsünden ana ekrana ekleyebilirsin.

> Python'da psutil kurulamazsa Linux'ta CPU, bellek, disk, ağ ve uptime verileri için yerleşik /proc ve standart kütüphaneler kullanılır. psutil kuruluysa ajan desteklenen işletim sistemlerinde daha geniş disk/ağ bilgisi alabilir.

## Güvenlik sınırları

- Ajan yalnızca sistem istatistiklerini okur; uzaktan komut çalıştırma, dosya okuma/yazma veya uygulama başlatma uç noktası sunmaz.
- Eşleştirme kodu ve token yereldir. Token tarayıcıda saklanır.
- Bu ilk sürüm yerel HTTP kullanır; aynı güvenilir Wi-Fi ağı dışında kullanma.
- Modem/yönlendiricide 8765 portunu internete yönlendirme. Genel internete veya güvenilmeyen ağlara açma.
- Bu sürümde şifreli HTTPS/Tailscale bağlantısı, QR eşleştirme, Android APK'sı, çoklu cihaz yönetimi, ses/medya kontrolü ve AI oturum entegrasyonları yoktur.

## GitHub Pages ve canlı bağlantı

GitHub Pages üzerindeki sayfa örnek verilerle arayüz önizlemesi içindir. Gerçek bilgisayar verileri için PhoneDeck ajanını bilgisayarda çalıştırıp sayfayı **ajanın gösterdiği yerel IP adresinden** açmalısın. Böylece arayüz ve API aynı kaynaktan sunulur; tarayıcı CORS ve HTTPS/HTTP karışıklığı yaşamaz.

## Dizin

- index.html — panel arayüzü, widget'lar, eşleştirme ve yerel ayarlar.
- agent/server.py — salt-okunur yerel sistem ajanı.
- agent/requirements.txt — isteğe bağlı psutil bağımlılığı.
- manifest.webmanifest, sw.js — PWA ve çevrimdışı arayüz.

## Geliştirme notu

Bu, PhoneBox'ın tüm özelliklerinin birebir portu değildir. Amaç, aynı telefon-ikinci-ekran yaklaşımını Yiğit OS içine entegre edilebilir bir temel olarak başlatmak ve güvenli, test edilebilir parçalarla genişletmektir.
