# Task: Lojistik ve Sevkiyat Yönetimi

## Özet

TR TradeHub pazaryeri platformu için lojistik ve sevkiyat altyapısının genişletilmesi. Bu task, kargo entegrasyonu, sevkiyat takibi, teslimat yönetimi, kargo firması API entegrasyonları ve gelişmiş shipping rules yapılandırmasını kapsar. Temel Marketplace Shipment ve Shipping Rule DocType'ları mevcut olup, bu task gelişmiş özelliklerin eklenmesine odaklanır.

## Bağlam

- **Modül:** Logistics & Shipping
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 003-address-location.md (adres hiyerarşisi), 008-orders-cart.md (sipariş ve kısmi teslimat), 009-seller-management.md (satıcı profili)

## Mevcut Durum

> **Not:** Temel Logistics & Shipping bileşenleri (Marketplace Shipment, Shipping Rule, Sevk Belgesi) daha önceki geliştirme fazlarında tamamlanmıştır. Bu task, mevcut altyapı üzerine gelişmiş özellikler eklemeye ve kargo firması entegrasyonlarına odaklanır.
>
> Kısmi teslimat (yarım sevkiyat irsaliyesi) özelliği 008-orders-cart.md task'ında ele alınmaktadır.

## Kapsam

### Yapılacaklar

#### A. Kargo Firması Entegrasyonları

- [ ] Kargo entegrasyon framework'ü oluşturma
- [ ] `Shipping Provider` DocType oluştur veya genişlet
  - `provider_name` Data field (Aras, Yurtiçi, MNG, PTT, Sürat)
  - `provider_code` Data field (API tanımlayıcı)
  - `api_endpoint` Data field
  - `api_key` Password field
  - `api_secret` Password field
  - `is_active` Checkbox field
  - `supported_services` Table field (standart, express, same-day)
  - `tracking_url_template` Data field
- [ ] Provider-specific API adapter'ları:
  - Aras Kargo API entegrasyonu
  - Yurtiçi Kargo API entegrasyonu
  - MNG Kargo API entegrasyonu
  - PTT Kargo API entegrasyonu
  - Sürat Kargo API entegrasyonu
- [ ] Otomatik kargo etiketi oluşturma
- [ ] Kargo barkod/AWB numarası alma

#### B. Sevkiyat Takip Sistemi

- [ ] Real-time tracking entegrasyonu
- [ ] `Shipment Tracking Event` Child Table
  - `event_date` Datetime field
  - `event_status` Select field (picked_up, in_transit, out_for_delivery, delivered, returned)
  - `location` Data field
  - `description` Text field
- [ ] Webhook endpoint for carrier callbacks
- [ ] Tracking durumu senkronizasyon scheduled job
- [ ] Teslimat bildirimleri (alıcıya SMS/e-posta)
- [ ] Gecikme uyarıları (satıcı ve alıcıya)

#### C. Gelişmiş Shipping Rules

- [ ] `Shipping Rule` DocType genişletme
  - Bölge bazlı kargo ücreti (il/ilçe)
  - Ağırlık bazlı kademelendirme
  - Hacimsel ağırlık hesaplama (desi)
  - Kategori bazlı kargo kuralları
  - Ücretsiz kargo eşiği
  - Satıcı bazlı kargo politikaları
- [ ] `Shipping Zone` DocType oluştur
  - `zone_name` Data field
  - `zone_code` Data field
  - `countries` Table field (Country link)
  - `cities` Table field (City link)
  - `base_rate` Currency field
  - `per_kg_rate` Currency field
- [ ] Çoklu teslimat adresi desteği
- [ ] Kargo hesaplayıcı API endpoint

#### D. Teslimat Yönetimi

- [ ] `Delivery Note` genişletme (Marketplace bağlamında)
- [ ] Teslimat onayı workflow'u
  - Kargo teslim aldı
  - Transfer merkezinde
  - Dağıtıma çıktı
  - Teslim edildi
  - İade edildi
- [ ] Teslimat kanıtı (POD - Proof of Delivery)
  - Alıcı imzası
  - Teslimat fotoğrafı
  - GPS koordinatı
- [ ] Teslimat sorunları kaydı
  - Adres bulunamadı
  - Alıcı yerinde değil
  - Reddedildi
  - Hasarlı teslimat

#### E. İade Sevkiyatı

- [ ] İade kargo etiketi oluşturma
- [ ] İade sevkiyat takibi
- [ ] İade alındı onayı workflow'u
- [ ] İade kargo ücreti politikaları
  - Alıcı ödemeli
  - Satıcı ödemeli
  - Platform ödemeli (hatalı ürün)

