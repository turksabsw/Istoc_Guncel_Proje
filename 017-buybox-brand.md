# Task: BuyBox & Marka Yönetimi - Marka Sahipliği ve Satıcı Yetkilendirme

## Özet

TR TradeHub pazaryeri platformu için BuyBox (satın alma kutusu) algoritması ve marka yönetimi sisteminin oluşturulması. Bu task, Brand DocType ile marka kayıt ve onay süreçlerini, Authorized Seller mekanizması ile yetkili satıcı kontrolünü, BuyBox algoritması ile aynı ürünü satan satıcılar arasından kazanan seçimini ve tüm bu sistemlerin entegrasyonunu kapsar.

## Bağlam

- **Modül:** BuyBox & Brand
- **Öncelik:** low
- **Tahmini Karmaşıklık:** complex
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 005-catalog-listing-sku.md (SKU yapısı), 006-catalog-attributes-variants.md (varyantlar), 009-seller-management.md (satıcı metrikleri)

## Kapsam

### Yapılacaklar

#### A. Brand DocType

- [ ] `Brand` DocType oluştur (marka yönetimi için)
- [ ] `brand_name` Data field ekle (marka adı)
- [ ] `brand_code` Data field ekle (benzersiz marka kodu, slug formatı)
- [ ] `brand_logo` Attach Image field ekle (marka logosu)
- [ ] `description` Text Editor field ekle (marka açıklaması)
- [ ] `website` Data field ekle (marka web sitesi URL)
- [ ] `brand_owner` Link field ekle (Seller/Company DocType'a referans)
- [ ] `ownership_type` Select field ekle (owned, licensed, authorized_reseller)
- [ ] `registration_status` Select field ekle (pending, approved, rejected, suspended)
- [ ] `registration_date` Date field ekle (kayıt tarihi)
- [ ] `approval_date` Date field ekle (onay tarihi)
- [ ] `approved_by` Link field ekle (User - onaylayan admin)
- [ ] `rejection_reason` Small Text field ekle (red nedeni)
- [ ] `is_verified` Checkbox field ekle (doğrulanmış marka)
- [ ] `trademark_document` Attach field ekle (marka tescil belgesi)

#### B. Marka Tescili Onay Workflow

- [ ] Marka başvuru form oluştur (Seller tarafından doldurulur)
- [ ] Workflow State oluştur: Draft → Pending → Under Review → Approved/Rejected
- [ ] Süper admin onay mekanizması
- [ ] Onay bildirimi (satıcıya email/notification)
- [ ] Red bildirimi (sebep ile birlikte)
- [ ] Onay sonrası marka aktifleştirme
- [ ] Marka askıya alma mekanizması (suspend)

#### C. Authorized Seller (Yetkili Satıcı) Sistemi

- [ ] `Brand Authorized Seller` Child Table oluştur
- [ ] Child Table field'ları tanımla:
  - `seller` - Link field (Seller DocType'a referans)
  - `authorization_type` - Select (exclusive, non_exclusive, regional)
  - `authorization_start_date` - Date (yetki başlangıç tarihi)
  - `authorization_end_date` - Date (yetki bitiş tarihi, opsiyonel)
  - `is_active` - Checkbox (yetki aktif/pasif)
  - `territory` - Link (Territory - bölgesel yetki için)
  - `notes` - Small Text (ek notlar)
- [ ] Whitelist mekanizması (izin verilen satıcılar)
- [ ] Blacklist mekanizması (engellenen satıcılar)
- [ ] Yetki iptal etme fonksiyonu
- [ ] Yetki süresi dolduğunda otomatik deaktif

#### D. Satıcı Başvuru ve Yetkilendirme

- [ ] `Brand Authorization Request` DocType oluştur
- [ ] Satıcının marka satış yetkisi başvurusu
- [ ] Başvuru workflow: Submitted → Pending → Approved/Rejected
- [ ] Marka sahibine başvuru bildirimi
- [ ] Marka sahibi onay/red mekanizması
- [ ] Onaylanan başvurunun Authorized Seller listesine eklenmesi
- [ ] Başvuru geçmişi takibi

#### E. BuyBox Algoritması

- [ ] `BuyBox Config` DocType oluştur (BuyBox konfigürasyonu)
- [ ] Skor kriterleri ve ağırlıkları tanımla:
  - `price_weight` - Percent (fiyat ağırlığı, varsayılan: %35)
  - `stock_weight` - Percent (stok durumu ağırlığı, varsayılan: %20)
  - `seller_rating_weight` - Percent (satıcı puanı ağırlığı, varsayılan: %25)
  - `delivery_time_weight` - Percent (teslimat süresi ağırlığı, varsayılan: %15)
  - `return_rate_weight` - Percent (iade oranı ters ağırlığı, varsayılan: %5)
- [ ] Toplam ağırlık validasyonu (= %100)
- [ ] Kategori bazlı BuyBox konfigürasyonu (opsiyonel)

#### F. BuyBox Skor Hesaplama

- [ ] BuyBox skor hesaplama server script'i oluştur
- [ ] Fiyat skoru: En düşük fiyat = 100, oransal azalma
- [ ] Stok skoru: Stokta var = 100, yok = 0, düşük stok = 50
- [ ] Satıcı puan skoru: Seller Metrics'ten alınır (0-100)
- [ ] Teslimat süresi skoru: En hızlı = 100, oransal azalma
- [ ] İade oranı skoru: Düşük iade = yüksek puan (100 - iade%)
- [ ] Ağırlıklı toplam hesaplama
- [ ] Skor normalizasyonu

#### G. BuyBox Kazanan Seçimi

- [ ] Aynı SKU için tüm aktif satıcı tekliflerini çek
- [ ] Her satıcı için BuyBox skoru hesapla
- [ ] En yüksek skorlu satıcıyı kazanan olarak belirle
- [ ] Eşit skor durumunda rotation (adil dağılım) mekanizması
- [ ] BuyBox kazanan cache'leme (performans için)
- [ ] Kazanan değişikliğinde güncelleme

#### H. BuyBox Görünümü ve Entegrasyon

- [ ] Ürün sayfasında BuyBox görüntüleme
- [ ] Kazanan satıcı bilgileri (ad, puan, fiyat, teslimat)
- [ ] "Diğer Satıcılar" listesi (alternatif teklifler)
- [ ] BuyBox kazanan vurgulama (UI highlight)
- [ ] Sepete ekle butonu BuyBox kazananına yönlendirme
- [ ] BuyBox olmayan ürünlerde (tek satıcı) direkt gösterim

#### I. Satış Yetkisi Kontrolleri

- [ ] Ürün ekleme sırasında marka yetki kontrolü
- [ ] Yetkisiz satıcı için ürün ekleme engelleme
- [ ] Yetkisiz satıcı uyarı mesajı
- [ ] Marka sahibine yetkisiz ürün ekleme denemesi bildirimi
- [ ] Toplu ürün yüklemede marka yetki validasyonu
- [ ] API endpoint'lerinde yetki kontrolü

#### J. Bildirimler ve Raporlama

- [ ] Marka onay/red bildirimi
- [ ] Yetki başvurusu bildirimi (marka sahibine)
- [ ] Yetki onay/red bildirimi (satıcıya)
- [ ] Yetki süresi dolmadan uyarı bildirimi
- [ ] BuyBox kazanan değişikliği bildirimi (satıcıya)
- [ ] Marka satış raporu
- [ ] BuyBox performans raporu

### Kapsam Dışı

- Satıcı profil yönetimi (002-core-architecture.md ve 009-seller-management.md)
- SKU ve Listing yapısı (005-catalog-listing-sku.md)
- Varyant yönetimi (006-catalog-attributes-variants.md)
- Satıcı metrikleri hesaplama (009-seller-management.md)
- Frontend ürün sayfası tasarımı (020-frontend-ux.md)
- Fiyatlandırma stratejileri

## Teknik Detaylar

### Etkilenen DocType'lar

- `Brand` (Marka - yeni)
- `Brand Authorized Seller` (Yetkili Satıcı Child Table - yeni)
- `Brand Authorization Request` (Marka Yetki Başvurusu - yeni)
- `BuyBox Config` (BuyBox Konfigürasyonu - yeni)
- `BuyBox Score Log` (BuyBox Skor Geçmişi - yeni, opsiyonel)
- `Seller` (Satıcı - mevcut, güncelleme: brand ilişkileri)
- `Listing` (İlan - mevcut, güncelleme: buybox_winner field)
- `SKU` (Stok Birimi - mevcut, güncelleme: brand link)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── brand/
│   │   │   ├── brand.json                        # DocType tanımı
│   │   │   ├── brand.py                          # validation, workflow hooks
│   │   │   └── brand.js                          # client-side logic
│   │   ├── brand_authorized_seller/
│   │   │   └── brand_authorized_seller.json      # Child Table tanımı
│   │   ├── brand_authorization_request/
│   │   │   ├── brand_authorization_request.json  # DocType tanımı
│   │   │   └── brand_authorization_request.py    # başvuru logic
│   │   ├── buybox_config/
│   │   │   ├── buybox_config.json                # DocType tanımı
│   │   │   └── buybox_config.py                  # validasyon
│   │   ├── listing/
│   │   │   └── listing.json                      # buybox_winner field ekleme
│   │   └── sku/
│   │       └── sku.json                          # brand link ekleme
│   ├── buybox/
│   │   ├── buybox_calculator.py                  # skor hesaplama algoritması
│   │   ├── buybox_winner.py                      # kazanan seçimi logic
│   │   └── buybox_rotation.py                    # eşit skor rotation
│   ├── brand/
│   │   ├── brand_authorization.py                # yetkilendirme logic
│   │   └── brand_validation.py                   # yetki kontrolleri
│   ├── api/
│   │   ├── brand_api.py                          # marka API'leri
│   │   └── buybox_api.py                         # BuyBox API'leri
│   ├── scheduled_jobs/
│   │   ├── update_buybox_winners.py              # BuyBox güncelleme job
│   │   └── expire_authorizations.py              # yetki süresi kontrol job
│   ├── report/
│   │   ├── brand_sales_report/
│   │   │   └── brand_sales_report.json           # marka satış raporu
│   │   └── buybox_performance_report/
│   │       └── buybox_performance_report.json    # BuyBox performans raporu
│   └── hooks.py                                  # event hooks, scheduler
└── fixtures/
    └── buybox_config.json                        # varsayılan BuyBox ayarları
```

### Kabul Kriterleri

1. Brand DocType oluşturulabilmeli ve marka kaydedilebilmeli
2. Marka tescili süper admin onayından geçmeli
3. Marka sahibi yetkili satıcı ekleyebilmeli ve çıkarabilmeli
4. Satıcı marka yetki başvurusu yapabilmeli
5. Yetkisiz satıcı o markayı satamamalı (ürün ekleme engeli)
6. BuyBox skoru doğru hesaplanabilmeli (formüle uygun)
7. BuyBox kazananı en yüksek skorlu satıcı olmalı
8. Eşit skor durumunda rotation çalışmalı
9. BuyBox konfigürasyonu admin tarafından değiştirilebilmeli
10. Ürün sayfasında BuyBox kazananı görüntülenmeli
11. Diğer satıcı teklifleri listelenebilmeli
12. Yetki süresi dolduğunda otomatik deaktif olmalı
13. Bildirimler doğru alıcılara gitmeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (seller, brand) |
| `Child Table` | DocType içinde tablo yapısı (Authorized Seller) |
| `Workflow State` | Belge durumu (pending, approved, rejected) |
| `Scheduled Job` | Zamanlanmış arka plan görevi |
| `Server Script` | Sunucu tarafı Python logic (skor hesaplama) |
| `User Permission` | Kullanıcı bazlı veri filtreleme |
| `Attach Image` | Görsel dosya ekleme (logo) |

### BuyBox Skor Hesaplama Formülü

```python
def calculate_buybox_score(listing, seller, config):
    """
    BuyBox skoru hesaplama.
    Toplam: 100 puan
    """
    weights = {
        'price': config.price_weight / 100,           # varsayılan: 0.35
        'stock': config.stock_weight / 100,           # varsayılan: 0.20
        'seller_rating': config.seller_rating_weight / 100,  # varsayılan: 0.25
        'delivery_time': config.delivery_time_weight / 100,  # varsayılan: 0.15
        'return_rate': config.return_rate_weight / 100       # varsayılan: 0.05
    }

    score = 0

    # Fiyat skoru (en düşük fiyat = 100)
    min_price = get_min_price_for_sku(listing.sku)
    if min_price > 0:
        price_score = (min_price / listing.price) * 100
        price_score = min(price_score, 100)  # max 100
    else:
        price_score = 100
    score += price_score * weights['price']

    # Stok skoru
    if listing.stock_qty > 10:
        stock_score = 100
    elif listing.stock_qty > 0:
        stock_score = 50
    else:
        stock_score = 0
    score += stock_score * weights['stock']

    # Satıcı puan skoru (Seller Metrics'ten)
    seller_metrics = get_seller_metrics(seller)
    seller_rating_score = seller_metrics.performance_score or 50
    score += seller_rating_score * weights['seller_rating']

    # Teslimat süresi skoru
    min_delivery = get_min_delivery_time_for_sku(listing.sku)
    if min_delivery > 0:
        delivery_score = (min_delivery / listing.delivery_days) * 100
        delivery_score = min(delivery_score, 100)
    else:
        delivery_score = 100
    score += delivery_score * weights['delivery_time']

    # İade oranı skoru (düşük iade = yüksek puan)
    return_rate_score = 100 - (seller_metrics.return_rate or 0)
    score += return_rate_score * weights['return_rate']

    return round(score, 2)
```

### BuyBox Rotation Mekanizması

```
┌─────────────────────────────────────────────────────────────────────┐
│                      BuyBox Rotation Logic                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Eşit Skor Senaryosu (Adil Dağılım):                                │
│                                                                     │
│  SKU: PHONE-001                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Satıcı        │ Skor  │ Son Kazanma  │ Kazanma Sayısı      │   │
│  ├───────────────┼───────┼──────────────┼─────────────────────┤   │
│  │ Seller A      │ 85.5  │ 2026-01-29   │ 45                  │   │
│  │ Seller B      │ 85.5  │ 2026-01-28   │ 42                  │   │
│  │ Seller C      │ 85.5  │ 2026-01-30   │ 48                  │   │
│  └───────────────┴───────┴──────────────┴─────────────────────┘   │
│                                                                     │
│  Rotation Algoritması:                                              │
│  1. Eşit skorlu satıcıları filtrele                                │
│  2. En az kazanma sayısına sahip satıcıyı seç                      │
│  3. Eşit kazanma sayısında, en eski kazanma tarihli satıcıyı seç   │
│                                                                     │
│  Sonuç: Seller B kazanır (en az kazanma sayısı: 42)                │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Brand Authorization Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Brand Authorization Flow                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                     MARKA SAHİBİ                             │   │
│  │                   (Brand Owner)                              │   │
│  │                                                              │   │
│  │  ┌───────────────┐    Onay Bekliyor    ┌───────────────┐    │   │
│  │  │ Marka Kaydı   │ ──────────────────► │ Süper Admin   │    │   │
│  │  │ (Draft)       │                     │ Onayı         │    │   │
│  │  └───────────────┘                     └───────┬───────┘    │   │
│  │                                                │             │   │
│  │                                    Onaylandı   │             │   │
│  │                                                ▼             │   │
│  │  ┌───────────────────────────────────────────────────────┐  │   │
│  │  │                  AKTİF MARKA                           │  │   │
│  │  │  • Whitelist: Yetkili satıcılar eklenebilir           │  │   │
│  │  │  • Blacklist: Engellenmiş satıcılar                   │  │   │
│  │  └───────────────────────────────────────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                       SATICI                                 │   │
│  │                     (Seller)                                 │   │
│  │                                                              │   │
│  │  ┌───────────────┐    Başvuru     ┌───────────────┐         │   │
│  │  │ Yetki         │ ─────────────► │ Marka Sahibi  │         │   │
│  │  │ Başvurusu     │                │ Değerlendirme │         │   │
│  │  └───────────────┘                └───────┬───────┘         │   │
│  │                                           │                  │   │
│  │                               Onaylandı/  │  Reddedildi     │   │
│  │                                           ▼                  │   │
│  │  ┌───────────────────────────────────────────────────────┐  │   │
│  │  │ ONAYLANDI: Whitelist'e eklenir, ürün ekleyebilir      │  │   │
│  │  │ REDDEDİLDİ: Ürün ekleme engeli, bildirim gönderilir   │  │   │
│  │  └───────────────────────────────────────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### BuyBox Görünüm Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Ürün Sayfası - BuyBox                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                                                              │   │
│  │  [Ürün Resmi]     Samsung Galaxy S24 Ultra                   │   │
│  │                   256GB - Siyah                              │   │
│  │                                                              │   │
│  │  ┌───────────────────────────────────────────────────────┐  │   │
│  │  │ 🏆 BUYBOX KAZANANI                                     │  │   │
│  │  ├───────────────────────────────────────────────────────┤  │   │
│  │  │                                                        │  │   │
│  │  │  Satıcı: ABC Elektronik                    ⭐ 4.8      │  │   │
│  │  │  Fiyat:  ₺54,999.00                                   │  │   │
│  │  │  Kargo:  Ücretsiz - 2-3 iş günü                       │  │   │
│  │  │  Stok:   ✓ Stokta (25+)                               │  │   │
│  │  │                                                        │  │   │
│  │  │  [████████ SEPETE EKLE ████████]                       │  │   │
│  │  │                                                        │  │   │
│  │  └───────────────────────────────────────────────────────┘  │   │
│  │                                                              │   │
│  │  ┌───────────────────────────────────────────────────────┐  │   │
│  │  │ 📋 Diğer Satıcılar (3)                       [Tümünü Gör] │   │
│  │  ├───────────────────────────────────────────────────────┤  │   │
│  │  │ XYZ Market      ⭐ 4.5   ₺55,250   3-5 gün   [Seç]     │  │   │
│  │  │ TechStore       ⭐ 4.7   ₺55,500   2-3 gün   [Seç]     │  │   │
│  │  │ ElektroZone     ⭐ 4.3   ₺54,800   5-7 gün   [Seç]     │  │   │
│  │  └───────────────────────────────────────────────────────┘  │   │
│  │                                                              │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "hourly": [
        "tr_trade_hub.scheduled_jobs.update_buybox_winners.recalculate_all"
    ],
    "daily": [
        "tr_trade_hub.scheduled_jobs.expire_authorizations.check_expiry"
    ],
    "cron": {
        # Her 15 dakikada bir BuyBox güncelleme (yüksek hacimli siteler için)
        "*/15 * * * *": [
            "tr_trade_hub.scheduled_jobs.update_buybox_winners.recalculate_changed"
        ]
    }
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 020-frontend-ux.md (Ürün sayfasında BuyBox görünümü)

Bu task aşağıdaki task'lardan bağımlıdır:

- 002-core-architecture.md (Seller-Organization ilişkileri)
- 005-catalog-listing-sku.md (Listing ve SKU yapısı)
- 006-catalog-attributes-variants.md (Varyant yapısı)
- 009-seller-management.md (Seller Metrics - performans skoru için)

### Önerilen Uygulama Sırası

1. **Faz 1:** Brand DocType oluşturma (temel yapı)
2. **Faz 2:** Marka tescili onay workflow'u
3. **Faz 3:** Brand Authorized Seller Child Table
4. **Faz 4:** Brand Authorization Request DocType ve başvuru süreci
5. **Faz 5:** Satış yetkisi kontrolleri (ürün ekleme validasyonu)
6. **Faz 6:** BuyBox Config DocType ve konfigürasyon
7. **Faz 7:** BuyBox skor hesaplama algoritması
8. **Faz 8:** BuyBox kazanan seçimi ve rotation
9. **Faz 9:** BuyBox cache ve scheduled güncelleme
10. **Faz 10:** Bildirimler ve raporlama

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #41 Pazaryeri ve Marka Sahibi Ürünleri (Buy Box):
  - BuyBox mantığı
  - BuyBox kazanan satıcı seçimi
  - BuyBox kriterleri (fiyat, stok, puan)
  - BuyBox rotation

- Section #42 Marka Sahipliği:
  - Authorized Seller listesi
  - Satıcı engelleme (Blacklist)
  - Satıcı izin verme (Whitelist)

- Ek Notlar (Satır 890-900):
  - Marka DocType oluşturma
  - Marka sahipliği (ownership)
  - Marka tescili süper admin onayı
  - Satış yetkisi kontrolü
  - Marka sahibi satıcı kontrolü

### Güvenlik Notları

- Marka tescili sadece süper admin tarafından onaylanabilmeli
- Marka sahibi sadece kendi markasının yetkili satıcılarını yönetebilmeli
- Satıcı sadece yetkili olduğu markaların ürünlerini ekleyebilmeli
- BuyBox konfigürasyonu sadece admin tarafından değiştirilebilmeli
- BuyBox skor manipülasyonuna karşı audit trail
- API endpoint'lerinde yetki kontrolü zorunlu
- Marka tescil belgesi güvenli depolanmalı

### Edge Case'ler

1. **Tek Satıcı:** SKU için tek satıcı varsa BuyBox hesaplaması yapılmaz, direkt gösterilir
2. **Stoksuz Kazanan:** BuyBox kazananının stoğu biterse, sonraki en yüksek skorluya geçiş
3. **Yetki Süresi:** Yetki süresi dolmadan 7 gün önce uyarı bildirimi
4. **Marka Sahipliği Devri:** Marka sahipliği değişirse tüm yetkiler korunur
5. **Eşit Skor:** Tam eşit skor durumunda rotation algoritması devreye girer
6. **Fiyat Sıfır:** Fiyatı 0 olan listing'ler BuyBox hesaplamasına dahil edilmez

---

*Task ID: 017*
*Kategori: BuyBox & Brand*
*Oluşturulma Tarihi: 2026-01-30*
