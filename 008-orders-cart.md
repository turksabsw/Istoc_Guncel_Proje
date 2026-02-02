# Task: Siparişler ve Sepet Yönetimi

## Özet

TR TradeHub pazaryeri platformu için sipariş ve sepet yönetimi altyapısının geliştirilmesi. Bu task, çoklu satıcı sepet desteği, satıcı bazlı ödeme bölme, sepet koruma mekanizması, abandoned cart takibi, bakiye sipariş yönetimi ve kısmi teslimat takibi gibi özellikleri kapsar.

## Bağlam

- **Modül:** Orders & Cart
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 005-catalog-listing-sku.md (ürün-stok ilişkisi), 007-catalog-media-assets.md (ürün görselleri)

## Kapsam

### Yapılacaklar

#### A. Çoklu Satıcı Sepet Yönetimi

- [ ] Sepetteki ürünleri satıcı bazlı gruplandırma (seller grouping)
- [ ] Sepet görünümünde satıcı bölümlerini ayrı gösterme
- [ ] Her satıcı için ayrı subtotal hesaplama
- [ ] Satıcı bazlı kargo hesaplaması altyapısı
- [ ] Sepet item'larına `seller` Link Field ekleme

#### B. Sepet Koruma ve TTL (Time-To-Live)

- [ ] Sepet koruma mekanizması (zamansal TTL)
- [ ] Sepet expiry süresi konfigürasyonu (Settings DocType)
- [ ] Scheduled job ile expired sepetleri temizleme
- [ ] Sepet expiry uyarı bildirimi (notification)
- [ ] Reserved stock tracking (sepetteki ürünler için geçici stok rezervasyonu)

#### C. Abandoned Cart (Terk Edilmiş Sepet)

- [ ] Abandoned cart tespiti ve işaretleme
- [ ] Abandoned cart tracking kayıtları
- [ ] E-posta bildirim şablonu (Cart Reminder)
- [ ] Scheduled job ile abandoned cart bildirimi gönderme
- [ ] Abandoned cart analiz raporu (dashboard widget)

#### D. Satıcı Bazlı Ödeme (Payment Splitting)

- [ ] Satıcı bazlı ödeme bölme mantığı
- [ ] Her satıcı için ayrı ödeme kaydı oluşturma
- [ ] Platform komisyonu kesintisi hesaplama
- [ ] Payment Split DocType (ödeme dağıtım kaydı)
- [ ] Satıcı hesabına aktarım takibi

#### E. Sipariş Akışı ve Fatura Oluşturma

- [ ] Order → Invoice create butonu (Sales Order → Sales Invoice)
- [ ] Tek tıkla fatura oluşturma akışı
- [ ] Sub Order (satıcı siparişi) → Invoice ilişkisi
- [ ] Fatura oluşturma validasyonları (stok, ödeme durumu)
- [ ] Toplu fatura oluşturma desteği

#### F. Bakiye Sipariş ve Kısmi Teslimat

- [ ] Bakiye sipariş takibi (pending delivery tracking)
- [ ] Kısmi teslimat durumu hesaplama
- [ ] Kalan miktar (remaining quantity) field'ı
- [ ] Yarım sevkiyat irsaliyesi desteği (Partial Delivery Note)
- [ ] Teslimat durumu güncelleme workflow'u
- [ ] Sipariş satırlarında delivered_qty vs ordered_qty tracking

#### G. Sipariş Durumu ve Workflow

- [ ] Sipariş durumu state machine (Draft → Confirmed → Processing → Shipped → Delivered)
- [ ] Sub Order durumu senkronizasyonu
- [ ] Durum değişikliği bildirimleri (alıcı ve satıcıya)
- [ ] Sipariş iptal akışı ve stok iadesi

### Kapsam Dışı