#### F. Sevkiyat Dashboard ve Raporlama

- [ ] Logistics Dashboard widget'ları:
  - Bekleyen sevkiyatlar
  - Bugün gönderilen
  - Teslim edilen (günlük/haftalık)
  - Geciken sevkiyatlar
  - İade oranı
- [ ] Sevkiyat performans raporu
- [ ] Kargo firması performans karşılaştırması
- [ ] Ortalama teslimat süresi raporu
- [ ] Bölgesel teslimat analizi

#### G. Seller Shipping Ayarları

- [ ] `Seller Shipping Settings` DocType
  - `seller` Link field
  - `default_provider` Link field (Shipping Provider'a)
  - `handling_time_days` Int field (hazırlık süresi)
  - `shipping_origin_address` Link field (Address'e)
  - `free_shipping_threshold` Currency field
  - `offer_express_shipping` Checkbox field
  - `express_surcharge` Currency field
- [ ] Satıcı bazlı kargo politikası tanımlama
- [ ] Satıcı panelinden kargo ayarları yönetimi

### Kapsam Dışı

- Kısmi teslimat (yarım sevkiyat irsaliyesi) - 008-orders-cart.md task'ında
- Sipariş oluşturma ve sepet - 008-orders-cart.md task'ında
- Ödeme ve komisyon hesaplama - 012-payments-finance.md task'ında
- Kendi filosu ile teslimat (self-delivery fleet management)
- Uluslararası kargo ve gümrük işlemleri
- Soğuk zincir lojistik

## Teknik Detaylar

### Etkilenen DocType'lar

- `Shipping Provider` (Kargo Firması - yeni veya genişletme)
- `Shipping Zone` (Kargo Bölgesi - yeni)
- `Shipment Tracking Event` (Sevkiyat Takip Olayı - yeni, Child Table)
- `Marketplace Shipment` (Pazaryeri Sevkiyatı - mevcut, güncelleme)
- `Shipping Rule` (Kargo Kuralı - mevcut, güncelleme)
- `Delivery Note` (Sevk Belgesi - mevcut, güncelleme)
- `Seller Shipping Settings` (Satıcı Kargo Ayarları - yeni)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── shipping_provider/
│   │   │   ├── shipping_provider.json        # DocType tanımı
│   │   │   └── shipping_provider.py          # API entegrasyon logic
│   │   ├── shipping_zone/
│   │   │   ├── shipping_zone.json            # DocType tanımı
│   │   │   └── shipping_zone.py              # bölge hesaplama
│   │   ├── marketplace_shipment/
│   │   │   ├── marketplace_shipment.json     # tracking fields ekleme
│   │   │   └── marketplace_shipment.py       # tracking logic
│   │   ├── shipping_rule/
│   │   │   └── shipping_rule.json            # genişletilmiş kurallar
│   │   ├── seller_shipping_settings/
│   │   │   ├── seller_shipping_settings.json # DocType tanımı
│   │   │   └── seller_shipping_settings.py   # varsayılan değerler
│   │   └── delivery_note/
│   │       └── delivery_note.py              # marketplace hooks
│   ├── integrations/
│   │   ├── shipping/
│   │   │   ├── __init__.py
│   │   │   ├── base_provider.py              # abstract base class
│   │   │   ├── aras_kargo.py                 # Aras API adapter
│   │   │   ├── yurtici_kargo.py              # Yurtiçi API adapter
│   │   │   ├── mng_kargo.py                  # MNG API adapter
│   │   │   ├── ptt_kargo.py                  # PTT API adapter
│   │   │   └── surat_kargo.py                # Sürat API adapter
│   │   └── shipping_utils.py                 # ortak yardımcı fonksiyonlar
│   ├── scheduled_jobs/
│   │   ├── sync_shipment_tracking.py         # tracking senkronizasyonu
│   │   └── check_delayed_shipments.py        # gecikme kontrolü
│   ├── api/
│   │   ├── shipping_api.py                   # kargo hesaplama API
│   │   ├── tracking_api.py                   # takip sorgu API
│   │   └── shipping_webhook.py               # carrier webhook handler
│   ├── report/
│   │   ├── shipment_performance_report/
│   │   │   └── shipment_performance_report.json
│   │   ├── carrier_comparison_report/
│   │   │   └── carrier_comparison_report.json
│   │   └── delivery_time_analysis/
│   │       └── delivery_time_analysis.json
│   └── notifications/
│       ├── shipment_dispatched.json          # gönderildi bildirimi
│       ├── out_for_delivery.json             # dağıtımda bildirimi
│       ├── shipment_delivered.json           # teslim edildi bildirimi
│       └── shipment_delayed.json             # gecikme uyarısı
└── fixtures/
    ├── shipping_provider.json                # varsayılan kargo firmaları
    └── shipping_zone.json                    # Türkiye bölgeleri
```

### Kabul Kriterleri

1. En az bir kargo firması API entegrasyonu çalışır durumda olmalı
2. Kargo etiketi otomatik oluşturulabilmeli
3. Sevkiyat takip numarası kargo firmasından alınabilmeli
4. Real-time tracking bilgisi güncellenebilmeli
5. Bölge ve ağırlık bazlı kargo ücreti hesaplanabilmeli
6. Ücretsiz kargo eşiği çalışmalı
7. Teslimat durumu değişikliklerinde bildirim gönderilmeli
8. Satıcı kendi kargo ayarlarını yönetebilmeli
9. Logistics dashboard doğru metrikleri göstermeli
10. İade kargo etiketi oluşturulabilmeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (shipping_provider, seller) |
| `Child Table` | DocType içinde tablo yapısı (Tracking Events) |
| `Password Field` | Şifrelenmiş veri alanı (API credentials) |
| `Scheduled Job` | Zamanlanmış arka plan görevi (tracking sync) |
| `Webhook` | Harici servislerden callback alma endpoint'i |
| `Fixture` | Varsayılan veri yükleme (providers, zones) |

### Kargo Entegrasyon Mimarisi

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Shipping Integration Architecture                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────────┐                                                 │
│  │  TR TradeHub   │                                                 │
│  │   Platform     │                                                 │
│  └───────┬────────┘                                                 │
│          │                                                          │
│          ▼                                                          │
│  ┌────────────────────────────────────────────────────────────────┐│
│  │              Base Shipping Provider (Abstract)                  ││
│  ├────────────────────────────────────────────────────────────────┤│
│  │  + create_shipment()                                           ││
│  │  + get_label()                                                 ││
│  │  + track_shipment()                                            ││
│  │  + cancel_shipment()                                           ││
│  │  + calculate_rate()                                            ││
│  └────────────────────────────────────────────────────────────────┘│
│          │                                                          │
│          ├──────────────────────────────────────────────────┐      │
│          │              │              │              │      │      │
│          ▼              ▼              ▼              ▼      ▼      │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌─────────┐  ┌─────┐│
│  │   Aras    │  │  Yurtiçi  │  │    MNG    │  │   PTT   │  │Sürat││
│  │   Kargo   │  │   Kargo   │  │   Kargo   │  │  Kargo  │  │Kargo││
│  └───────────┘  └───────────┘  └───────────┘  └─────────┘  └─────┘│
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Sevkiyat Durumu Akışı

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Shipment Status Flow                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│    ┌─────────┐    ┌───────────┐    ┌────────────┐    ┌───────────┐ │
│    │ Created │───►│ Picked Up │───►│ In Transit │───►│Out for    │ │
│    └─────────┘    └───────────┘    └────────────┘    │ Delivery  │ │
│                                                       └─────┬─────┘ │
│                                                             │       │
│                                                             ▼       │
│                                                      ┌───────────┐  │
│                                                      │ Delivered │  │
│                                                      └───────────┘  │
│                                                             │       │
│                                          ┌──────────────────┤       │
│                                          ▼                  ▼       │
│                                   ┌───────────┐      ┌───────────┐  │
│                                   │ Returned  │      │ Completed │  │
│                                   └───────────┘      └───────────┘  │
│                                                                     │
│  Bildirimler:                                                       │
│  • Picked Up: "Siparişiniz kargoya verildi" (SMS + E-posta)         │
│  • In Transit: Tracking link paylaşımı                              │
│  • Out for Delivery: "Siparişiniz bugün teslim edilecek"            │
│  • Delivered: "Siparişiniz teslim edildi" + Değerlendirme daveti   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Kargo Ücreti Hesaplama Formülü

```python
def calculate_shipping_cost(origin, destination, weight, dimensions, seller=None):
    """
    Kargo ücreti hesaplama.
    Returns: shipping_cost
    """
    # Desi (hacimsel ağırlık) hesapla
    volumetric_weight = (dimensions.length * dimensions.width * dimensions.height) / 3000

    # Gerçek ve desi ağırlıktan büyük olanı al
    chargeable_weight = max(weight, volumetric_weight)

    # Bölge belirle
    zone = get_shipping_zone(origin, destination)

    # Temel ücret
    base_cost = zone.base_rate + (zone.per_kg_rate * chargeable_weight)

    # Satıcı ücretsiz kargo eşiği kontrolü
    if seller:
        settings = get_seller_shipping_settings(seller)
        if settings.free_shipping_threshold and order_total >= settings.free_shipping_threshold:
            return 0

    # Platform ücretsiz kargo kampanyası kontrolü
    if is_free_shipping_campaign_active():
        return 0

    return base_cost
```

### Türkiye Kargo Bölgeleri (Varsayılan)

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Turkey Shipping Zones                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Zone 1: Marmara (İstanbul, Kocaeli, Bursa, Sakarya...)            │
│  ├── Base Rate: ₺25                                                 │
│  └── Per KG: ₺2                                                     │
│                                                                     │
│  Zone 2: Ege + İç Anadolu (İzmir, Ankara, Eskişehir...)            │
│  ├── Base Rate: ₺30                                                 │
│  └── Per KG: ₺2.5                                                   │
│                                                                     │
│  Zone 3: Akdeniz + Karadeniz (Antalya, Trabzon, Samsun...)         │
│  ├── Base Rate: ₺35                                                 │
│  └── Per KG: ₺3                                                     │
│                                                                     │
│  Zone 4: Doğu Anadolu + Güneydoğu (Erzurum, Diyarbakır...)         │
│  ├── Base Rate: ₺45                                                 │
│  └── Per KG: ₺4                                                     │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Kargo Firması API Özellikleri

| Firma | Etiketi | Tracking | Rate Calc | Webhook |
|-------|---------|----------|-----------|---------|
| Aras Kargo | ✅ | ✅ | ✅ | ✅ |
| Yurtiçi Kargo | ✅ | ✅ | ✅ | ❌ |
| MNG Kargo | ✅ | ✅ | ✅ | ✅ |
| PTT Kargo | ✅ | ✅ | ❌ | ❌ |
| Sürat Kargo | ✅ | ✅ | ✅ | ✅ |

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "hourly": [
        "tr_trade_hub.scheduled_jobs.sync_shipment_tracking.sync_active_shipments"
    ],
    "daily": [
        "tr_trade_hub.scheduled_jobs.check_delayed_shipments.check_and_notify"
    ]
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 008-orders-cart.md (Sipariş kargo durumu takibi)
- 010-seller-panel.md (Satıcı kargo yönetimi arayüzü)
- 018-integrations.md (Harici servis entegrasyonları)
- 020-frontend-ux.md (Kargo takip arayüzü)

### Önerilen Uygulama Sırası

1. **Faz 1:** Shipping Provider DocType ve temel yapı
2. **Faz 2:** Shipping Zone DocType ve bölge tanımları
3. **Faz 3:** İlk kargo firması API entegrasyonu (Aras)
4. **Faz 4:** Sevkiyat tracking sistemi
5. **Faz 5:** Gelişmiş Shipping Rules (ağırlık/bölge bazlı)
6. **Faz 6:** Seller Shipping Settings DocType
7. **Faz 7:** Diğer kargo firması entegrasyonları
8. **Faz 8:** İade sevkiyat sistemi
9. **Faz 9:** Dashboard ve raporlama
10. **Faz 10:** Bildirimler ve webhook'lar

### Kaynak Backlog Referansları

Bu task aşağıdaki tamamlanmış ve gelecekte genişletilebilecek BIG TRADE HUB.md bölümlerini referans alır:

- ~~Section #21: Market Place Shipment~~ (Temel yapı tamamlanmış)
- ~~Section #22: Shipping Rule~~ (Temel yapı tamamlanmış)
- ~~Section #26: Sevk Belgesi~~ (Temel yapı tamamlanmış)

Gelecek geliştirmeler için:
- Kargo firması API entegrasyonları
- Real-time tracking
- Gelişmiş bölge/ağırlık bazlı ücretlendirme
- Satıcı bazlı kargo ayarları

### Güvenlik Notları

- Kargo firması API credential'ları encrypted password field'da saklanmalı
- API key'ler ortam değişkenlerinden okunmalı (production)
- Webhook endpoint'leri signature verification ile korunmalı
- Tracking bilgisi sadece ilgili alıcı/satıcıya gösterilmeli
- Rate limiting for public shipping calculator API
- Audit log for shipment status changes

---

*Task ID: 013*
*Kategori: Logistics & Shipping*
*Oluşturulma Tarihi: 2026-01-30*
