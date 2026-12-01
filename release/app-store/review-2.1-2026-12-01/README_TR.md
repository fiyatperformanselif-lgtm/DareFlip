# Guideline 2.1 için yeniden inceleme hazırlığı — 1 Aralık 2026

**Güncel durum: video incelendi; metinler iOS 18.7.8 bilgisiyle tamamlandı.** Kullanıcı yeni güncelleme sunulduğunu da doğruladı; bu nedenle Apple'ın güncel OS koşulu karşılanmış sayılmadı. Mevcut videoyla yanıt için [video sonrası gönderim adımlarını](SUBMIT_WITH_VIDEO_TR.md) izleyin; Notes için `review-notes-with-video.txt`, kısa yanıt için `reply-after-attachment.txt` kullanın. [Görülen akış ve sınırlar](VIDEO_REVIEW_TR.md) ayrı kaydedildi. Eski `*-template.txt` dosyaları ilk bağlantılı-video taslaklarıdır; köşeli parantezleri olan tarihsel şablonları yeni ekli-video akışında kopyalamayın. Paket Apple hesabını düzenlemez veya mesaj göndermez.

Apple'ın görüntüsünde gönderilen öğe **iOS App 1.0**, binary **0.1.0 (4)** ve durum **Rejected / 2.1.0 Performance: App Completeness**. Mesajın başlığı **Guideline 2.1 - Information Needed - New App Submission**. Apple, gerçek cihaz videosu ve altı maddelik açıklama istiyor; bu mesajda belirli bir çökme/hata tarif edilmemiş. Sırf mağaza başlığı 1.0, binary 0.1.0 diye yeni build almak veya sürüm değiştirmek için bu görüntü bir gerekçe oluşturmuyor.

## Cihaz ve kayıt hazırlığı

- Kullanıcı önce **18.7.8**, ardından güncelleme sorusuna **27.2.1** yazdı. İkinci değerin kurulu sürüm mü, sunulan güncelleme mi olduğu ve cihaz modeli henüz doğrulanmadı. **Ayarlar → Genel → Hakkında** bölümündeki gerçek model/sürümü kaydedin; **Yazılım Güncelleme** bölümünde sunulan güncellemeyi kontrol edin. Apple güncel işletim sistemi istiyor; eski sürümle kaydı güncelmiş gibi sunmayın.
- Fiziksel iPhone/iPad'de TestFlight'tan **0.1.0 (4)** kurulu olmalı. Başka build ile çekilen videoyu build 4 kanıtı diye kullanmayın. TestFlight sürüm ekranını ayrıca kontrol edin; video Apple'ın istediği gibi uygulamanın açılmasıyla başlamalı.
- Bildirimleri susturun, gerçek kişisel bilgi yerine Alex/Sam gibi örnek oyuncu adları kullanın. Uygulamayı kapatıp Ana Ekrana dönün; Denetim Merkezi → **Ekran Kaydı** ile kaydı başlatın, ardından DareFlip simgesine dokunun. Özellikleri anlaşılır hızda gösterin. Yaklaşık 3–5 dakika pratik bir hedeftir; Apple bu mesajda bir süre sınırı belirtmiyor. Sesli anlatım zorunlu diye belirtilmemiş.
- Tarayıcı kaydı, hazırlanan PNG/JPEG'ler veya Codemagic simülatör çekimi bu istenen **gerçek cihaz videosunun yerine geçmez**. Bu Linux ortamında gerçek iPhone videosu üretilemez.

## Çekilecek akış

Türkçe arayüzle çekebilirsiniz; İngilizce notlarda karşılıkları yazıyor. İsterseniz önce Ayarlar → Dil'den English seçin, sonra Ana Ekrandan kayda başlayın.

1. **Açılış:** Ana Ekrandaki DareFlip simgesine dokunun; ana sayfa ve modların yüklenmesini gösterin.
2. **Ücretsiz oyun:** **Parti / Party** → Alex ve Sam → her oyuncu için cinsiyet seçeneği (örneğin Belirtmek istemiyorum / Prefer not to say) → **Kolay / Easy → Oyunu başlat / Start the game**.
3. **Temel tur:** **Şişeyi çevir / Spin the bottle**, **Doğruluk / Truth**, kartı açma; kalple favoriye ekleme; **Cezasız geç / Skip freely** ve yeni turda **Cesaret / Dare**. Birkaç saniye kartın okunmasına izin verin.
4. **Devam ve favoriler:** **Mola ver / Take a break** ile çıkıp **Oyununa devam et / Continue your game**; kayıtlı kartın dönmesini gösterin. Oyunu bitirdikten sonra **Favoriler / Saved** sekmesinde saklanan kartı açın. **Kartı paylaş / Share card** ile sistem paylaşım penceresini gösterip iptal edebilirsiniz; birine göndermek gerekmez.
5. **Özel mod:** **Flört 18+ / Flirty 18+** → tam iki yetişkin katılımcı → ayrı yaş/katılım onayları → zorluk seçimi → bir kart ve ücretsiz geç/dur akışı. Katılımcı onaylarını doğru kullanın. Karttaki eylemleri kamera karşısında yapmak gerekmez; kayıt uygulamanın işleyişini göstermeli. Bu modu incelemeciden saklamayın.
6. **Ayarlar ve bonus:** **Ayarlar / Settings** içinde dil, ses/dokunsal seçenekleri ve **Reklam gizliliği tercihleri / Ad privacy choices** girişini gösterin. **Paketler / Packs → Afterglow → isteğe bağlı reklamla açma** akışını deneyin. Reklam varsa ödül tamamlanmasını ve bonusun açılmasını gösterin. Reklam yoksa gerçek uyarıyı ve ücretsiz oyuna dönüşü kaydedin; başarılı açılış gibi sunmayın. Bölgeye göre görünen UMP/ATT sistem ekranlarını olduğu gibi gösterin.

