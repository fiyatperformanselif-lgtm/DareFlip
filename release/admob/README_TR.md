# DareFlip app-ads.txt yüklemesi

3 Aralık 2026 AdMob ekranında mağaza bilgilerinin güncellendiği, fakat app-ads.txt doğrulamasının tamamlanmadığı görülüyor. Google'ın ekranda istediği kayıt `app-ads.txt` dosyasındaki satırla aynı. Kullanıcı `https://dareflip.izargames.com/app-ads.txt` adresinin **404** verdiğini bildirdi.

1. Plesk'te **dareflip.izargames.com** için **Dosyalar / Dosya Yöneticisi** bölümünü açın ve bu sitenin yapılandırılmış **web köküne / document root** gidin. Bu dizin çoğunlukla `httpdocs` olarak görünür; gerçek subdomain web kökü esas alınmalı.
2. Paketteki `app-ads.txt` dosyasını bu köke yükleyin. Hedef adres **https://dareflip.izargames.com/app-ads.txt** olmalı. Gizlilik sayfasının bulunduğu `/dareflip/` alt klasörüne koymak bu kök adresini sağlamaz. Dosya adı `app-ads.txt`, düz metin/UTF-8 ve genel okunabilir izin `0644` olmalı.
3. Sunucuda aynı dosya zaten varsa diğer uygulamaların/yayıncıların kayıtlarını koruyun; bu satırı eksikse ekleyin. Bu tek kayıtlı dosyayla mevcut çok kayıtlı dosyayı ezmeyin.
4. Hedef adresi tarayıcıdan açın. 404/HTML hata sayfası yerine aşağıdaki düz metni görmelisiniz:

```text
google.com, pub-2587621108337963, DIRECT, f08c47fec0942fa0
```

5. AdMob'daki **Güncellemeleri kontrol edin** düğmesine basın. Tarama/önbellek nedeniyle sonuç anında değişmeyebilir; panelin sonraki durumunu esas alın. Dosyanın okunması, AdMob uygulama incelemesinin ayrıca onaylandığını veya uygulamanın izin akışının tamamlandığını tek başına göstermez.

Bu adres kaynakta yapılandırılan geliştirici sitesiyle uyumludur. App Store'daki gerçek **Geliştirici Web Sitesi** veya AdMob'un taradığı adres farklı bir alan adına işaret ediyorsa dosya o alanın web kökünde de doğru sunulmalı; panelin gerçek tarama adresi esas alınır.

Bu dosya için yeni iOS build'i gerekmez. Yerel dosya Google'ın ekrandaki yayıncı numarasıyla ve Codemagic mağaza profilindeki numarayla karşılaştırıldı. Dosya sunucuya ajan tarafından yüklenmedi; yayınlanmış olduğu iddia edilmez. Bağımsız HTTPS kontrolleri bu ortamın proxy'sinde 403 ile engellendi; sunucu 404 bilgisi kullanıcının tarayıcı bildirimidir. Hosting şifresi veya API anahtarı paylaşılması gerekmez.
