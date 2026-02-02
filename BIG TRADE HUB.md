## **~~TRADE HUB~~**

1. ## **~~Genel~~**

   1. ## **~~İlişkili alanlar farklı seçilebiliyor. Örneğin ana veri seller ise tenant otomatik gelmeli (seçilememeli) ve read only olmalı.~~** 

* ~~Kiracı değişmemeli. Kiracı üstte, satıcıları altında. Bir kiracının birden fazla satıcısı olabilir.~~  
* ~~Kiracı ID geliyor, açıklaması gelsin.~~   
* ~~Organizasyon da gelmeli.~~  
* ~~Buybox burada hiç görünmüyor.~~  
  * ~~\> İsmail notu’: BU MİMARİ NASIL OLMALI? DÜNYADA BU İŞ NASIL YAPILIYOR? ARAŞTIR~~   
* 

  2. ## **~~Dosya, image ekleme satıcı sadece kendi drive görmeli (drive modülü buraya uygun mu?)~~**

     1. ~~Media library, headles ile çözülecek.~~

  3. ## **~~Satıcı sayfasını nasıl yapacak?~~**

     1. ~~Live budiler, drag drop görünen ile yayınlanan aynı olmalı. canlı düzenle olmalı.~~ 

  4. ## **~~Satıcı sayfa menüsü~~**

     1. ~~balrytide, yapı değişmiyor eklenebiliyor, ama ne kadar eklenmeli? sınırı ne olmalı? aşağı doğru sonsuz drodown olmaz.~~ 

  5. ## **~~Satıcı ürün kategorisi~~**

     1. ~~SATICI sayfasında kendi kategori menüsü. bizde kadın tayt var, kendisi alt kategorileri yaratabilmeli.~~ 

  6. ## **~~Marka ve profili yok~~**

     1. ~~satıcı mağaza sayfasından hariç birde marka sayfası olmalı.~~ 

  7. ## **~~Görünmeyen doctypelar~~**

  8. ## **~~ERPNext yazan yerler Cron BI olacak~~**

     1. ~~Adres field~~  
        1. ~~Bir ülke eklediğimizde, bayrak, bölge, eyalet, ticari bölgeler, kıta’lar, ülkeler, telefon kod’ları(telefon formatında gelmeli form alanları), ZIP kodları, Plaka kod’ları, olmalı.~~   
     2. ~~Adres Ülke var, ama ülkeye bağlı eyalet, il, ilçe, mahalle yok.(auto compalate) halim meriç yaz, gelsin. (auto complate gelsin ama mahalle elle müdahale edit’e izin vermeli, )~~    
     3. ~~Varsayılan adres, diğer şubelerin adresleri, (head querter, store, factory, office, bla bla..) Ayrıca konum bilgisi(varsa konumdan resim) de olmalı.  Fatura ve sevkiyat için çoklu fatura bilgisi ve adres bilgisi. (Aslında bu genel bir doctype olmalı.) ülke için ülke telefon kodu, şehir için telefon kodu ve plaka kodu.) openStreeMap’den bedavaya yapabilirmiyiz google map api call maliyeti yerine ücretsiz?~~   
     4. 

  9. ## **~~Vergi numarası, ticaret sicili, tc no otomatik sorgulama ve onaylama~~**

     1. ~~VKN, TCKN, Ticaret sicil no, sorgulaması, doğrulaması, yapılmalı.~~

  10. ## **~~Doctype tasarımında bazı inputlara filtre koymak lazım. Örneğin~~** 

  11. ## **~~OneLogin yapabilir miyiz? İstoc ve bizim uygulama alt yapısı olan yerlere tek hesap ile giriş yapar. Google hesap gibi.~~**

      1. ~~One login, yapalım. Cron ile oturum aç.~~

      2. ~~magic link.~~

      3. ~~Apple ile oturum aç.~~

      4. ~~Google ile oturum aç.~~

      5. ~~parmak izi ile oturum aç.~~

  12. ## **~~Doctype’da bir image varsa sol tarafta default gelsin.~~**

  13. ## **~~Doctype’larda tabbed sekme~~**

  14. ## **~~Doctype bağlantılarında bağlantı sayısı gelmiyor.~~**

  15. ## **~~Çoklu Dil ??~~**

  16. ## **~~KDV Oranları??~~**

  17. ## **~~Telefon formatı ulusal telefon formatında olsun.~~**

  18. ## **~~Sözleşme olan doctype’larda (Örnek; komisyon planı), sözleşme merkezinde olan sözleşmeden getirsin.~~**

      1. ~~Contract rules (koşullara bağlı) olmalıydı, mevcutta koşullar yok. otomasyon olmalı, taraflar olmalı, okudum anladım, pdf indir, tara, gönder, kargo ile gönder.~~

  19. ## **~~Sipariş tablosunda satır çarpımları, toplamları vs. ve muhtemelen iskonto gibi hesaplamaları yapmıyor. Tablo yapısında ürün resmi de gelebilir mi?~~**

  20. ## **~~Promosyon ve kupon??~~**

      1. ~~Satıcı, bogo, ve gelişmiş kampanya yönetimi yapabilmeldi. kupon eklemeli.~~

      2. ~~Trade hub kampanya yaratabilmeli, satıcılar katılabilmeli. (yada mecbur katılmalı, ve şu x-y-z koşullara göre mesela premium’lar katılacak\!) bu mecburiyet özel koşşuları bogo gibi çoklu kolşullarla tanımlanabilmeli. satıcı metriklerine göre, değişebilir. puanı düşük olanlara yapılabilir mesela, yada x,y,z metric’lerine göre, ayda davet(sadece x,y,z koşullarına uygun satıcılara özel) başka neler olabilir? trendyol, aliexpress, ebay, amazon, ortak olmayan özellikler neler?~~ 

  21. ## **~~Kiracı – Satıcı (1 satıcı da olsa kiracı tanımlanacak)~~**

  22. ## **~~SEO (seo temasına göre otomatik oluşmalı. Türkçe karakter slug’da çevirmeli)~~**

      1. ~~parametrelerine göre. seo ismail’de.~~ 

  23. ## **~~En Çok Satan Top100 ürün (Filtreler: Kategori, ülke, şehir,  çok değerlendirilenler, en popülerler, en iyi değerlendirilenler) başka neler olabilir? araştır. ürün rating nerede?~~** 

2. ## **~~Hatalar~~**

   1. ## **~~Dosya eklerken sunucu hatası veriyor.~~**

   2. ## **~~pymysql.err.OperationalError: (1054, "Unknown column 'tabListing.listing' in 'WHERE'")~~** 

   3. ## **~~pymysql.err.OperationalError: (1054, "Unknown column 'tabAccount Action.account\_action\_link' in 'WHERE'")~~**

   4. ## **~~pymysql.err.OperationalError: (1054, "'WHERE' ifadesinde 'tabSeller Profile.seller' bilinmeyen sütun")~~**

   5. ## **~~pymysql.err.OperationalError: (1054, "'WHERE' ifadesinde 'tabMarketplace Shipment.shipment' bilinmeyen sütun")~~**

   6. ## **~~pymysql.err.OperationalError: (1054, "'WHERE' ifadesinde 'tabSub Order.sub\_order' bilinmeyen sütun")~~**

3. ## **~~Menü~~**

   1. ## **~~Satıcılar~~**

   2. ## **~~Alıcılar~~**

   3. ## **~~Katalog~~**

   4. ## **~~Siparişler~~**

   5. ## **~~RFQ~~**

   6. ## **~~Ayarlar~~**

   7. ## **~~Lojistik~~**

   8. ## **~~Finans~~**

   9. ## **~~Toplu Satınalma~~**

   10. ## **~~Moderasyon ve Vaka~~**

       1. ~~üsttekiler, öneri:~~ 

4. ## **~~Yapay Zeka~~**

   1. ## **~~Otomatik moderasyon (ürün içerikleri, satıcı, yorum vs.)~~**

   2. ## **~~Yorumlardan özet yorum~~**

   3. ## **~~Ürün (resim, açıklama)~~**

   4. ## **~~RFQ~~**

      1. ~~Bir alıcı, satıcılara “Bu ürünü/hizmeti şu miktarda alacağım, **fiyat ver**” diye teklif ister.~~

   5. ## **~~Ürün arama~~**

      1. ~~Araştırılacak.~~