Üyelik, giriş, hesap silme, herkese açık kullanıcı içeriği, raporlama/engelleme veya ücretli satın alma akışı uygulamada yok. Bu yüzden varmış gibi demo hazırlamayın; notlar neden uygulanmadığını açıklıyor. Yerel verileri sıfırlama hesap silme değildir. İsterseniz sıfırlamayı en sonda, oyun/favorileri kaldıracağını bilerek gösterebilirsiniz.

Apple ayrıca desteklenen fiziksel cihazlarda test istiyor. iPhone ve iPad desteği için gerçek açılış, klavye/yerleşim, Truth/Dare, geçme, devam etme ve paylaşımı kontrol edin. Burada bu testlerin geçtiği veya fiziksel iPad testi yapıldığı iddia edilmiyor. Mesaj en az bir gerçek cihaz videosu istiyor; ayrıca iki ayrı video zorunluluğu yazmıyor.

## Dosyaları tamamlayıp gönderme

1. Videoyu açıp baştan sona izleyin. Donma/çökme, boş ekran veya bozuk temel özellik varsa önce düzeltin; kod düzeltmesi gerekirse yeni build ve ona ait yeni kayıt gerekir. Sorun yoksa yalnızca açıklama/video için yeni build zorunluluğu bu mesajda yok.
2. Videoyu incelemecinin oturum açmadan izleyebileceği, inceleme boyunca açık kalacak bir bağlantıda paylaşın. App Review mesajında video eklemeye izin veren alan varsa dosyayı da ekleyebilirsiniz. Bağlantıyı gizli pencerede ve başka bir cihazda gerçekten açıp oynatın. Sadece sahibi erişebilen veya süresi hemen dolan bağlantı kullanmayın.
3. `review-notes-template.txt` içindeki **PHYSICAL_DEVICE_VIDEO_URL**, **DEVICE_MODEL**, **INSTALLED_OS_VERSION** alanlarını gerçek bilgilerle değiştirin. 1. bölümdeki “The recording must show...” cümlesini videoyu kontrol ettikten sonra “The recording shows the submitted build launching from the Home Screen and its normal user flow.” olarak değiştirin. Reklam/bonus sonucunu gerekiyorsa gerçek gözleminizle ekleyin. Tam metni 4.000 karakter altında tutun.
4. 6. bölüm uygulamanın işlevini ve üçüncü taraf bileşenlerin kapsamını anlatır; tüm kart metinlerinin hak sahipliğini kanıtlayan bir belge değildir. Sağlanan metin/görseller için gerçek kullanım hakları yayıncının kayıtlarıyla desteklenmeli; lisanslı/korunan başka materyal varsa doğru kapsam ve belgeleri ekleyin. AI ile hazırlanmış olması tek başına hak belgesi değildir.
5. **App Store Connect → DareFlip → Distribution → iOS App 1.0 → App Review Information → Notes** alanına tamamlanan altı maddelik metni koyup **Save** edin. Hesaptaki bölüm adları farklıysa sürümün inceleme bilgileri/Notes alanını kullanın.
6. Notlar kaydedilip video bağlantısı doğrulandıktan sonra `reply-template.txt` alanlarını da tamamlayın. **App Review → ilgili başvuru → Reply to App Review** üzerinden yanıtı gönderebilirsiniz. Şablondaki “We have added...” ifadesi ancak notları gerçekten kaydettikten sonra doğrudur.
7. Reddedilen öğeyi **Edit** ile düzenleyip paneldeki **Resubmit to App Review** akışını tamamlayın; gerekiyorsa öğeyi yeniden incelemeye ekleyin. Buton pasifse paneldeki gerçek eksikleri kontrol edin. Yanıt yazmak tek başına yeniden gönderim yapıldığını göstermez.

İlk hazırlıktan sonra kullanıcı videosu incelendi; TestFlight build 4 ve kayıttaki sınırlı oyun akışı artık kanıtlanıyor. Kurulu OS kullanıcı tarafından 18.7.8 olarak doğrulandı; mevcut güncellemeye rağmen bu sürümü yeterli gördüğünü belirtti. Metinler bu OS'yi doğru yazar; tüm Apple koşulları karşılandı iddiası yok. Ret mesajındaki genel “Prevent Common Issues” maddeleri belirli bir ekran görüntüsü/IAP/çökme hatası bulunduğu anlamına gelmez. Açıklamaları sağlamak onay garantisi değildir; mevcut içerik değerlendirmesi ayrı kalır.
