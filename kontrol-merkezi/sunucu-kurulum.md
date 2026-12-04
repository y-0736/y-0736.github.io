# Debian ev sunucusu — hafif kurulum rehberi

Bu rehber eski Pentium E5400 / düşük RAM sistem için temkinli başlangıçtır. Önce SSH ve temel güvenlik; sonra ihtiyaca göre servis. Docker, masaüstü ortamı ve ağır paneller varsayılan olarak kurulmaz.

## 1. Ön kontrol ve güncelleme

Önemli dosyalarının yedeğini aldıktan sonra:

```bash
sudo apt update
sudo apt full-upgrade
sudo apt install openssh-server sudo curl ca-certificates ufw
```

## 2. SSH güvenliği

Önce yerel ağdan SSH erişimini test et. Anahtar tabanlı oturum açmayı kurup yeni oturumda doğrulamadan parola girişini kapatma. SSH portunu internete doğrudan açma; uzaktan erişim gerekiyorsa VPN (ör. WireGuard/Tailscale) tercih et.

```bash
sudo systemctl enable --now ssh
sudo systemctl status ssh
```

UFW kullanacaksan önce SSH portunun LAN erişimine izin ver, sonra etkinleştir. Uzak oturumdayken yanlış firewall kuralı erişimini kesebilir.

## 3. Durum raporu

Bu klasördeki betik salt-okunurdur:

```bash
chmod +x sunucu-durum.sh
./sunucu-durum.sh
```

Paket kurmaz, dosya değiştirmez, servis başlatmaz/durdurmaz.

## 4. Disk düzeni

120 GB SSD sistem ve uygulamalar; HDD arşiv/yedek için kullanılabilir. HDD'yi biçimlendirmeden önce içeriğini ve UUID değerini kontrol et:

```bash
lsblk -f
sudo blkid
```

Kalıcı bağlama için UUID ile /etc/fstab düzenlemeden önce mevcut dosyanın yedeğini al. Yanlış fstab satırı açılışı etkileyebilir.

## 5. İsteğe bağlı servisler

- Nginx: statik web sunumu için hafif.
- Samba: yalnızca LAN içinde dosya paylaşımı.
- MariaDB: gerçekten veritabanı ihtiyacı oluşursa.
- Cockpit: web tabanlı yönetim; düşük RAM sistemde kaynak tüketimini gözlemlemeden kurma.

Bir seferde tek servis kur, çalıştığını doğrula, sonra diğerine geç.

## 6. Yedekleme

Aynı makinedeki ikinci disk tek başına yedek değildir. Önemli verilerin en az bir kopyasını başka fiziksel diskte veya güvenilir uzak depoda tut. Geri yüklemeyi ara sıra test et.

## Güvenlik sınırları

- SSH parolası, API anahtarı veya özel anahtarı GitHub'a koyma.
- Bu statik GitHub Pages paneli sunucuna bağlanmaz ve uzaktan komut çalıştırmaz.
- Yönetim panelini internete kimlik doğrulamasız açma.
- Komutları anlamadan root olarak çalıştırma.
