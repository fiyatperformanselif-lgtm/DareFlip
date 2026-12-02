# İkinci video incelemesi — 2 Aralık 2026

Dosya: `ScreenRecording_12-02-2026 03-05-59_1.mov`.

- **69,781667 saniye**, **11.914.024 bayt**, **296 × 640**, H.264/AAC, QuickTime MOV.
- ReplayKitRecording metadatası ve iPhone Denetim Merkezi/TestFlight/uygulama ekranları mevcut. Görüntüde TestFlight **0.1.0 (4)** ve TestFlight ayarlarındaki **iPhone 11 (iOS 27.2.1)** okunuyor. Cihaz/OS çözünürlükten tahmin edilmedi.
- Görsel inceleme ilk kare, 2 saniyelik örnekler ve 00:27–00:39 arasında 0,25 saniyelik ek karelerle yapıldı. Sesli anlatım ve dokunsal geri bildirim testi iddia edilmiyor.
- İlk standart null çıktı kontrolü değişken kare hızını çıktı zaman tabanına yuvarlarken yinelenen DTS uyarıları üretti. Video kendi **1/600** zaman tabanı ve passthrough kare zamanlarıyla, ses ise ayrı çözüldü: ikisi de çıkış kodu 0, boş hata günlüğü. Dosya bozuk olarak sınıflandırılmadı; orijinal dosyaya düzeltme/yeniden kodlama uygulanmadı.

| Yaklaşık zaman | Gözlem |
| --- | --- |
| 00:00–00:05 | Denetim Merkezi → TestFlight uygulama listesi ve ayarları. DareFlip **0.1.0 (4)**; cihaz **iPhone 11**, OS **27.2.1**. Ardından uygulamaya geçiş. |
| 00:06–00:20 | Parti kurulumu; iki oyuncunun adları/cinsiyet seçenekleri, klavye, zorluk seçimi ve oyuna başlama. |
| 00:20–00:29 | Şişe/kart animasyonları, Doğruluk/Cesaret kartı, favoriye ekleme ve kart geçişleri/cezasız geçme. |
| 00:29–00:31 | Mola ekranı ve ana ekrana çıkış. Bu aralıkta mola içinden oyuna devam etme gösterilmiyor. |
| 00:31–00:38 | Favorilerde saklanan kart; Paketler ve Afterglow reklamla açma teklifi; Ayarlar/yasal/destek/reklam tercihleri girişleri. Reklam oynatma veya gizlilik formu açılması gösterilmiyor. |
| 00:38–00:63 | Ana ekran, kısa Çiftler kurulumu ve Flört 18+ kurulumu. Ad/cinsiyet seçimi, ad değişiminden sonra onayların sıfırlanması ve iki ayrı onay görülüyor. |
| 00:64–00:70 | Flört 18+ Cesur oyun, Doğruluk kartı ve cezasız geçme. |

Örneklerde belirgin bir uygulama çökmesi veya beklenmedik uygulamadan çıkış görünmedi. Bu, tüm işlevlerde/tüm cihazlarda tam QA sonucu değildir.

## Önceki kayda göre fark

1 Aralık kaydında OS/model görüntüde yoktu; kullanıcı iOS 18.7.8 ve sunulan güncelleme olduğunu belirtmişti. **Yeni kayıt TestFlight içinde iPhone 11 / iOS 27.2.1 gösteriyor.** Yeni yanıt bu görüntüyü ve yaklaşık 1:10 süreyi temel alır. Önceki 1:27 kaydın mola/devam gözlemi bu yeni videoda gösterilmiş gibi taşınmadı.

## Doğrulanmayanlar

Native sistem paylaşım penceresi, ödüllü reklam/bonus açılması, UMP/ATT formu, soğuk açılışta kayıt kurtarma, fiziksel çevrimdışı/iPad testi ve signed kaynak SHA'sı gösterilmiyor. Videoda görülen 27.2.1'in Apple'ın tüm cihazlar için o günkü son sürümü olduğu ayrı bir resmi kaynaktan kontrol edilmedi; notlarda sadece gözlenen gerçek OS yazıyor. Apple'a dosya yüklenmesi, Notes kaydı, yanıt/yeniden gönderim ve onay bu ajan tarafından yapılmadı.

Video TestFlight hesap bilgisini de içerdiğinden, ham video ve kareler yalnızca yerel/indirmeye hazır, ignore edilmiş artifact alanında tutuldu; Git deposuna eklenmedi. Ajan videoyu kırpmadı, yeniden kodlamadı veya üzerini kapatmadı.
