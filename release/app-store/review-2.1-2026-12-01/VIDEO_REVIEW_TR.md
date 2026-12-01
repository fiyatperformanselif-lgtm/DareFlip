# Gönderilen video incelemesi — 1 Aralık 2026

İncelenen dosya: `ScreenRecording_12-01-2026 16-59-54_1.mov`.

- Süre: **86,748 saniye**; boyut: **12.560.865 bayt**; görüntü: **296 × 640**, H.264; kapsayıcı: QuickTime MOV.
- SHA-256: `299a59dbc16ebef04f5132bb0d9219f743f87072f08f44a03fb0677ae512221d`.
- Metadata yazarı `ReplayKitRecording`; görüntüde iPhone Denetim Merkezi, Uygulama Arşivi, TestFlight ve DareFlip var. Bu, yayıncının cihaz ekran kaydıyla tutarlı; model ve kurulu OS metadata/görüntüde yok. Bunlar çözünürlükten tahmin edilmedi.
- Dosyanın tamamı ffmpeg ile görüntü/ses olarak hatasız çözüldü. Görsel inceleme 2 saniye aralıklı kareler, gerçek ilk kare ve paylaşım çevresinde 0,5 saniye aralıklı ek karelerle yapıldı. Sesli anlatım veya ses/dokunsal geri bildirim testi yapıldığı iddia edilmiyor.

## Görülen akış

Zamanlar yaklaşık; örnekleme nedeniyle yaklaşık bir saniye fark olabilir.

| Zaman | Görülen |
| --- | --- |
| 00:00–00:09 | Denetim Merkezi/Uygulama Arşivi → TestFlight. TestFlight listesinde DareFlip **0.1.0 (4)** okunuyor; ardından uygulama açılıyor. Açılıştan önceki siyah yükleme ekranı TestFlight akışında; bunu DareFlip çökmesi olarak sınıflandırmak için kanıt yok. |
| 00:10–00:24 | Türkçe ana ekran → Parti → oyuncu ayrıntıları/zorluk → oyun. Şişe/kart animasyonları, Doğruluk ve Cesaret kartları, sonraki oyuncu geçişi görülüyor. |
| 00:24–00:44 | Mola ekranı → Flört 18+ kurulumu. Ayrı iki yaş/katılım onayı, cinsiyet seçenekleri ve ad alanları görülüyor. Eksik bilgilerle başlatma denemeleri oyuna girmiyor; ad değişimi onayları sıfırlıyor. Sonrasında özel mod oyunu açılıyor. |
| 00:44–00:58 | Flört 18+ kartları/cezasız geçme, mola ve oyuna dönüş; aynı kart korunuyor. |
| 00:58–01:08 | Kart kalple favoriye ekleniyor; bildirim ve dolu kalp görülüyor. Paylaşım düğmesi görünse de iOS paylaşım penceresi bu bölümde açılmış olarak görünmüyor. |
| 01:08–01:18 | Ana ekran → Favoriler (kaydedilen kart gösteriliyor) → Paketler → Afterglow isteğe bağlı reklamla açma sayfası. |
| 01:18–01:27 | Ayarlar; Türkçe dil seçimi, ses/dokunsal anahtarları ve yasal/destek girişleri görülüyor. |

Görülen oyun akışında belirgin bir uygulama çökmesi veya beklenmedik uygulamadan çıkış görünmedi. Bu, tüm cihazlarda/tüm işlevlerde tam QA geçtiği anlamına gelmez.

## Bu kaydın doğrulamadıkları

- Telefon modeli ve kurulu OS'nin görüntüyle doğrulanması. İncelemeden sonra kullanıcı **iOS 18.7.8** kurulu olduğunu ve **yeni güncelleme sunulduğunu** doğruladı. Böylece OS için yayıncı bildirimi var; Apple'ın istediği güncel OS koşulu karşılanmış sayılmıyor. Model bilinmiyor.
- Afterglow reklamına basma, UMP/ATT izin ekranı, reklam gösterimi veya ödülle açılma. Paket sayfası gösteriliyor; başarılı açılma gösterilmiyor. Reklam hatası olduğuna dair de bu kayıtta kanıt yok.
- iOS paylaşım penceresi/açılan paylaşımın tamamlanması. Düğmenin görünmesi başarı kanıtı değil; kayıttan tek başına paylaşımın bozuk olduğu da çıkarılmadı.
- Uygulamayı tamamen kapatıp yeniden açarak kayıtlı oyun kurtarma; mola içinden devam etme görülüyor.
- Uçak modu/çevrimdışı cihaz testi, fiziksel iPad testi, desteklenen tüm cihazlarda çalışma veya uygulamanın imzalı kaynak SHA'sı.

## Apple'a hazırlanan metin

`review-notes-with-video.txt` bu kayıtta görülenleri altı maddelik açıklamaya ekler. Video, kullanıcı tarafından **App Review mesajına eklenmeli**; sohbetimize yüklemek Apple'a yüklemek değildir. `reply-after-attachment.txt` ancak video eklendikten ve Notes kaydedildikten sonra gönderilir. Model/OS uydurulmadı ve doğrulanmamış reklam/paylaşım başarısı yazılmadı.

Bu kopya düşük çözünürlüklü. Apple'a aynı kaydın daha okunaklı orijinalini yükleyebiliyorsanız onu tercih edin; bu ortamın 32 MiB indirme sınırı Apple'ın dosya sınırı değildir. Videoyu sırf burada küçük dosya gerektiği için yeniden çekmek zorunlu değil. Yeni bir kayıt gerekirse uygulamayı açma ve normal akış korunmalı.

Kullanıcı mevcut iOS sürümünü Apple için yeterli gördüğünü belirtti. Mevcut videoya ait notlar **iOS 18.7.8** yazılarak tamamlandı; güncel OS'de çekilmiş gibi gösterilmiyor. Apple'a dosya/Notes eklenmesi ve yeniden gönderim kullanıcı hesabında yapılmalı. Ek reklam/paylaşım demosu işleyişi açıklamaya yardımcı olur; mesajda süre veya bu ücretsiz özellikler için ayrı birer video zorunluluğu belirtilmiyor. Özel mod ve isteğe bağlı bonus notlarda açıkça anlatılmaya devam ediyor.