5. ## **~~Mobil Uygulama~~**

   1. ## **~~Web yapıldıktan sonra çok hızlıca yapılmalı~~**

6. ## **~~Mesajlaşma ve helpdesk~~**

   1. ## **~~Alıcı-satıcı-pazaryeri (departman bazında) mesajlaşma~~**

   2. ## **~~İPTAL: Jitsi tüm bu iş için yeterli olur mu?~~** 

   3. ## **~~Frappe Helpdesk kullanabilir miyiz? evet.~~**

   4. [~~https://disk.yandex.com/i/YUiprpymUAei8Q~~](https://disk.yandex.com/i/YUiprpymUAei8Q)

7. ## **~~Google Analistik Entegrasyonu~~**

   1. ## **~~Pazaryeri için~~**

   2. ## **~~Satıcı için~~** 

   3. ## **~~Ürün, kategori, marka sayfası, satıcı sayfaları, reklam alanları, sepet, sipariş tamamlama,~~** 

      1. ~~GTM ve diğerleri.~~ 

      2. ~~shopify gibi, ileri seviye analiz dashboard’ları ve raporları için üst paket. shopify üst paketler gibi.~~ 

8. ## **~~Review~~**

   1. ## **~~Değerlendiren bilgileri Organizasyon adı read only gelsin~~**

   2. ## **~~Ekran adı ??~~**

   3. ## **~~Hedefi Gözden Geçirme (Ürün) seçilince satıcısı otomatik read only gelmeli.~~**

   4. ## **~~Sipariş doğrulamada Siparişi seçilince satıcı otomatik read only gelmeli.~~**

   5. ## **~~İnceleme resmi json olmamalı.~~** 

      1. ~~Json heryerde, bunlar UI olmalı.media component kullanılsın.~~

      2. ~~pratik ise~~ 

   6. ## **~~Ayrıntılı değerlendirme 1-5 arasında ama istediğin sayıyı yazabiliyorsun. Seçmeli olmalı~~**

   7. ## **~~Satıcı Yanıtı??~~**

   8. ## **~~Ölçülükde bayraklar??~~**

   9. ## **~~Yorum yapılan ürün resmi sol sidebarda gelsin~~**

9. ## **~~Moderation Case~~**

   1. ## **~~İçerik görüntüsü alanı??~~**

      1. ~~anlaşılır değil.~~

10. ## **~~İmport Job~~**

    1. ## **~~Excel, csv mapping~~**

       1. ~~çok gelişmiş ve hatasız olmalı.~~

       2. ~~pararmeters’den seçerek, map’lemek lazım. codemonkey gibi drag drop field’ler ile kümelenerek kümeler de birleştirilerek yapı kurmalı.~~

11. ## **~~Organizasyon~~**

    1. ## **~~Şirket bilgileri için çok detaylı (globalsources, alibaba gib) ayrı bir doctype yapalım.~~**

    2. ## **~~Ödeme koşulları erpnext kullanıyor. Bu ödeme koşulları ayrı bir doctype olmalı. Satıcı kendine özel ödeme tanımı yapabilir.~~**

       1. ~~Müşteri gruplarına göre (veya Müşteriye özel) koşullu ödeme yöntemleri atanabilmeli.~~ 

    3. ## **~~Organizasyon Üye rol ve yetkileri (rol ve yetki ayarları yapılmalı ve rol mantığını tasarlayalım) ??~~**  

       1. ~~rbac abac detaylı~~  
       2. ~~\!kar yağdı toplantısı~~

12. ## **~~Dashboard ve Analizler~~**

    1. ## **~~Trade Hub Dashboard~~**

       1. ~~Çok güçlü boards oluşturabilmeliyiz.~~  

    2. ## **~~Doctype dashboard (Örneğin satıcı profili, alıcı profili)~~**

       1. ~~Sayfa ile ilgili olan dashboard’lar ve genel dashboard’lar olmalı.~~

13. ## **~~Liste ve favori~~**

    1. ## **~~Ürün, marka, satıcı,~~**

    2. ## **~~Liste kategorileri oluşturma~~**

       1. ~~wishlist types:~~

          1.  ~~katalog oluştur~~

          2. ~~koleksiyon oluştur~~

       2. ~~aliexpress mantığı.~~

       3. ~~favorites: Kalp olayı ayrı~~

14. ## **~~Reklam yönetimi~~**

    1. ## **~~Anasayfa, kategori sayfası vb:~~** 

       1. ### **~~Sponsor ürün~~**

          2. ### **~~Sponsor marka~~**

    2. ## **~~Videolu reklamlar~~**

    3. ## **~~Banner alanları (ana sayfa, kategori)~~**

       1. ~~Advanced bir paket lazım, amazon güçlü, referans alınabilir.~~ 

    4. ## **~~Tıklama başına ücret~~**

       1. ~~commision rule var, ama tıklama başı ücret yok, hazır paket var. tıklama başı ücret olmalı.~~

15. ## **~~Kampanya Yönetimi~~**

    1. ## **~~Satıcı kampanyaları~~**

    2. ## **~~Pazaryeri kampanyaları~~**

16. ## **~~Ödeme Yöntemleri~~**

    1. ## **~~Satıcı ödeme yöntemlerini belirleyebilmeli~~**

    2. ## **~~Ödeme yöntemini kendi müşterilerine veya müşteri grubuna atayabilmeli~~**

       1. ~~facebook meta business panelde, demografik segmentation (PIM tarafından target segment) yapılabilmeli. facebook’dan daha fazlası olmalı.~~ 

       2. ~~kullanıcı türlerinden hangi datayı almalıyız üyelik aşamasında? Araştır.~~

       3. ~~CS-Cart \-\> promosyon oluştur,  \-\> koşullar (conditions)~~

          1. ~~şunlar olursa, şunlar olsun.~~

             1. ~~karmaşık cs-cart, bunu kolay yapmak lazım.~~

17. ## **~~Premium Alıcı ve Satıcı~~**

    1. ## **~~Premium alıcı hakkında bilgi genişletilmiş profil (sektör, yıllık satınalma, kategori bazında alım cirosu, referans, mağaza sayısı, metrekaresi)~~**

    2. ## **~~Premium Satıcı~~**

18. ## **~~Denetleme ve Veri Doğrulama Merkezi (trusted seller – buyer)~~**

    1. ## **~~Denetleme ve veri doğrulama ile ilgili ayrı bir modül yapalım. Doğrulanması gereken veriler, belgeler, resimler, videolar, geçerlilik süresi, doğrulayan firma vs.~~** 

    2. ## **~~Kişi verileri (iletişim bilgileri, referansları, kimlik bilgileri, yüz ve kimlik selfisi)~~**

    3. ## **~~Firma verileri (yıllık cirosu, fabrika-mağaza görüntüleri, çalışan sayısı, arge-mühendis sayısı, )~~**

       1. ~~Bağımsız denetleyici tarafından denetlenmesi gerekiyor.~~ 

       2. ~~Audit AI Agent: profiliniz denetime gird, şuan x1 agent (müşavir) denetliyor, şuan xb agent (vergi denetim uzmanı) denetliyor. Anomali audit tespiti.~~ 

19. ## **~~Risk Yönetimi~~**

    1. ## **~~Satıcı ve alıcı (firma ve kişi bazında) ile ilgili toplanan veriler ile risk analizi, istihbarat.~~**

       1. ~~Alici, satıcı, 2 case olsa, mal geç gitmiş, ödeme geç yapılmış, yada problem yaşamış , gibi. 2 vaka kaydı var.~~ 

       2. ~~açık hesap alır mı? alamaz mı?~~ 

       3. ~~koşullara göre sepet sayfasında seçeneklerden neler görünür?~~

       4. ~~eğer ErpNext ile entegre olursa..~~

20. ## **~~Satıcı – Müşteri ilişkileri~~**

    1. ## **~~Alışveriş yaptıysa müşteriyi görür.~~**

    2. ## **~~Takipçilerini görmez ama kampanyaya hedef kitle olarak seçebilir~~**

    3. ## **~~Erp entegrasyonu ile CH dökümü, kredi limiti,~~** 

21. ## **~~Market Place Shipment~~**

    1. ## **~~Ağırlık ve boyut birimleri erpnext birimlerinde gelmeli (filtre ayarları yapılarak)~~** 

       1. ~~uon tarafında 500+ birim var, burada 3 tane ?~~

    2. ## **~~Teslimat Detaylarında teslim alan kişi alanı olmalı~~**

    3. ## **~~Nakliye etiketi ??~~**

       1. ~~burayı yeniden gereksinim analizi yaparak geliştireceğiz.~~

       2. ~~Carrier Information. ayrı doctype olmalı. anlaşma koşulları vb. (fiyatlandırma)~~ 

22. ## **~~Shipping Rule~~**

    1. ## **~~Nakliye bölgelerini mahalle boyutuna kadar indirgeyelim. (Ülke-Eyalet-Şehir-İlçe-Mahalle yapısını kurmalıyız önce. Posta kodu aktif kullanabiliriz)~~**

    2. ## **~~Ücretsiz Kargo kategori ve ürün seçimli olmalı~~**

    3. ## **~~Lojistik firmalarını ayrı bir doctype yapıp, seçimi buradan getirelim. Ve izin verilen taşıyıcı ve defalt talıyıcıyı child doctype’da yapmış oluruz.~~**

23. ## **~~Sepet~~**

    1. ## **~~Satıcı Özeti tablo halinde gelmeli~~**

    2. ## **~~Sepet Süresinin Dolması, sepet süresi bir faydası var mı? Sepet silinene kadar kalsın. Burada dikkat edilecek husus sepette veya ödeme ekranında sepetteki ürün fiyatını ve stok durumunu kontrol etmesi.~~**

    3. ## **~~Sepeti alıcı bazında tutmalı. Siparişte alt sipariş mantığı yapmış onun gibi olabilir.~~**

    4. ## **~~Creat (frappenext siparişten fatura oluşturma gibi) Sepeti siparişe dönüştürme yok~~**

       1. ~~Çoklu sepete göre  \[ÖDE\] BUTONU İLE, Satıcının ödeme yöntemleri ile öder.~~

       2. ~~Sağdaki ana \[ÖDE\] butonu, pazaryerine öder \[HEPSİNİ ÖDE\] butonu.~~ 

          1. ~~Kredi kartı istemiyorsa, Ticaretten mahrum kalabilir bu yüzden rapor verilmeli satıcıya. pazaryeri ödeme yöntemini kullanabilir.~~

       3. ~~TR TradeHub, sepet, detaylı analiz. çoklu sepet olmalı. var mı?~~ 

       4. ~~Sepet süresinin dolması. ve abandoned cart. sepette ise, \[ARTI KSTOKTA YOK, KALDIRDIM\] uyarısı versin.~~  

24. ## **~~Market Place Orders~~**

    1. ## **~~Get Items Form (erpnext fatura eklemede olduğu gibi) sepetten siparişi oluşturma~~**

    2. ## **~~Satıcı Özeti tablo halinde gelmeli~~**

25. ## **~~Sub Order (Satıcılara bölünmüş sipariş)~~**

    1. ## **~~Alt sipariş eklerken ana siparişi seçtiğimde satıcı, alıcı ve sipariş satırları, adres ve diğer tüm bilgiler ana siparişten otomatik gelmeli~~**

26. ## **~~Sevk Belgesi~~**

    1. ## **~~Sevkiyat belgesini erpnext alt yapısını kullanıyor,~~** 

       1. ~~kullanmaya devam etsin daha fazla kalıtsın, daha detaylı olsun.~~ 

27. ## **~~Cron BI ya da API Entegrasyonu~~**

    1. ## **~~Müşteri~~**

    2. ## **~~Ürün~~**

    3. ## **~~Stok~~**

    4. ## **~~Sipariş~~**

    5. ## **~~Sevkiyat~~**

    6. ## **~~Depo~~**

    7. ## **~~Risk Yönetimi~~**

    8. ## **~~Hesap Ektresi (B/A)~~**

    9. ## **~~Ödeme Vadesi~~**

28. ## **~~Seller Başvurusu~~**

    1. ~~iş akışı nasıl oalcak? detaylı analiz. (başvuruyu onayladık, sonra? önce? aşamalar? ilgilenecek departmanlarımız? moderasyon?)~~

    2. ## **~~Aylık satış baremleri değişecek~~**

    3. ## **~~Başvuru taslak durumunda değiştirilebilir değil??~~**

    4. ## **~~Satıcı onaylandı ise süreç nasıl işliyor??~~**

    5. ## **~~Satıcı bağlantısı yok~~**

29. ## **~~Seller Profile~~**

    1. ## **~~VKN/TC kontrolü yapıyor mu? Doğrulanmadı uyarısı veriyor. Doğrulanmasa da kayıta izin vermeli. Ama yanına kırmızı çarpı gibi bir uyarı ikonu konulabilir.~~**

       1. ~~Ama profile kalitesini progress bar ile gözüne sokmalı.~~

    2. ## **~~Banka hesapları için child table doctype yapabiliriz. Birden fazla banka hesabı olabilir.~~**

    3. ## **~~Rozet ve Başarılar tablo halinde gelsin~~**

    4. ## **~~Satıcı başvuru bağlantısı yok~~**

    5. ## **~~Satıcı kategorileri~~**

30. ## **~~Seller Level~~**

    1. ## **~~Özel avantajlar Json??~~**

    2. ## **~~Alıcı için de benzer bir Alıcı Level yapalım~~**

31. ## **Alıcı**

    1. ## **Alıcı kategorisi (satıcı da kendi kategorisini verebilir)**

       1. MYK ‘nın global karşılıkları araştırılacak.

          1. Büyük cirolu müşteriler.

          2. Orta ölçekliler.

32. ## **Alıcı KPI**

    1. ## **Satıcı KPI gibi alıcı içinde KPI yapalım. Ama toplam ve satıcı bazında olmalı (sanki değer dağılımı json bunun için)**

    2. ## **Bu KPI’lar (Satıcı veya Alıcı) için bir template olmalı ve otomatik atamalı. Daha sonrasında istenilen alıcı veya satıcı için özelleştirilebilir.**

    3. ## **KPI değerleri kayıtlardan otomatik gelmeli. Zaten read only ama arka bağlantısı var mı?**

---

1. Alıcı aynı zamanda satıcı olabilir.

   2. satıcı seviyesi (gold, silver, platinum)  aynı zamanda alıcı için de olmalı. 

      1. ama satıcı değerlendirme ile alıcı değerlendirme metrikleri başka. 

      3. 2 farklı child doctypes olmalı   \[ Alıcı | Satıcı \] 

      4. 

33. ## **Emanet Hesabı**

    1. ## **Platform ücreti nereyle bağlantısı var??**

34. ## **Kategoriler**

    1. ## **Default kategori görünümü (line, grid, resim ölçüsü vs Burada bir şema mantığı uygulayabiliriz. Şema grid mi, line mı, kaç kolon, resim ölçüsü, filtre sidebar mı, üstte mi vs. gibi detaylar olur. Kategoride sadece default şemayı seçer)**

       1. Kategori template engine

    2. ## **İlgili kategoriler seçebilmeli**

       1. sol filter bar yada üst carousel, 

    3. ## **Kategori anasayfasını nasıl yapıcaz?**

    4. ## **Kategori ikonu yok**

       1. selector picker (svg kategori) 

    5. ## **Kategori ağaç modunda gelmiyor**

    6. ## **Sanal kategori (koşullu)**

       1. cs-cart gibi. miras alınacak.

       2. kategori \=\>  drupal gibi.

    7. anal boncuk nedir? kedi kostümü? 

35. ## **Listeleme ??**

    1. ## **İlan türü ??**

    2. ## **Sadece satıcıya verilen kategorilerden son kategoriyi seçebilmeli** 

    3. ## **Ürün kondisyonu (yeni, demo ürün, sıfırlanmış, ikinci el)**

    4. ## **Miktara bağlı json??**

    5. ## **İlişkili ürünler yok**

36. ## **SKU**

    1. ## **Ürün kondisyonu (yeni, demo ürün, sıfırlanmış, ikinci el)**

    2. ## **Ürün veri kalitesi kontrolü ve profil gücü**

    3. ## **Depo doctype yapılmalı ve satıcıya bağlanabilmeli**

    4. ## **Minimum satış miktarı var, miktar adımı yok**

    5. ## **Miktara bağlı indirim**

    6. ## **Fiyat listesi bağlanmamış**

    7. ## **İlişkili Ürünler yok**

    8. ## **Birimler (Koli-Kutu-Adet)**

    9. ## **Ürün özelleştirme**

       1. Otomatik SKU Generator

37. ## **Attribute Set**

    1. attribute grup olmalı.

    2. ## **Miras almak nasıl çalışıyor?**

    3. ## **Bir ürün birden fazla sete sahip olabilir**

38. ## **Media Asset**

    1. ## **Varlığın sahibi kiracı mı yoksa satıcı mı olmalı**

39. ## **Seller Metrics**

    1. ## **Buraya datalar oluşan verilerden gelmesi gerekmez mi?**

40. ## **Seller Tag Rule**

    1. ## **Kural json??**

    2. ## **Alıcı için de kullanabiliriz**

41. ## **Pazaryeri ve Marka Sahibi Ürünleri (Buy Box)**

42. Burda hiç yok

    1. ## **Marka sahibi kendi markalarını hangi satıcıların satabileceğini ya da engellenecekleri seçebilmeli**

43. ## **Satınalma Platformu**

    1. ## **Bu modülü başlı başına bir ürün olarak görebiliriz**

    2. ## **Üyeler teklif mektubu**

    3. ## **Teklif şekli (açık indirim, kapalı mektup vs..)**

44. ## **RFQ**

    1. ## **Satıcıya belli bir sayıda RFQ görebilme sınırlandırması**

    2. ## **Eklemelede hata veriyor. Dosya eklerken de**

45. ## **RFQ Quote**

    1. ## **RFQ de ürün satırları varsa burada da olması gerekir, teklif fiyatı ile.** 

       1. paketi bizden alan kaç tekiif görebilir.

       2. talep kısmı var ayrıca teklife cevap verdiğim kısmı var, daha iyi nasıl çalışır? tek tek uğraşmamalıyım? 

46. ## **Filtre ayarları**

    1. ## **Filtre sırası, filtre gösterim şekli**

       1. filter generator engine rules eca. 

          1. magento da daha geniş özellikler vardı.

          2. Facets? 

          3. admin’de yönetebilelim.

          4. 

47. ## **Sertifikalar**

    1. ## **Sertifikalar ürün ve yönetim** 

48. ## **Hedef Segment**

    1. ## **Demografik, sektör, etiket, alıcı satıcı, metriği, alıcı satıcı kategorisi, Takipçiler**

49. ## **Alıcı Satıcı istihbaratı**

    1. ## **KYC ve moderasyon bu maksatla kullanılabilir mi?**

50. ## **Sözleşme Merkezi**

    1. ## **Sözleşme uygulama koşulları için contract rule da olmalı**

    2. ## **Sözleşmeye daha fazla çalışmak lazım**

    3. ## **Sözleşme onayı istenilen yerlere de bağlayalım.** 

51. ## **Satıcı Paneli**

    1. ## **Satıcı yetkilendirmeleri**

    2. ## **Satıcı sayfa tasarlama**

    3. ## **Satıcı menüleri**

    4. ## **Satıcı müştrileri**

    5. ## **Satıcı istatistik verileri**

    6. ## **Siparişler**

    7. ## **İadeler**

    8. ## **Ödeme koşulları**

    9. ## **Sevkiyat Yöntemleri**

    10. ## **Sözleşmeler**

    11. ## **Finans (Alacaklar/Borçlar)**

52. ## **Pazaryeri Faturalama**

    1. ## **Abonelikler**

    2. ## **Borç Takibi**

       1. bu işler nasıl olacak? 

       2. otomasyon hatırlatmaları?

       3. 1 hafta bekle, ödemezse, suspend at. 

53. ## **Toptan Satınalma**

    1. ## **Toptan mal satmak isteyen teklif gönderme doctype yapalım**

       1. 

    ## 

    

    

    

    ---

    Tüm filtrelemeler çok detaylı olmalı. 

    ---

    

    Rol’ler, yetkiler, netleşsin.

    Marka sahibi rol’ü, 

    Alıcı rol’leri, (admin, editör)

    Satıcı rol’leri ()

    Birbirinin siparişine müdahale etme, değiştirme, çok tehlikeli. 

    

    ---

    form özelleştirme sayfasında, doctype özelleştirme, özel alan ekleme vb işlemlerin yapılacağı sayfa, headless olsa da frontend ‘den ayarları, frappe ayarlarını değiştirebilmeli. 

    ---

Proje adı: TR Trrade hub olmasın, sadece TradeHub olsun.

---

Teklif \-\> Sipariş \-\> İrsaliye \-\> Fatura (Gül’e sor). 

![][image1]

---

child table, field calculations, çalışmıyor. 

---

her doctype için bir rehber

her field için bir rehber    (?) nedir  \-   (\!) detaylı placeholder mock data, placeholder image components

---

frontned için seo aseo pseo json ld, schema? 

—

json generator mini app? json text area alanları için? 

—

üçüncü taaf izleme yasakları? 

bi bakacağız, emin olmalıyız, tamam mı? itere mi?

— — — 

buybox ?

—

firmalar teklif giriyor (rfq gibi) kapalı mektup, açık artırma, belirli kişiler davet edilebilir, yada public olabilir, 

satır bazında zarar

alt toplamda kar

rfq’dan gelişmiş bişey.

yada kapalı teklif.

---

### **product: kondüsyonu**

product: kondüsyonu, {

matba amakinası: revizyona girmiş. 

teşhir ürün, 

sıfır ürün

}

—-

ürün menşei başka

tedarik edilen ülke başka.

Toblerone

---

Moderation case:? böyle mi olmalı?  
\> yeniden değerlendirmeli. 

---

### **SATICI PANELİ: menü items?** 

	\>

	\>

	\>

	\>

	\>

---

Komisyon planı: 

**42.345,23** (nokta virgül otomatik koymalı) 

---

---

Kolonya, fabrikam var, bende satıcıya (murat bey’e gidiyorum) benim de malımı sat. diyorum.

---

### **Listing ve SKU** 

ürün yönetimi \= pim.

TradeHUB ürün ekleme olmalı ama PIM ile full entegre olmalı.

PIM eticaret için uygun değil. 

### **ENTEGRASYON**

istoç, hepsiburada vb uyumu sağlamalı.:

—------------------

\- Kiracı Ten-0002 yerine isim olarak mı gelsin bakılsın.

\- Kiracının farklı satıcıları olabilir, kiracı satıcıdan daha üstte, satıcı seçildiğinde kiracı otomatik olarak read only gelsin seçilemesin.

\- Satıcı ile organizasyon aynı bağlı.

\- Media library \=\> Her kullanıcı sadece kendi eklediği mediaları görmeli. 

\- Banner içindeki menü tabları (Anasayfa, profil vb).

\- Hem pazar yeri kategorisini seçicek komplex bir kategori ağacı yapısında olmalı. Kendi kırılımlarını oluşturabilmeli satıcı.

\- Marka diye bir doctype olmalı sahibi varsa sahiplenmeli. Süper admin (Bizim firma) tarafından marka tescilini onaylatmalı. 

\- Mahalleye kadar seçebilmeli mahallede yazmaya devam edebilmeli. (Birden fazla adres eklenebilmeli)

\- Mağaza kupon ve promosyon yapabilmeli. 

\- Telefon kodu ve ticari bölgeler için İsmail bey in gönderdiği github reposuna bakılacak. 

\- Birbiri ile ilişkili alanlar filtre ile listelenmeli.

\- Manuel jsonların hepsi düzenlenecek. 

\- Çoklu dil desteği olmalı. 

\- Ülke bazlı otomatik vergilendirme olmalı. 

\- Sözleşmeler var gerekli yerlere çağırılmalı, manuel olmamalı yani elle doldurulmamalı.

\- Her satıcının bir kiracısı olmalı. 

\- Child tablelarda girilen veriler son toplamı değiştirmiyor. Fonksiyonları düzenlenmeli. 

\- TR Tradehub sidebarda HR menüsü gibi olmalı yani aşşağıoya doğru dropdown şeklinde açılmalı.

\- Entegrasyonu daha iyi nasıl kullanırız. (Yapay zeka)

\- Headless frontend PWA uyumlu manifest.

\- Google analitik entegrasyonu. Paket bazlı derinleşmiş analizler.

\- Değerlendiren bilgileri organizasyon adı read only gelsin.

\- İnceleme resmi review kısmında json olmamalı.

\- Review ksımında değerlendirme kısıtı var ise (1-5) daha yüksek değerler girilmemeli ya da 5 yıldız ile işaretlenmeli.

\- Seller response checkbox çalışmıyor (review kısmında) kontrol sağla.

\- Rol bazlı read only kısımları sadece admin dokunabiliyorsa sıkıntı değil, ama örnek sipariş id'ye dokunamam gerekir.

\- Resimler sol tarafta başlığın altında olmalı.

\- Moderation Case Content snapshot alanı işlevine uygun bir field olarak görünmeli.

\- Column mapping seçerek gelmeli. Mapping yapmak zor. 

\- Seçenekli \- birbiri ile bağlantılı fieldlar otomatik gelmeli ve kullanıcı değiştirememeli read only olarak gelmeli. (Kiracı-satıcı gibi)

\- Sertifikalar gii mini bir doctype'ımız olmalı. Ürüne falan entegre edip alıcı ve satıcıya da entegre olmalı.

\- Ödeme aracı ayarlayıp müşteriye atayabilmeli. 

\- RBAC ve ABAC tarafı çok dikkatli şekilde belirlenip atanmalı. 

\- Ödeme koşulları ayrı bir doctype olmalı. Satıcı Kendine özel ödeme Belirlediği yerler (satıcı \- satıcı müşterisine) ödeme aracı koşullu belirlenebilmeli.

\- Favorileme ve liste oluşturabilmeli. (İnstagram mantğı)    

\- Alıcı ve satıcının metrikleri olmalı. Alıcının da profili olmalı.

\- Alıcı ve satıcı karşılıklı şeffaf veri paylaşımı.

\- Alıcı satıcıdan bir kere sipariş verdiktemn sonra satıcıyı görebilir olacak. Satıcı alıcıyı bilmez ama hedef kitleye dahil edebilmeli.

\- Marketplace shipment kısmına erpnextteki bütün ölçü birimleri gelmeliama filtre var ise sadece gerekli, ilgili birimler gelmeli.

\- Kargo etiketleri lojistik. 

\- Lojistik firmalar ile alakalı da bir doctype olmalı. 

\- Ücretsiz kargo kategori ve ürün seçmeli olmalı. El ile değil, kategori ve ürünler select option formatta olmalı. 

\- PIM deki gibi target segment doctype'ı olabilir mi ?

\- Segmentasyon için kullanıcılardan hangi dataları alırsak segmentasyon yapabiliriz.

\- Alıcı satıcıları sepet sepet yani ayrı ayrı şekilde ödeyebilmeli. Ödeme sayfasında, her satıcıya ayrı ayrı ödeme butonu mantığı çalışmalı.

\- İndirim butonları olmalı ekleyebilmeli 10+10+5 gibi, 3 field şeklinde 

\- Sepet tarafı frontend tarafında ürünler satıcı bazlı görüntülenmeli. Ödeme sepet sepet olmalı.

\- Erpnext-\>Selling-\> Sales order Actions butonunda olanlar gibi tek bir yerden tüm bilgilere fatura vs oluşturmalı (Tr Tradehub marketplace order)

\- Bakiye Siparişi (Kalan Sipariş) istenilenlerden kaç tanesi gönderildi (sevkiyat olmalı belgesi).

\- Sepeti korumakla ilgili zamansal koruma olmalı. İki taraf içinde kontrol sepette de kontrol

\- Json formatında olan çoğu şey chil table olarak gelmeli.

\- Müşteri derecelendirme (A,B,C,D,E,F....)

\- Segmentasyon tarafı input olamlaı kendi oluşturabilmeli.

\- Endüstri MYK'dan select option.

\- Bankacılık bilgileri child table formatına dönüştürülmeli satıcı istediği kadar kart ekleyebilmeli.

\- VKN/TC kontrolü Admine onaya gönderilmeli ancak böyle bir tc bulunamadıysa yanında kırmızı bir çarpı işareti olmalı admin bunu ister onaylamalı isterse onaylamamalı.

\- Alıcı ve satıcı için farklı metriklerle puanlama sistemi.

\- Alıcı KPI bir şablonu olacak default olarak gelecek ama isterse özelleştirilebilecek.

\- Bütün connections lar koyuılmalı.

\- Select dropdown ile herhangi bir şeyi seçtiğimizde, bağlı olan fieldlar otomatik olarak dolmalı. (ÖR: Sub order da sipariş seçiliğinde bağlantılı olan seller, tenant vb otomatik read only olarak dolmalı.)

\- Alıcı KPI: Parametreler belirlenip otomatik olarak grafiklerle gösterilecek.

\- Bağlantısı var mı kontrol (Platform ücreti ksımı için geçerli)

\- Ürüne göre görünüm şablonu olmalı ilk etapta otomatik olarak gelmeli, kullanıcı değiştirdikçe cache'de tutulmalı.

\- Kategorilere icon koyulabilmeli. (svg icon)

\- Ana yerden açılmamalı kategoriler , açılmadığı zaman list view da görünmemeli.

\- Attribute set kısmında mira alma kısmı ne işe yarıoyor miras edildiğinde neye yarıyor işlevi ne ?

\- Bir ürüne birden fala attribute set eklenebilmeli.

\- Varlığın sahibi satıcı olmalı.

\- Seller Tag rule çok kötü baştan daha mantıklı bir yapı ile yapılacak. 

\- ürünün mensei, conditionu ürünün içinde gösterilmeli. (filtreler kısmına dahil)

\- Sınırlı sayıda olmalı tüm hepsini (teklifleri) görememeli. (Pakete göre)

\- RFQ doctype içerisinde olanlardan seçebilmeli, manuel ekleyememeli.

\- Filtre paneli olup, filtre oluşturup istenilen ürüne özel açılıp kapanabilmeli.

\- Moderation Case yeterli mi? (Vaka türleri yeterli mi?)

\- Base commition rate buçuklu boolean

\- Aboneliklerin takibi nasıl olacak, ödenmediyse askıya alma işlemi nasıl olacak. 

\- Satın alma baremleri, kalem örneği.(Talep almak istiyoruz platform sahibi olarak)

\- listelerde ilk öncelik id yerine field name olmalı o gözğkmeli.

\- Satıcı girilince kiracı default olarak dolmalı.

\- Satıcı kendi kategorisini açabilmeli.

\- Birden fazla lokasyonda deposu veyua dükkanı varsa istediği kadar konu girebilmeli. (child table)

\- İstanbul filtresi koyunca sadece orası ile alakalı yerler gelmeli

\- Ülke bazlı kdv oranları seçilebilir olmalı.

\- Sözleşme geliştirilecek kurallar kısmı olacak herkesin karşısına aynı sözleşme gelmeyecek.

\- Amazon referans alınacak.

\- Sertifika doctype olmalı.

\- Sepet ksımında creat olmalı (Sales order sales invoice mantığı).

\- Yarım yarım sevkiyat yapıldığı zaman o yarı sevkiyatın irsaliyesi bastırılabilmlei. 

\- Farklı listeleme biçimleri yapılmalı. 

\- RFQ da gelen kısımda RFQ Quote kısmında da gelmeli.

   

   BUYBOX

\- Marka sahibi ürünlerinin kimin satacağına karar vermeli. 

\- Satıcı marka sahibine eksik varyant var ise talep göndersin, Marka sahibi kabul ederse varyantı eklesin.

\- Contract ve Consent centerlar geliştirilmeli. Koşullara bağlı olmalı.

---

kar yağdı toplantısı 

## **19 Ocak Kar-yağdı toplantısı**

izinli iletişim merkezi olsun, ayrı bir app,  
detaylı bir sözleşme yönetimi ayrı bir app, dijital imza, ıslak imza bekliyorum. reizyonlarını da yönetelim, rev 1, rev 2., .   
—

## **istoç**

ürün yönetim kısmında ki tüm özelliklerini pim’e taşıyalım.   
Pim tarafında istoç için ayrı (pricing table paketleri gibi) rbac abac paketi olsun.  
— 

Premium satıcı bizde var(cs-cart da), yine frappe’de geliştirilmeli, bulunmalı.  
premium alıcı da yapacağız, yine frappe’de geliştirilmeli, bulunmalı.  
satıcı etiketi (cs-cart da bir addon satınalmıştık, conditions belirleyince ve eşleşen profiller varsa, etiketlemeyi otomatik yapıyor)    
Premium alıcı, profil bilgileri, satış yaptığı mağazanın bilgileri, bunları girerse, satıcı da alıcıya güven sağlar. google my business, “işletme doğrulaması” gibi bir doğrulama gerekebilir.

**Premium Alıcı**

Özel üyelik aylık ücretlendirme

**Alıcı Profili**

* Premium Alıcı ve Premium Satıcı  
* Satıcı etiketi  
* RFQ Teklif [https://www.globalsources.com/buyerCenter/RFQForm?source=TopSearch\_RFQ\&trackingPath=RFQCTA\_GLOBAL](https://www.globalsources.com/buyerCenter/RFQForm?source=TopSearch_RFQ&trackingPath=RFQCTA_GLOBAL)   
* Ürün değerlendirme satıcı değerlendirme ile birlikte yapılmalı (Satıcı Hizmet kalitesi, zamanında teslimat, hızlı geri dönüş,  vs [https://www.hepsiburada.com/satici-puanlari-nasil-hesaplaniyor](https://www.hepsiburada.com/satici-puanlari-nasil-hesaplaniyor))

—

[https://jiaxingbest.manufacturer.globalsources.com/company-profile\_6008845131807.htm](https://jiaxingbest.manufacturer.globalsources.com/company-profile_6008845131807.htm) gibi, detaylı bir profil sayfası gerekli. 

“great doers” adlı şirketimiz, gidiyor ve sgk dökümü, çalışan sayısı, muhasebe kayıtları, doğrulamasını yapar, ve doğrulanmış satıcı rozeti olarak işaretler. 

—

pazaryeri sipariş’leri.  
sipariş kanalları(bu sipariş istoc’dan geldi, şu sipariş bilmem nereden geldi vb.).  
—

sipariş diye bişey var, siparişin kanalı değişiyor. sipariş nereden geldi? çoklu sepet var, hangi sepetlerden geldi? vb.  
—

istoc app de vaka var, güzel çıkartmış. (dava açıyor biri, vakayı tanımlıyor.)  
Moderasyonu güzel yapmış.  
—

RFQ özelliği alibaba sanki ikinci plana atmış gibi ama, [https://www.globalsources.com](https://www.globalsources.com) hala ön planda tutuyor gibi bir vibe aldım ama doğru mu? bilmiyorum, ancak bizde “advanced RFQ framework” olmalı.  
—

Satıcı değerlendirmesi, Satıcı puanı,   
—

Satıcı istatistiği (yanıtlama oranı, yanıtlama süresi, sipariş sayısı, sipariş tutarı, sipariş gönderme hızı, sipariş karşılama oranı, takipçi sayısı, ürün sayısı, takip edlen ürün sayısı)  
—

takip sistemimiz olmalı, satıcı takibi, marka takibi, başka hangi takipler olabilir? sosyal medyada birbirini takip eden insanlar gibi ama burası “alibaba türkiye modeli” bir platform ise, kim neyi takip edebilir?   
mesela(örnekler): 

* Satıcı istatistiği (yanıtlama oranı, yanıtlama süresi, sipariş sayısı, sipariş tutarı, sipariş gönderme hızı, sipariş karşılama oranı, takipçi sayısı, ürün sayısı, takip edlen ürün sayısı)  
* Ürün istatistiği (sipariş miktarı, yeniden sipariş oranı, toplam takip, fiyat geçmişi, kendi kategorisinde sıralaması)

Favori Listeleri ve Takip Et ve Müşteri Ol (ürün, marka, satıcı)

—

Gezinme geçmişi (gezdiğimiz ürünleri ve sayfaları, son 1000 record, history olarak tutsun)  
Ürün Güvenlik Bilgisi ()  
Dashboard (alıcı ve satıcı için)  
—

Kendisinden alışveriş yapan üyeleri görebilir, engel koymuyoruz.   
—

“müşteri ol” diye bişey olsun, daha iyi şartlarda satınalma yapabilmek için “müşteri olmalıyım” (bunun altını nasıl doldurabilirim?).  
—  
   
**Ürün özelleştirme (Ürün Bilgisi)**

**Özelleştirilebilir ürünler**

**amabalaj özelleştirilebilir mesela, özel logo  basılabilir, ama mesela minimum sipariş miktarı belirlenmeli, kendi markanla istiyorsan 5000 olmalı gibi adetler olmalı.** 

* Özel logo, özel ambalaj, grafiksel vs. ve herbiri için minimum sipariş miktarı  
* Tedarikçi özelleştirme yeteneği (Maddeler halinde içerik)  
* Bir başka özelleştirme promosyon, matbaa, iş kıyafeti (bunun içinde minimum sipariş miktarı)

Canva gibi bişey değil, daha basit. ([https://www.bidolubaski.com/amerikan-servis-baski](https://www.bidolubaski.com/amerikan-servis-baski)) cs-cart tarafında sihirbaz eklentisi var.

çok koşullu bir UI motor olmalı. 

matbaa, promosyon eşantiyon, iş elbisesi ve iş kıyafeti. 

tüm koşulları içeren bir motor,

ürün özelliklerinde özelleştirme hangi koşullar ile eşleşebilir? (if else, switch case) 

—

**Alıcı – Satıcı Görüşmesi**

* Alıcı satıcı arasında chat ve online görüşme  
* Sayfadaki satıcılar online ise aktif alıcıya (alıcı profili perakendeci, kurumsal alıcı) mesaj gönderme.  
* 

—

**Ürün Arama**

resimli arama, image search, benzer ürünleri bul, vb.

—

**Yapay Zeka**

Otomatik içerik üretme

 

Türki cumhuriyetlerle yada devletlerle, topluluklarla, azınlıklarla, ticareti istoc aracılığuyla nasıl geliştiririz? şuan global değiliz ama olmalıyız.

ortadoğu, ırak suriye iran vb.

—

**Satıcı Yetenekleri**

* Çevik tedarikçi  
* Ürün özelleştirme yapıyor  
* Üretim izlenebilirlik sağlıyor  
* Büyük müşterilere ürün sağlıyor  
* Konsolide ürün tedariği yapıyor (ahmetten mehmetten ürün tedariği sağlarım)   
* Labaratuvarı var  
* Kalite Güvence/ Kalite Kontrol ve bunun gibi bir çok yetenekler

—

### **ayrı bir sertifika doctype olmalı mı?**

**Ürün ve Şirket Sertifikaları**

* Hem PIM için hem de istoc için sertifikalar doc type olması lazım. Sertifika adı, veren kuruluş, tarih, bitiş tarihi, logosu, sertifika tipi (Ürün, şirket, sistem, yönetim). Ürün veya şirkete çoklu seçim yapabilmeli.  
* iso 9001(bu standartlara uygun üretim yapıyoruz), halal certificate, başka neler varsa, bu sertifikaların bulunduğu database github’dan bulunmalı. sertifikayı kütüphanemizden seçmeli, bizde var demeli. sertifika referans numrası, sorgulama ekranı, doğrulaması, sağlaması, nasıl olmalı?    
* [https://verified.alibaba.com/supplier/report?aliId=2217238160044](https://verified.alibaba.com/supplier/report?aliId=2217238160044)  gibi.  
* sertifikayı kim verdi? SGS verdi.   
* sertifikayı alıcı ve satıcı profiline de bağlamalıyız.

**Onaylı Satıcı**

* Great Doers danışmanlık yerinde tespit ve resmi belgelerle (Noterleri de kullanabiliriz)  
* 

—

**Ürün İzleme ve Denetleme Hizmeti**

[https://inspection.alibaba.com/?spm=a2700.shop\_cp.0.0.790a41ebPmCZT9\&tracelog=footer\_inspection](https://inspection.alibaba.com/?spm=a2700.shop_cp.0.0.790a41ebPmCZT9&tracelog=footer_inspection) 

**Ürün izleme :**  Miktar kontrolü, Görsel kontrol (1 ürün), Ambalaj, sevkiyat işareti ve iç karton işaretleme kontrolleri (1 ürün)

 

Üretimle ilgili güncel bilgilere sahip olun.  
Sipariş gecikmesi riskini azaltın  
Gönderimden önce ürün detaylarını inceleyin.

Hizmet telefon, whatsapp, e-posta

**Ürün Denetleme :** Great Doers üretim denetleme hizmeti üretim tesislerini ziyaret eder ve ürünleri sipariş özelliklerine göre rastgele kontrol eder.

 

Ürünün uygunluğunu kontrol edin.  
Kalite sorunları riskini azaltın

**Muayene hizmetiyle ürünün/ürünlerin hangi yönleri kontrol edilir?**  
Ürün miktarı , Uygunluk (stil, renk, etiket, ambalaj ve sevkiyat işareti) , İşçilik (görünüm ve temel işlevler) , İşlevsellik (ürün kategorinize göre genel işlevlerin ve uygulamaların yerinde test edilmesi) , Sözleşme kapsamındaki ürün kalitesi (Ticaret Güvencesi sözleşme kalite gerekliliklerine göre yerinde kontrol/test)

—

**Lojistik Hizmeti**

Lojistik Firmaları, Ambarlar, Kargo Firmaları, Nakliyeciler

[https://sale.alibaba.com/p/logistics\_market.html?spm=a2700.shop\_cp.0.0.790a41ebPmCZT9\&wx\_navbar\_transparent=true\&path=/p/logistics\_market.html\&ncms\_spm=a27aq.28305390\&prefetchKey=met\&wx\_xpage=true\&from=btnNav](https://sale.alibaba.com/p/logistics_market.html?spm=a2700.shop_cp.0.0.790a41ebPmCZT9&wx_navbar_transparent=true&path=/p/logistics_market.html&ncms_spm=a27aq.28305390&prefetchKey=met&wx_xpage=true&from=btnNav)

ihracat yapanlar için **CONSIGMENT NOTE** ve  **PACKING LIST** oluşturma

—

**FRONT END**

**Satıcı Mağazası ve Resmi Marka Sayfası**

* Ürün kategorileri, kampanyalar, öne çıkanlar, çok satanlar, satıcı veya marka hakkında, sertifikalar, firma ya da marka profili (teknik bilgiler vs), puanlama ve yorumlar, mesaj bırakma ve chat, İletişim Bilgileri, Yetkili isim (login olmadan bu bilgileri göremesin)  
* Satıcı profil bilgileri [https://globalsources.com](https://globalsources.com) ’da iyi  
* [https://sinovotec.manufacturer.globalsources.com/company-profile\_6008848026848.htm](https://sinovotec.manufacturer.globalsources.com/company-profile_6008848026848.htm)  
*    
* [https://verified.alibaba.com/supplier/report?aliId=2214697679669](https://verified.alibaba.com/supplier/report?aliId=2214697679669)  
* [https://cnandeliwelding.en.alibaba.com/company\_profile.html?spm=a2700.shop\_index.81.18.2e1841ebiW14NO](https://cnandeliwelding.en.alibaba.com/company_profile.html?spm=a2700.shop_index.81.18.2e1841ebiW14NO)  
* Satıcı video, 360 derece gezinme,   
* [https://sinovotec.manufacturer.globalsources.com/company-profile\_6008848026848.htm](https://sinovotec.manufacturer.globalsources.com/company-profile_6008848026848.htm)   
*   
* Instagram mantığında marka ve satıcı sosyal medya sayfası (facebook groups, telegram groups, sosyal ticaret ağları).    
* satıcı sayfasında Bilgi doğruluk işareti, denetlemeler  
* Satıcı kendi kategorilerini oluşturmalı ve ürünü o kategoriyi de bağlamalı. (ss)  
* Satıcı kendi sayfasını tasarlayabilmeli. (page builder)  
* Alıcı ve mağaza yetkili kişileri profil sayfası  
* Kullanıcı login olduğunda default adresi lokasyon olarak gelsin. Ürün gezerken bu lokasyona göre teslimat bilgilendirmesi olacak.  
* Kullanıcı (alıcı/satıcı) şikayetleri yönetimi (help desk \-\> vaka \-\> task \-\> proje)  
* En Çok Satan Top100 ürün (Filtreler: Kategori, ülke, şehir,  çok değerlendirilenler, en popülerler, en iyi değerlendirilenler) [https://sale.alibaba.com/p/dviiav4th/index.html?spm=a27aq.29918103.4207392620.1.159e50dfQSZ5Rp\&wx\_navbar\_transparent=true\&path=/p/dviiav4th/index.html\&categoryIds=518\&rankTypeId=7\&rankCountryId=global\&trafficsource=hometool](https://sale.alibaba.com/p/dviiav4th/index.html?spm=a27aq.29918103.4207392620.1.159e50dfQSZ5Rp&wx_navbar_transparent=true&path=/p/dviiav4th/index.html&categoryIds=518&rankTypeId=7&rankCountryId=global&trafficsource=hometool)    
* 

[https://tr.globy.com/market-promo?utm\_source=google\&utm\_medium=cpc\&utm\_campaign=\&utm\_adgroup=\&gad\_source=1\&gad\_campaignid=22685668517\&gbraid=0AAAAA-5mtmthOtn\_2UrOjOA66ePRt-mzy\&gclid=CjwKCAiAvaLLBhBFEiwAYCNTf8nawWfb4XMpK1G6WQglYadi6XnlkSMBfBNGoBjWzdyNObnp0FkRTBoCdu4QAvD\_BwE](https://tr.globy.com/market-promo?utm_source=google&utm_medium=cpc&utm_campaign=&utm_adgroup=&gad_source=1&gad_campaignid=22685668517&gbraid=0AAAAA-5mtmthOtn_2UrOjOA66ePRt-mzy&gclid=CjwKCAiAvaLLBhBFEiwAYCNTf8nawWfb4XMpK1G6WQglYadi6XnlkSMBfBNGoBjWzdyNObnp0FkRTBoCdu4QAvD_BwE) 

Navlun hesaplama

[https://tr.globy.com/freight-calculator](https://tr.globy.com/freight-calculator)

[https://www.searates.com/logistics-explorer/?utm\_source=chatgpt.com](https://www.searates.com/logistics-explorer/?utm_source=chatgpt.com)

---

Yükleme Hesaplama [https://globy.com/load-calculator](https://globy.com/load-calculator) 

—

webservice ile çekebilirsek, Navlun hizmeti veren yerlerin online canlı verilerini çekebilirsek, harika olur.

—

 

**İSTOÇ FRAPPE**

**İzinli İletişim Merkezi**

KVKK uyumlu İzinli İletişim modülü yapalım. İletişim kanalları(web siteleri, iletişim konular) iletişim yöntemi(cep telefonu, eposta) 

**Sözleşme Merkezi (/app/terms-and-conditions)**

İstoç, great doers, jobiers tüm şirket ve projeler için merkezi bir sözleşme merkezi yapalım.

**\----**

**Satıcı Profili**

* Satıcı profili oluşturduğunda erpnexte supplier oluşturuyor

**Ürün** 

* Ürün onaylayınca item oluşturuyor  
* Ürün birim seti  
* Miktarlı indirim (birim belirterek),  
* attribute

*   
* 

**B2B Hizmet ve avantajlar**

* Müşteri temsilcisi  
* Kargo indirimi  
* Premium satıcı ürünlerinde doğruluk ve teslimat güvencesi  
* Satınalma danışmanlığı

**Satıcı Etiketleri (gamification) rozetler(ribbon components).**

* Premium Satıcı ()  
* Onaylı satıcı  
* X Yıllık firma (kuruluş yılından çıkararak buluruz)  
* Üretici, Distribütör, Toptanı, Perakendeci, Ticaret Danışmanı  
* X kategorinde en çok satan ürünü var  
* Kapalı alan m2 ve toplam çalışan sayısı  
* ürün özelleştirme yapan satıcı

* 

 

 

 

---

---

---

---

---

---

---

---

---

---

---

---

---

---

---

---

[Thoptan.com](http://Thoptan.com),  özel bir iş ortağı olarak; [istoc.com](http://istoc.com) sitesinde, aşağıdakileri yapab,iliyor olacak. 

**TOPLU SATINALMA**

Thoptan toplu ürün alım başlatacak. Örneğin Thoptan marka 100m hotmelt Koli bandı. Ürünün detaylı teknik bilgileri olacak. En düşük fiyatı olacak. 29,50 TL – 35,00 TL. Minimum sipariş 50 koli olsun.

* Firmalar ne kadar alacaklarını ve periyodunu belirtecekler. Örneğin 100 koli aylık/ 3aylık/tek seferlik gibi. Açıklama alanı olmalı. Periyoduna göre tekrar katılması için hatırlatma yapılacak.  
* Eğer İlan içerisinde birden fazla ürün varsa seçerek yapacak.  
* Ürün detayı, olabilecek en düşük fiyatı görünecek  
* Kaç katılımcı olduğu  
* ne kadar alıma ulaştığı   
* Şuan hangi kademede olduğu  
* Teslimat sıralaması  
* Satınalımına göre indirim oranı yansıtılacak.   
* Üreticiler thoptana toplu satış için başvurabilecekler  
* Üretici ile toplu alım kademeleri ve bu kademede özel fiyatı verecek.  
* Thoptan buna göre karlılığını koyup toplu alım için ilan çıkacak  
* Thoptan üretici bulmak için de ihale mantığında satın alma ilanı çıkacak. Üreticiler fiyat verecek.   
* Toplu alım miktarı kademelere ulaştıkça, alıcılara şuan bu fiyata düştü diyecek.  
* Hem yurtiçi hem yurt dışı alımlar için olacak. 

Örnek Fiyat Kademesi

1\. Kademe	500 – 1000 koli arası en düşük 31,11 TL – en yüksek 35,00 TL.  
2\. Kademe	1000 – 5000 koli arası en düşük 29,92 TL – en yüksek 34,00 TL.  
3\. Kademe	3000 – 5000 koli arası en düşük 27,64 TL – en yüksek 33,50 TL.  
4\. Kademe	5000 – 10.000 koli arası en düşük 27,48 TL – en yüksek 31,80 TL.  
5\. Kademe	10.000 Koli ve üstü en düşük 25,02 TL – en yüksek 29,50 TL.

Bu ilana katılması için minimum sipariş miktarı 50 Koli olsun.

X Alıcı 50 Koli talep etsin.  
Y Alıcı 600 Koli talep etsin.  
Z Alıcı 3350 Koli talep etsin.

İlan süresi dolduğunda alınan toplam talep 4000 koli olsun. Buna göre fiyat kademesi 3\.

| K | Miktar | Birim | Miktar | Birim | Maliyet | Karlılık | Fiyat | Karlılık Eşiği | Fiyat Eşiği |
| :---: | ----: | :---- | ----: | :---- | ----: | ----: | ----: | ----: | ----: |
| 1 | 500 | Koli | 24.000 | Adet | 28,00 TL | 25 | 35,00 TL | 11,11 | 31,11 TL |
| 2 | 1.000 | Koli | 48.000 | Adet | 27,20 TL | 25 | 34,00 TL | 10 | 29,92 TL |
| 3 | 3.000 | Koli | 144.000 | Adet | 26,80 TL | 25 | 33,50 TL | 10 | 27,64 TL |
| 4 | 5.000 | Koli | 240.000 | Adet | 25,44 TL | 25 | 31,80 TL | 8 | 27,48 TL |
| 5 | 10.000 | Koli | 480.000 | Adet | 23,60 TL | 25 | 29,50 TL | 6 | 25,02 TL |

**Model B — Proportion-Based Reward (Katkı-oranlı ödül, önerilen gelişmiş)**

* **Mantık (önerilen):** İlan kapandığında toplam T belirlenir; ona karşılık gelen **taban fiyat** P\_T (total-tier price) belirlenir. Katkı oranı s\_i \= q\_i / T olan alıcıya, katkı oranına göre ilave bir indirim uygulanır — ancak indirim satıcının minimum kabul edilebilir fiyatının (veya en iyi fiyat P\_best) altına düşürülmez. İndirim büyüklüğü konfigüre edilebilen bir parametreyle (örn. α veya s\_ref) kontrol edilir.  
* **Parametreler:**  
  * P\_T \= fiyat kademesinden toplam talebe gelen “taban fiyat”.  
  * P\_best \= en iyi (en düşük) fiyat (genellikle en yüksek kademe fiyatı).  
  * s\_i \= q\_i / T \= alıcı i'nin katkı oranı.  
  * s\_ref \= tam indirim (%100) almak için gereken katkı eşiği (örn. 0.20 \= %20).  
  * α ∈ \[0,1\] \= indirim kuvveti (1 \= tam, 0 \= hiç). (α kullanılmazsa α=1 varsayılabilir)  
* **Formül (önerilen, lineer):**  
* f\_i \= min(1, s\_i / s\_ref)     \# katkı fonksiyonu (0..1)  
* P\_i \= max(P\_best, P\_T \- α \* f\_i \* (P\_T \- P\_best))  
* Pay\_i \= q\_i \* P\_i  
  * Eğer f\_i=1 alıcı tam potansiyel indirimini alır ve P\_i \= max(P\_best, P\_T \- α\*(P\_T-P\_best)).  
  * P\_i hiçbir zaman P\_best'in altına düşmez (floor).  
* **Alternatif (log veya kök ağırlıklı) f\_i fonksiyonu**: f\_i \= sqrt(s\_i / s\_ref) veya log(1 \+ k\*s\_i). Bu daha yumuşak/sert ödül eğrileri verir.  
* **Avantaj:** Büyük katkı yapan alıcı ödüllendirilir; küçük alıcılar çok küçük indirim alır; satıcı esneklik sağlar.  
* **Dezavantaj:** Toplam geliri düşürebilir; satıcı için karlılık kontrolü gerek.

**Model B — Contribution-Based (önerilen parametreler ile)**

* Önerilen parametre: s\_ref \= 0.20 (yani %20 katkı tam indirim eşiği), α \= 1 (tam kuvvet)  
* Hesaplar:  
  * s\_X \= 50 / 4000 \= 0,0125  
  * s\_Y \= 600 / 4000 \= 0,15  
  * f\_X \= min(1, 0,0125 / 0,20) \= 0,0625  
  * f\_Y \= min(1, 0,15 / 0,20) \= 0,75  
  * Δ \= (P\_T \- P\_best) \= 33,50 − 29,50 \= 4,00 TL  
  * P\_X \= max(P\_best, 33,50 − 1 \* 0,0625 \* 4\) \= max(29,50, 33,50 − 0,25) \= 33,25 TL  
  * P\_Y \= max(29,50, 33,50 − 1 \* 0,75 \* 4\) \= max(29,50, 33,50 − 3,00) \= 30,50 TL  
  * **Geri kalan (varsayım):** diğer alıcılar için benzer hesaplar yapılır. Eğer diğer 3350 koliyi birçok küçük alıcı paylaşıyorsa her biri küçük f\_i alır; basitlik için kalan toplamı tek grup sayıp s\_rest \= 3350/4000 \= 0,8375 ⇒ f\_rest \= min(1, 0,8375/0,20) \= 1 → P\_rest \= max(29.5, 33.5 − 1\*1\*4) \= 29.5 TL — **(UYARI: bu örnek, kalan tüm talebin tek bir alıcı gibi davranması durumunda P\_rest=P\_best olur; gerçekte birden çok küçük alıcı olduğunda her biri düşük f\_i alır ve dolayısıyla P\_rest ortalaması daha yüksek olur.)**  
* **Basit varsayımla (hepsi tek grup kalanıymış gibi):**  
  * X pay \= 50 \* 33,25 \= 1.662,50 TL  
  * Y pay \= 600 \* 30,50 \= 18.300,00 TL  
  * Kalan pay \= 3350 \* 29,50 \= 98.825,00 TL  
  * **Toplam gelir:** 118.787,50 TL  
* **Yorum:** Bu dağılım satıcının toplam gelirini (118.787,50) epey düşürür vs uniform (134.000). Bu yüzden **satıcının karlılık kontrolü** (aşağıda) çok önemlidir — α, s\_ref ve P\_best ayarları satıcı tarafından sınırlandırılmalı.

**Not:** Gerçekte sistem tüm alıcıların bireysel P\_i'lerini hesaplar; örnek yukarıdaki şekilde "kalan=tek bir alıcı" varsayımı adil değil. Kalan 3350 adeti çok sayıda küçük alıcıya bölünmüşse P\_rest genellikle \> P\_best.

[image1]: <data:image/png;base64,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>