- Ödeme gateway entegrasyonu (012-payments-finance.md task'ında)
- Kargo firması entegrasyonu (013-logistics-shipping.md task'ında)
- Satıcı panel sipariş yönetimi arayüzü (010-seller-panel.md task'ında)
- Frontend sepet arayüzü widget'ları (020-frontend-ux.md task'ında)
- İade ve iade talebi yönetimi (ayrı task)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Cart` (Sepet - mevcut, güncelleme)
- `Cart Item` (Sepet Kalemi Child Table - mevcut, güncelleme)
- `Marketplace Order` (Pazaryeri Siparişi - mevcut, güncelleme)
- `Sub Order` (Alt Sipariş - mevcut, güncelleme)
- `Payment Split` (Ödeme Dağıtımı - yeni)
- `Abandoned Cart` (Terk Edilmiş Sepet - yeni)
- `Cart Settings` (Sepet Ayarları - yeni)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── cart/
│   │   │   ├── cart.json                    # seller grouping, expiry fields
│   │   │   └── cart.py                      # TTL logic, seller split
│   │   ├── cart_item/
│   │   │   └── cart_item.json               # seller link field
│   │   ├── marketplace_order/
│   │   │   ├── marketplace_order.json       # delivery tracking fields
│   │   │   └── marketplace_order.py         # invoice creation, status workflow
│   │   ├── sub_order/
│   │   │   ├── sub_order.json               # partial delivery fields
│   │   │   └── sub_order.py                 # delivery calculation
│   │   ├── payment_split/
│   │   │   ├── payment_split.json           # ödeme dağıtım DocType
│   │   │   └── payment_split.py             # komisyon hesaplama, ödeme dağıtım hooks
│   │   ├── abandoned_cart/
│   │   │   ├── abandoned_cart.json          # abandoned cart tracking
│   │   │   └── abandoned_cart.py            # notification logic
│   │   └── cart_settings/
│   │       ├── cart_settings.json           # TTL, notification settings
│   │       └── cart_settings.py             # validation hooks
│   ├── scheduled_jobs/
│   │   ├── cart_expiry_job.py               # sepet temizleme
│   │   └── abandoned_cart_reminder.py       # hatırlatma gönderimi
│   ├── api/
│   │   ├── cart_api.py                      # sepet işlemleri API
│   │   └── order_api.py                     # sipariş işlemleri API
│   └── notifications/
│       ├── cart_expiry_warning.json         # expiry uyarı şablonu
│       └── abandoned_cart_reminder.json     # abandoned cart şablonu
└── fixtures/
    └── cart_settings.json                   # varsayılan sepet ayarları
```

### Kabul Kriterleri

1. Sepetteki ürünler satıcı bazlı gruplandırılmalı (aynı satıcıya ait ürünler `Cart Item` child table'da `seller` Link Field ile işaretlenmeli ve API yanıtında satıcıya göre gruplandırılmalı)
2. Her satıcı grubu için ayrı subtotal hesaplanmalı (satıcının tüm ürün fiyatlarının toplamı ayrı alanda gösterilmeli)
3. Sepet belirli süre sonra otomatik olarak temizlenmeli (`Cart Settings.cart_expiry_hours` konfigürasyonuna göre - varsayılan 72 saat)
4. Sepet expiry öncesinde kullanıcıya uyarı bildirimi gönderilmeli (`Cart Settings.expiry_warning_hours` kadar süre önce - varsayılan 24 saat)
5. Abandoned cart tespit edilmeli (`Cart Settings.abandoned_threshold_hours` süre boyunca işlem yapılmayan sepetler - varsayılan 48 saat) ve e-posta hatırlatması gönderilmeli
6. Satıcı bazlı ödeme bölme mantığı çalışmalı (her satıcı için ayrı `Payment Split` kaydı oluşturulmalı ve satıcı tutarı ayrı hesaplanmalı)
7. Platform komisyonu otomatik hesaplanmalı (satıcı bazlı satış tutarı üzerinden komisyon oranı uygulanmalı ve `Payment Split` kaydında gösterilmeli)
8. Siparişten tek tıkla fatura oluşturulabilmeli (`Marketplace Order` formunda "Create Invoice" butonu ile `Sales Invoice` oluşturulmalı)
9. Kısmi teslimat yapılabilmeli ve kalan miktar takip edilebilmeli (`Sub Order` satırlarında `ordered_qty`, `delivered_qty` ve `remaining_qty` alanları güncel tutulmalı)
10. Yarım sevkiyat irsaliyesi oluşturulabilmeli (tam teslimat yapılmadan önce kısmi miktarlar için `Delivery Note` oluşturulabilmeli)
11. Sipariş durumu değişikliklerinde bildirim gönderilmeli (alıcı ve satıcıya e-posta/sistem bildirimi - Draft→Confirmed, Shipped, Delivered, Cancelled geçişlerinde)
12. Bakiye sipariş durumu doğru hesaplanmalı (`remaining_qty > 0` olan siparişler "Kısmi" olarak, `remaining_qty = 0` olanlar "Tamamlandı" olarak işaretlenmeli)

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (seller, order) |
| `Child Table` | DocType içinde tablo yapısı (Cart Item) |
| `Scheduled Job` | Zamanlanmış arka plan görevi |
| `Workflow` | Doküman durum geçişleri |
| `Notification` | Bildirim şablonu |
| `User Permission` | Kullanıcı bazlı veri filtreleme |
| `Report Builder` | Frappe rapor oluşturma aracı |
| `Server Script` | Sunucu tarafı Python hook'ları |
| `Computed Field` | Hesaplanan alan (delivery_status, total) |
| `Settings DocType` | Singleton konfigürasyon DocType'ı (Cart Settings) |

### Sipariş Durumu Akışı

```
┌──────────────────────────────────────────────────────────────────┐
│                    Marketplace Order Workflow                     │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│    ┌─────────┐    ┌───────────┐    ┌────────────┐    ┌─────────┐│
│    │  Draft  │───►│ Confirmed │───►│ Processing │───►│ Shipped ││
│    └─────────┘    └───────────┘    └────────────┘    └────┬────┘│
│         │              │                                  │     │
│         │              │                                  ▼     │
│         │              │                           ┌───────────┐│
│         │              │                           │ Delivered ││
│         │              │                           └───────────┘│
│         │              │                                        │
│         ▼              ▼                                        │
│    ┌───────────────────────────────────────┐                   │
│    │              Cancelled                 │                   │
│    └───────────────────────────────────────┘                   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### Satıcı Bazlı Sepet Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                              Cart                                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │ Seller A (Satıcı A)                                           │ │
│  ├───────────────────────────────────────────────────────────────┤ │
│  │  • Ürün 1 - 2 adet - ₺200                                     │ │
│  │  • Ürün 2 - 1 adet - ₺150                                     │ │
│  │  ─────────────────────────────────────────────                │ │
│  │  Subtotal: ₺350 | Kargo: ₺25                                  │ │
│  └───────────────────────────────────────────────────────────────┘ │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │ Seller B (Satıcı B)                                           │ │
│  ├───────────────────────────────────────────────────────────────┤ │
│  │  • Ürün 3 - 3 adet - ₺450                                     │ │
│  │  ─────────────────────────────────────────────                │ │
│  │  Subtotal: ₺450 | Kargo: ₺30                                  │ │
│  └───────────────────────────────────────────────────────────────┘ │
│                                                                     │
│  ═══════════════════════════════════════════════════════════════   │
│  TOPLAM: ₺855 (Ürün: ₺800 + Kargo: ₺55)                           │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Payment Split Örnek Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                         Payment Split                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Order: MKT-ORD-00123                                               │
│  Total Amount: ₺855                                                 │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Split Details                                                │   │
│  ├──────────────┬─────────┬───────────┬───────────┬───────────┤   │
│  │ Satıcı       │ Tutar   │ Komisyon  │ Kargo     │ Net Tutar │   │
│  ├──────────────┼─────────┼───────────┼───────────┼───────────┤   │
│  │ Seller A     │ ₺350    │ ₺35 (10%) │ ₺25       │ ₺340      │   │
│  │ Seller B     │ ₺450    │ ₺45 (10%) │ ₺30       │ ₺435      │   │
│  │ Platform     │ -       │ ₺80       │ -         │ ₺80       │   │
│  └──────────────┴─────────┴───────────┴───────────┴───────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Kısmi Teslimat Takibi

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Partial Delivery Tracking                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Sub Order: SUB-ORD-00456                                           │
│  Seller: Seller A                                                    │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │ Order Lines                                                    │ │
│  ├──────────────┬──────────┬───────────┬──────────┬─────────────┤ │
│  │ Ürün         │ Sipariş  │ Teslim    │ Kalan    │ Durum       │ │
│  ├──────────────┼──────────┼───────────┼──────────┼─────────────┤ │
│  │ Ürün 1       │ 10 adet  │ 6 adet    │ 4 adet   │ Kısmi       │ │
│  │ Ürün 2       │ 5 adet   │ 5 adet    │ 0 adet   │ Tamamlandı  │ │
│  │ Ürün 3       │ 8 adet   │ 0 adet    │ 8 adet   │ Bekliyor    │ │
│  └──────────────┴──────────┴───────────┴──────────┴─────────────┘ │
│                                                                     │
│  Overall Status: Kısmi Teslimat (48%)                               │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Cart Settings Konfigürasyonu

| Ayar | Varsayılan | Açıklama |
|------|------------|----------|
| `cart_expiry_hours` | 72 | Sepet TTL süresi (saat) |
| `expiry_warning_hours` | 24 | Expiry uyarısı (saat önce) |
| `abandoned_threshold_hours` | 48 | Abandoned cart eşiği |
| `enable_cart_reservation` | 0 | Stok rezervasyonu aktif mi |
| `reservation_duration_minutes` | 30 | Rezervasyon süresi |
| `enable_abandoned_notifications` | 1 | Abandoned cart bildirimi |
| `max_reminder_count` | 2 | Maksimum hatırlatma sayısı |

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 010-seller-panel.md (Satıcı sipariş yönetimi arayüzü)
- 012-payments-finance.md (Ödeme ve komisyon sistemi)
- 013-logistics-shipping.md (Kargo entegrasyonu)
- 020-frontend-ux.md (Sepet ve checkout arayüzü)

### Önerilen Uygulama Sırası

1. **Faz 1:** Cart Settings DocType ve TTL konfigürasyonu
2. **Faz 2:** Satıcı bazlı sepet gruplandırma ve seller Link Field
3. **Faz 3:** Sepet koruma scheduled job ve expiry mekanizması
4. **Faz 4:** Abandoned cart tracking ve bildirim sistemi
5. **Faz 5:** Payment Split DocType ve komisyon hesaplama
6. **Faz 6:** Order → Invoice create butonu ve akışı
7. **Faz 7:** Kısmi teslimat ve bakiye sipariş takibi
8. **Faz 8:** Sipariş durumu workflow ve bildirimler

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Ek Notlar (Satır 910-920):
  - Satır 910: Ürünler satıcı bazlı görüntülenmeli
  - Satır 912: Satıcı sepet sepet ödeme
  - Satır 914: Sepeti koruma (zamansal)
  - Satır 916: Create butonu (Sales Order → Sales Invoice mantığı)
  - Satır 918: Bakiye siparişi / kalan sipariş takibi
  - Satır 920: Yarım sevkiyat irsaliyesi

- İlgili tamamlanmış bölümler (referans için):
  - ~~Section #23: Sepet~~ (temel yapı mevcut)
  - ~~Section #24: Market Place Orders~~ (temel yapı mevcut)
  - ~~Section #25: Sub Order~~ (temel yapı mevcut)

### Güvenlik Notları

1. **Kullanıcı Doğrulama (Authentication)**
   - Sepet işlemlerinde kullanıcı authentication kontrolü zorunlu
   - Session tabanlı kullanıcı doğrulama tüm sepet API'lerinde yapılmalı

2. **Veri İzolasyonu (User Permission)**
   - Başka kullanıcının sepetine erişim engeli (`User Permission` ile filtreleme)
   - `Cart`, `Marketplace Order`, `Sub Order` DocType'larında kullanıcı bazlı veri izolasyonu

3. **Sunucu Tarafı Validasyon (Server-side Validation)**
   - Payment split manipülasyonuna karşı sunucu tarafı validasyon
   - Sepet tutarı ve ürün fiyatı değişikliklerine karşı backend kontrolü
   - Stok miktarı ve ürün durumu validasyonu sipariş öncesinde

4. **Yetkilendirme Kontrolleri (Authorization)**
   - Fatura oluşturma yetki kontrolü (satıcı veya admin rolü)
   - Sipariş durumu değişikliği yetkilendirme (state machine kuralları)
   - Sipariş iptal işlemi için uygun rol kontrolü

5. **Denetim İzi (Audit Trail)**
   - Sipariş durumu değişikliklerinde audit log kaydı
   - Payment split işlemlerinde değişiklik takibi
   - Fatura oluşturma ve iptal işlemlerinde kayıt tutma

6. **Rate Limiting (Scheduled Jobs)**
   - `cart_expiry_job.py` için günlük çalışma limiti
   - `abandoned_cart_reminder.py` için kullanıcı başına maksimum bildirim sayısı (`max_reminder_count`)
   - Toplu işlemlerde batch size kontrolü

---

*Task ID: 008*
*Kategori: Orders & Cart*
*Oluşturulma Tarihi: 2026-01-30*
