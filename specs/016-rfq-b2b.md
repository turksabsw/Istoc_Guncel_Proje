# Task: RFQ ve B2B - Teklif Talebi, Toptan Satınalma ve B2B Ticaret Platformu

## Özet

TR TradeHub pazaryeri platformu için RFQ (Request for Quotation - Teklif Talebi) ve B2B ticaret altyapısının oluşturulması. Bu task, RFQ sistemi (teklif talebi oluşturma ve yönetimi), RFQ Quote (satıcı teklifi), açık/kapalı teklif şekilleri, toptan satınalma platformu, paket bazlı teklif görüntüleme sınırlaması, teklif karşılaştırma ve en iyi teklif seçimi (award) işlevlerini kapsar.

## Bağlam

- **Modül:** RFQ & B2B
- **Öncelik:** low
- **Tahmini Karmaşıklık:** complex
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 009-seller-management.md (satıcı profili), 011-buyer-management.md (alıcı profili), 012-payments-finance.md (abonelik paketleri)

## Kapsam

### Yapılacaklar

#### A. Marketplace RFQ (Teklif Talebi) DocType

- [ ] `Marketplace RFQ` DocType oluştur
- [ ] `rfq_title` Data field ekle (talep başlığı)
- [ ] `rfq_number` Data field ekle (otomatik sıra numarası: RFQ-2024-00001)
- [ ] `buyer` Link field ekle (Buyer DocType'a)
- [ ] `buyer_company` Link field ekle (Company DocType'a)
- [ ] `rfq_type` Select field ekle (open_bid, sealed_bid)
  - open_bid: Açık teklif - tüm teklifler görünür
  - sealed_bid: Kapalı mektup - teklifler deadline sonrası açılır
- [ ] `description` Text Editor field ekle (detaylı talep açıklaması)
- [ ] `category` Link field ekle (Marketplace Category'ye)
- [ ] `quantity` Float field ekle (talep edilen miktar)
- [ ] `uom` Link field ekle (UOM DocType'a - birim)
- [ ] `target_price` Currency field ekle (hedef fiyat - opsiyonel)
- [ ] `budget_range_min` Currency field ekle (bütçe alt sınır)
- [ ] `budget_range_max` Currency field ekle (bütçe üst sınır)
- [ ] `deadline` Datetime field ekle (teklif son tarihi)
- [ ] `valid_until` Date field ekle (talebin geçerlilik süresi)
- [ ] `delivery_location` Link field ekle (Address DocType'a)
- [ ] `delivery_date` Date field ekle (istenen teslim tarihi)
- [ ] `status` Select field ekle (draft, published, active, evaluation, awarded, closed, cancelled)
- [ ] `published_date` Datetime field ekle
- [ ] `visibility` Select field ekle (public, invited_only, category_sellers)
- [ ] `minimum_seller_rating` Float field ekle (minimum satıcı puanı)
- [ ] `requires_samples` Checkbox field ekle (numune gerekli mi)
- [ ] `sample_details` Text field ekle
- [ ] `payment_terms` Text field ekle (ödeme koşulları)
- [ ] `additional_requirements` Text Editor field ekle (ek gereksinimler)
- [ ] `attachments` Attach field ekle (ek dosyalar)
- [ ] `total_quotes_received` Int field ekle (readonly - toplam teklif sayısı)
- [ ] `awarded_quote` Link field ekle (RFQ Quote - kazanan teklif)
- [ ] `awarded_date` Datetime field ekle
- [ ] `cancellation_reason` Text field ekle

#### B. RFQ Item (Talep Kalemleri) Child Table

- [ ] `RFQ Item` Child Table DocType oluştur
- [ ] `item_name` Data field ekle (kalem adı)
- [ ] `item_code` Link field ekle (Item/SKU DocType'a - opsiyonel)
- [ ] `description` Text field ekle
- [ ] `quantity` Float field ekle
- [ ] `uom` Link field ekle (UOM DocType'a)
- [ ] `target_rate` Currency field ekle (hedef birim fiyat)
- [ ] `specifications` Text field ekle (teknik özellikler)
- [ ] `brand_preference` Data field ekle (marka tercihi - opsiyonel)
- [ ] `alternative_accepted` Checkbox field ekle (alternatif kabul edilir mi)
- [ ] `delivery_date` Date field ekle (kalem bazlı teslim tarihi)
- [ ] `notes` Text field ekle

#### C. RFQ Quote (Satıcı Teklifi) DocType

- [ ] `RFQ Quote` DocType oluştur
- [ ] `quote_number` Data field ekle (otomatik sıra numarası: QT-2024-00001)
- [ ] `rfq` Link field ekle (Marketplace RFQ'ya)
- [ ] `seller` Link field ekle (Seller DocType'a)
- [ ] `seller_company` Link field ekle (Company DocType'a)
- [ ] `submission_date` Datetime field ekle
- [ ] `status` Select field ekle (draft, submitted, under_review, shortlisted, accepted, rejected, withdrawn)
- [ ] `total_amount` Currency field ekle (toplam teklif tutarı)
- [ ] `currency` Link field ekle (Currency DocType'a)
- [ ] `validity_days` Int field ekle (teklif geçerlilik süresi - gün)
- [ ] `valid_until` Date field ekle
- [ ] `lead_time_days` Int field ekle (teslim süresi - gün)
- [ ] `delivery_date` Date field ekle (teslim tarihi)
- [ ] `payment_terms` Text field ekle (ödeme koşulları)
- [ ] `warranty_terms` Text field ekle (garanti koşulları)
- [ ] `shipping_terms` Select field ekle (ex_works, fob, cif, dap, ddp)
- [ ] `shipping_cost` Currency field ekle (nakliye maliyeti)
- [ ] `notes` Text Editor field ekle (teklif notları)
- [ ] `attachments` Attach field ekle (teklif belgeleri)
- [ ] `is_visible` Checkbox field ekle (kapalı teklifte görünürlük kontrolü)
- [ ] `rejection_reason` Text field ekle
- [ ] `seller_rating_at_submission` Float field ekle (teklif anındaki satıcı puanı)

#### D. Quote Item (Teklif Kalemleri) Child Table

- [ ] `Quote Item` Child Table DocType oluştur
- [ ] `rfq_item` Link field ekle (RFQ Item'a referans)
- [ ] `item_name` Data field ekle
- [ ] `item_code` Link field ekle (Item/SKU DocType'a)
- [ ] `description` Text field ekle
- [ ] `quantity` Float field ekle (teklif edilen miktar)
- [ ] `uom` Link field ekle (UOM DocType'a)
- [ ] `rate` Currency field ekle (birim fiyat)
- [ ] `amount` Currency field ekle (toplam tutar)
- [ ] `discount_percentage` Percent field ekle (indirim yüzdesi)
- [ ] `net_rate` Currency field ekle (net birim fiyat)
- [ ] `net_amount` Currency field ekle (net toplam)
- [ ] `brand` Data field ekle (teklif edilen marka)
- [ ] `model` Data field ekle (model/ürün kodu)
- [ ] `specifications` Text field ekle (teknik özellikler)
- [ ] `lead_time_days` Int field ekle (kalem bazlı teslim süresi)
- [ ] `notes` Text field ekle

#### E. RFQ Visibility Control (Paket Bazlı Görünürlük)

- [ ] `RFQ View Limit` DocType oluştur
- [ ] `subscription_plan` Link field ekle (Subscription Plan'a)
- [ ] `daily_rfq_view_limit` Int field ekle (günlük RFQ görüntüleme limiti)
- [ ] `daily_quote_submit_limit` Int field ekle (günlük teklif gönderme limiti)
- [ ] `can_view_buyer_details` Checkbox field ekle (alıcı detayı görme yetkisi)
- [ ] `can_view_competing_quotes` Checkbox field ekle (rakip teklifleri görme)
- [ ] `priority_notification` Checkbox field ekle (öncelikli bildirim)
- [ ] `featured_quote` Checkbox field ekle (öne çıkan teklif hakkı)
- [ ] Varsayılan view limit fixture'ları:
  - Basic: 5 RFQ/gün, 3 teklif/gün
  - Pro: 20 RFQ/gün, 10 teklif/gün
  - Enterprise: Sınırsız

#### F. RFQ View Log (Görüntüleme Takibi)

- [ ] `RFQ View Log` DocType oluştur
- [ ] `rfq` Link field ekle
- [ ] `seller` Link field ekle
- [ ] `view_date` Datetime field ekle
- [ ] `view_count` Int field ekle (aynı gün kaç kez)
- [ ] `subscription_plan` Link field ekle (görüntüleme anındaki paket)
- [ ] `is_within_limit` Checkbox field ekle
- [ ] Günlük görüntüleme sayacı logic
- [ ] Limit aşımı kontrolü

#### G. Blurred/Teaser View (Kısıtlı Görünüm)

- [ ] Non-subscriber için RFQ teaser view
- [ ] Başlık ve kategori görünür
- [ ] Detaylar (quantity, budget, deadline) blurred
- [ ] "Premium üyelik ile tam görüntüleme" CTA
- [ ] `get_rfq_teaser()` API method
- [ ] `check_view_permission()` permission kontrolü

#### H. Wholesale Purchase Request (Toptan Satınalma Talebi) DocType

- [ ] `Wholesale Purchase Request` DocType oluştur
- [ ] `request_title` Data field ekle
- [ ] `request_number` Data field ekle (otomatik: WPR-2024-00001)
- [ ] `buyer` Link field ekle (Buyer DocType'a)
- [ ] `buyer_company` Link field ekle (Company DocType'a)
- [ ] `request_type` Select field ekle (bulk_purchase, tender, reverse_auction)
- [ ] `category` Link field ekle (Marketplace Category'ye)
- [ ] `description` Text Editor field ekle
- [ ] `total_budget` Currency field ekle
- [ ] `deadline` Datetime field ekle
- [ ] `minimum_quantity` Float field ekle (minimum sipariş miktarı)
- [ ] `status` Select field ekle (draft, open, evaluation, awarded, completed, cancelled)
- [ ] `visibility` Select field ekle (public, invited, category_only)
- [ ] `requires_certification` Checkbox field ekle (sertifika gerekli mi)
- [ ] `required_certifications` Multi Select field ekle (Certificate Type'a)
- [ ] `delivery_terms` Text field ekle
- [ ] `payment_terms` Text field ekle
- [ ] `evaluation_criteria` Text Editor field ekle (değerlendirme kriterleri)

#### I. Wholesale Offer (Toptan Teklif) DocType

- [ ] `Wholesale Offer` DocType oluştur
- [ ] `offer_number` Data field ekle (otomatik: WO-2024-00001)
- [ ] `purchase_request` Link field ekle (Wholesale Purchase Request'e)
- [ ] `seller` Link field ekle (Seller DocType'a)
- [ ] `seller_company` Link field ekle (Company DocType'a)
- [ ] `offer_type` Select field ekle (fixed_price, tiered_pricing, negotiable)
- [ ] `total_amount` Currency field ekle
- [ ] `unit_price` Currency field ekle
- [ ] `minimum_order_quantity` Float field ekle (MOQ)
- [ ] `maximum_capacity` Float field ekle (maksimum arz kapasitesi)
- [ ] `lead_time_days` Int field ekle
- [ ] `submission_date` Datetime field ekle
- [ ] `status` Select field ekle (draft, submitted, under_review, shortlisted, accepted, rejected)
- [ ] `validity_days` Int field ekle
- [ ] `certifications` Link field ekle (Certificate'a - multi)
- [ ] `company_profile` Text field ekle
- [ ] `past_experience` Text field ekle (benzer projeler)
- [ ] `attachments` Attach field ekle
- [ ] `notes` Text Editor field ekle

#### J. Tiered Pricing (Kademeli Fiyatlama) Child Table

- [ ] `Tiered Price` Child Table DocType oluştur
- [ ] `min_quantity` Float field ekle (minimum miktar)
- [ ] `max_quantity` Float field ekle (maksimum miktar)
- [ ] `unit_price` Currency field ekle (birim fiyat)
- [ ] `discount_percentage` Percent field ekle
- [ ] `notes` Text field ekle

#### K. Quote Comparison (Teklif Karşılaştırma)

- [ ] `Quote Comparison` Report/Tool oluştur
- [ ] RFQ'ya gelen teklifleri yan yana karşılaştırma
- [ ] Karşılaştırma kriterleri:
  - Toplam fiyat
  - Birim fiyatlar
  - Teslim süresi
  - Ödeme koşulları
  - Satıcı puanı
  - Garanti süreleri
- [ ] Sıralama ve filtreleme
- [ ] Karşılaştırma tablosu export (PDF/Excel)
- [ ] En iyi teklif önerisi (recommendation)
- [ ] Weighted scoring sistemi

#### L. Award Process (Teklif Kabul Süreci)

- [ ] Teklif seçme (award) workflow'u
- [ ] `award_quote()` method:
  - RFQ status → awarded
  - Quote status → accepted
  - Diğer teklifler → rejected
  - Kazanan satıcıya bildirim
  - Diğer satıcılara red bildirimi
- [ ] Satınalma siparişi oluşturma (Purchase Order link)
- [ ] Award geçmişi takibi
- [ ] Award iptal/değiştirme süreci

#### M. RFQ Workflow

- [ ] RFQ yaşam döngüsü workflow'u:
  ```
  Draft → Published → Active → Evaluation → Awarded/Closed/Cancelled
  ```
- [ ] Durum geçiş kuralları:
  - Draft → Published: Zorunlu alanlar dolu
  - Published → Active: En az 1 teklif alındı
  - Active → Evaluation: Deadline geçti
  - Evaluation → Awarded: Teklif seçildi
  - Evaluation → Closed: Uygun teklif yok
- [ ] Otomatik durum geçişleri (deadline bazlı)
- [ ] Manual durum geçişleri (admin)

#### N. Sealed Bid (Kapalı Teklif) Özel İşlemleri

- [ ] Sealed bid tekliflerini gizli tutma:
  - Deadline öncesi teklifler görünmez
  - Sadece teklif sayısı görünür
  - Deadline sonrası otomatik açılma
- [ ] `reveal_sealed_quotes()` scheduled job
- [ ] Sealed bid teklif karşılaştırması (deadline sonrası)
- [ ] Manipulation koruması (teklif değişikliği loglanır)
- [ ] Timestamp ve hash ile teklif bütünlüğü

#### O. Invited Sellers (Davetli Satıcılar)

- [ ] `RFQ Invited Seller` Child Table DocType oluştur
- [ ] `seller` Link field ekle
- [ ] `invitation_date` Datetime field ekle
- [ ] `invitation_status` Select field ekle (pending, accepted, declined)
- [ ] `response_date` Datetime field ekle
- [ ] `notes` Text field ekle
- [ ] Davet e-postası gönderme
- [ ] Kabul/red tracking

#### P. Dashboard ve Raporlama

- [ ] RFQ Dashboard widget'ları:
  - Aktif RFQ'lar
  - Bekleyen teklifler
  - Bu ayki award edilen talepler
  - Ortalama teklif sayısı/RFQ
  - Toplam işlem hacmi
- [ ] RFQ Status Report
- [ ] Quote Analysis Report
- [ ] Seller Performance Report (RFQ bazlı)
- [ ] Category-wise RFQ Report
- [ ] Lead Time Analysis Report
- [ ] Award Rate Report

#### Q. Bildirimler

- [ ] Yeni RFQ yayınlandı bildirimi (kategori satıcılarına)
- [ ] RFQ'ya davet bildirimi
- [ ] Yeni teklif alındı bildirimi (alıcıya)
- [ ] Teklif deadline hatırlatması
- [ ] Teklif kabul/red bildirimi
- [ ] RFQ iptal bildirimi
- [ ] Günlük RFQ özeti (kategori satıcılarına)
- [ ] Quote shortlisted bildirimi
- [ ] Award bildirimi

#### R. API Endpoints

- [ ] `create_rfq()` - RFQ oluşturma API
- [ ] `publish_rfq()` - RFQ yayınlama API
- [ ] `get_rfq_list()` - RFQ listesi (satıcı için, paket kontrolü ile)
- [ ] `get_rfq_detail()` - RFQ detay (paket kontrolü ile)
- [ ] `submit_quote()` - Teklif gönderme API
- [ ] `update_quote()` - Teklif güncelleme (deadline öncesi)
- [ ] `withdraw_quote()` - Teklif geri çekme
- [ ] `get_my_quotes()` - Satıcının teklifleri
- [ ] `compare_quotes()` - Teklif karşılaştırma API
- [ ] `award_quote()` - Teklif kabul API
- [ ] `get_rfq_analytics()` - RFQ analitik verileri

### Kapsam Dışı

- E-ihale entegrasyonu (EKAP vb.)
- Elektronik imza entegrasyonu
- Uluslararası ticaret belgeleri (L/C, akreditif)
- Gümrük işlemleri entegrasyonu
- ERP satınalma modülü tam entegrasyonu (ilk fazda basic link)
- Real-time bidding (açık artırma) - farklı bir task olabilir
- AI destekli teklif analizi

## Teknik Detaylar

### Etkilenen DocType'lar

- `Marketplace RFQ` (Teklif Talebi - yeni)
- `RFQ Item` (Talep Kalemleri - yeni, child table)
- `RFQ Quote` (Satıcı Teklifi - yeni)
- `Quote Item` (Teklif Kalemleri - yeni, child table)
- `RFQ View Limit` (Görüntüleme Limiti - yeni)
- `RFQ View Log` (Görüntüleme Logu - yeni)
- `RFQ Invited Seller` (Davetli Satıcılar - yeni, child table)
- `Wholesale Purchase Request` (Toptan Satınalma Talebi - yeni)
- `Wholesale Offer` (Toptan Teklif - yeni)
- `Tiered Price` (Kademeli Fiyat - yeni, child table)
- `Seller` (Satıcı - mevcut, güncelleme: rfq_stats linkler)
- `Buyer` (Alıcı - mevcut, güncelleme: rfq_stats linkler)
- `Subscription Plan` (Abonelik Planı - mevcut, güncelleme: rfq_limits)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── marketplace_rfq/
│   │   │   ├── marketplace_rfq.json           # DocType tanımı
│   │   │   └── marketplace_rfq.py             # RFQ logic, workflow
│   │   ├── rfq_item/
│   │   │   └── rfq_item.json                  # Child table
│   │   ├── rfq_quote/
│   │   │   ├── rfq_quote.json                 # DocType tanımı
│   │   │   └── rfq_quote.py                   # Quote logic, visibility
│   │   ├── quote_item/
│   │   │   └── quote_item.json                # Child table
│   │   ├── rfq_view_limit/
│   │   │   ├── rfq_view_limit.json            # DocType tanımı
│   │   │   └── rfq_view_limit.py              # Limit kontrolü
│   │   ├── rfq_view_log/
│   │   │   ├── rfq_view_log.json              # DocType tanımı
│   │   │   └── rfq_view_log.py                # Log kayıt
│   │   ├── rfq_invited_seller/
│   │   │   └── rfq_invited_seller.json        # Child table
│   │   ├── wholesale_purchase_request/
│   │   │   ├── wholesale_purchase_request.json # DocType tanımı
│   │   │   └── wholesale_purchase_request.py   # WPR logic
│   │   ├── wholesale_offer/
│   │   │   ├── wholesale_offer.json           # DocType tanımı
│   │   │   └── wholesale_offer.py             # Offer logic
│   │   ├── tiered_price/
│   │   │   └── tiered_price.json              # Child table
│   │   ├── seller/
│   │   │   └── seller.json                    # rfq_stats link
│   │   ├── buyer/
│   │   │   └── buyer.json                     # rfq_stats link
│   │   └── subscription_plan/
│   │       └── subscription_plan.json         # rfq_limits link
│   ├── scheduled_jobs/
│   │   ├── check_rfq_deadlines.py             # RFQ deadline kontrolü
│   │   ├── reveal_sealed_quotes.py            # Kapalı teklif açma
│   │   ├── send_rfq_reminders.py              # RFQ hatırlatmaları
│   │   └── reset_daily_view_limits.py         # Günlük limit sıfırlama
│   ├── api/
│   │   ├── rfq_api.py                         # RFQ API'leri
│   │   ├── quote_api.py                       # Quote API'leri
│   │   ├── wholesale_api.py                   # Wholesale API'leri
│   │   └── quote_comparison_api.py            # Karşılaştırma API
│   ├── services/
│   │   ├── rfq_visibility_service.py          # Görünürlük kontrolü
│   │   ├── quote_comparison_service.py        # Karşılaştırma hesaplama
│   │   ├── award_service.py                   # Award işlemleri
│   │   └── sealed_bid_service.py              # Kapalı teklif servisi
│   ├── report/
│   │   ├── rfq_status_report/
│   │   │   ├── rfq_status_report.json
│   │   │   └── rfq_status_report.py
│   │   ├── quote_analysis_report/
│   │   │   ├── quote_analysis_report.json
│   │   │   └── quote_analysis_report.py
│   │   ├── seller_rfq_performance_report/
│   │   │   └── seller_rfq_performance_report.json
│   │   ├── category_rfq_report/
│   │   │   └── category_rfq_report.json
│   │   └── award_rate_report/
│   │       └── award_rate_report.json
│   └── hooks.py                               # scheduler entries, doc_events
└── fixtures/
    ├── rfq_view_limit.json                    # varsayılan paket limitleri
    └── rfq_workflow.json                      # RFQ workflow tanımı
```

### Kabul Kriterleri

1. RFQ oluşturulabilmeli (açık veya kapalı teklif türünde)
2. RFQ'ya çoklu kalem eklenebilmeli (RFQ Items)
3. Satıcılar RFQ'ya teklif verebilmeli (RFQ Quote)
4. Paket bazlı görüntüleme sınırlaması doğru çalışmalı
5. Non-subscriber için blurred/teaser view gösterilmeli
6. Teklifler yan yana karşılaştırılabilmeli
7. En iyi teklif seçilebilmeli (award) ve satınalma siparişine dönüştürülebilmeli
8. Kapalı tekliflerde deadline sonrası otomatik açılma çalışmalı
9. Toptan satınalma talebi oluşturulabilmeli
10. Satıcılar toptan teklif gönderebilmeli (kademeli fiyatlarla)
11. RFQ workflow durumları doğru geçiş yapmalı
12. Tüm taraflar ilgili bildirimleri almalı
13. Dashboard doğru metrikleri göstermeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (rfq, seller, buyer) |
| `Dynamic Link` | Polymorphic referans |
| `Child Table` | Ana DocType içinde alt tablo (RFQ Item, Quote Item) |
| `Workflow` | Durum geçişleri (RFQ status, Quote status) |
| `Scheduled Job` | Zamanlanmış görev (deadline check, reveal quotes) |
| `Report` | Frappe Report Builder veya Script Report |

### RFQ Yaşam Döngüsü

```
┌─────────────────────────────────────────────────────────────────────┐
│                        RFQ Lifecycle                                 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. Oluşturma                                                       │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► RFQ Draft oluşturma ──► Status: draft          │
│     └──────────┘                                                    │
│                                                                     │
│  2. Yayınlama                                                       │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► RFQ yayınla ──► Status: published              │
│     └──────────┘     │                                              │
│                      └──► Kategori satıcılarına bildirim            │
│                                                                     │
│  3. Teklif Alma                                                     │
│     ┌──────────┐                                                    │
│     │ Satıcılar│ ──► Teklif gönderme ──► Status: active             │
│     └──────────┘                                                    │
│                                                                     │
│  4. Değerlendirme (Deadline sonrası)                                │
│     ┌──────────┐                                                    │
│     │  Sistem  │ ──► Deadline geçti ──► Status: evaluation          │
│     └──────────┘     │                                              │
│                      └──► (Kapalı tekliflerde) Teklifler açılır     │
│                                                                     │
│  5. Sonuçlandırma                                                   │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► Teklif seç (award) ──► Status: awarded         │
│     └──────────┘     │                                              │
│                      ├──► Kazanan satıcıya bildirim                 │
│                      └──► Diğer satıcılara red bildirimi            │
│                                                                     │
│  Alternatif Sonuçlar:                                               │
│  ├── Uygun teklif yok ──► Status: closed                            │
│  └── İptal ──► Status: cancelled                                    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Açık vs Kapalı Teklif Karşılaştırması

```
┌─────────────────────────────────────────────────────────────────────┐
│              Open Bid vs Sealed Bid Comparison                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────────────────┬────────────────────────┐               │
│  │      AÇIK TEKLİF       │     KAPALI TEKLİF      │               │
│  │      (Open Bid)        │     (Sealed Bid)       │               │
│  ├────────────────────────┼────────────────────────┤               │
│  │ • Tüm teklifler anında │ • Teklifler deadline   │               │
│  │   görünür              │   sonrası açılır       │               │
│  │                        │                        │               │
│  │ • Satıcılar rakip      │ • Satıcılar rakip      │               │
│  │   fiyatları görür      │   fiyatları görmez     │               │
│  │                        │                        │               │
│  │ • Dinamik fiyat        │ • Tek seferlik teklif  │               │
│  │   düşürme mümkün       │   (revision sınırlı)   │               │
│  │                        │                        │               │
│  │ • Deadline öncesi      │ • Deadline öncesi      │               │
│  │   güncelleme serbest   │   sadece geri çekme    │               │
│  │                        │                        │               │
│  │ • Uygun: Standart      │ • Uygun: Büyük         │               │
│  │   alımlar, hızlı       │   ihaleler, hassas     │               │
│  │   süreçler             │   fiyatlamalar         │               │
│  └────────────────────────┴────────────────────────┘               │
│                                                                     │
│  Sealed Bid Güvenlik:                                               │
│  ├── Teklif hash'i saklanır (SHA-256)                               │
│  ├── Deadline öncesi hiçbir teklif detayı görünmez                  │
│  ├── Sadece "X adet teklif alındı" bilgisi paylaşılır               │
│  └── Reveal işlemi otomatik ve loglanır                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Paket Bazlı RFQ Limitleri

```
┌─────────────────────────────────────────────────────────────────────┐
│                    RFQ View Limits by Plan                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────┬──────────┬──────────┬─────────────────────────────┐│
│  │ Plan       │ RFQ/Gün  │Teklif/Gün│ Özellikler                  ││
│  ├────────────┼──────────┼──────────┼─────────────────────────────┤│
│  │ Free       │ 3        │ 1        │ • Teaser view               ││
│  │            │          │          │ • Alıcı detayı gizli        ││
│  │            │          │          │ • Rakip teklifler gizli     ││
│  ├────────────┼──────────┼──────────┼─────────────────────────────┤│
│  │ Basic      │ 10       │ 5        │ • Tam RFQ görüntüleme       ││
│  │            │          │          │ • Alıcı şirket adı görünür  ││
│  │            │          │          │ • Rakip teklifler gizli     ││
│  ├────────────┼──────────┼──────────┼─────────────────────────────┤│
│  │ Pro        │ 30       │ 15       │ • Tam görüntüleme           ││
│  │            │          │          │ • Alıcı tam detay           ││
│  │            │          │          │ • Açık tekliflerde rakip    ││
│  │            │          │          │   fiyatları görünür         ││
│  │            │          │          │ • Öncelikli bildirim        ││
│  ├────────────┼──────────┼──────────┼─────────────────────────────┤│
│  │ Enterprise │ Sınırsız │ Sınırsız │ • Tüm Pro özellikleri       ││
│  │            │          │          │ • API erişimi               ││
│  │            │          │          │ • Öne çıkan teklif          ││
│  │            │          │          │ • Dedicated support         ││
│  └────────────┴──────────┴──────────┴─────────────────────────────┘│
│                                                                     │
│  Limit Sıfırlama: Her gün 00:00'da (scheduled job)                  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Teklif Karşılaştırma Kriterleri

```python
def calculate_quote_score(quote, rfq, weights=None):
    """
    Teklif puanlama algoritması.
    Returns: (score, ranking_details)
    """
    if weights is None:
        weights = {
            'price': 40,           # Fiyat ağırlığı %40
            'lead_time': 20,       # Teslim süresi %20
            'seller_rating': 15,   # Satıcı puanı %15
            'warranty': 10,        # Garanti süresi %10
            'payment_terms': 10,   # Ödeme koşulları %10
            'compliance': 5        # Uyumluluk %5
        }

    score = 0
    details = {}

    # Fiyat puanı (en düşük fiyat en yüksek puan)
    min_price = get_min_quote_price(rfq)
    if min_price > 0:
        price_score = (min_price / quote.total_amount) * 100
        details['price_score'] = price_score
        score += price_score * (weights['price'] / 100)

    # Teslim süresi puanı (en kısa süre en yüksek puan)
    min_lead_time = get_min_lead_time(rfq)
    if min_lead_time > 0:
        lead_time_score = (min_lead_time / quote.lead_time_days) * 100
        details['lead_time_score'] = lead_time_score
        score += lead_time_score * (weights['lead_time'] / 100)

    # Satıcı puanı
    seller_rating_score = quote.seller_rating_at_submission * 20  # 5 üzerinden
    details['seller_rating_score'] = seller_rating_score
    score += seller_rating_score * (weights['seller_rating'] / 100)

    # Garanti süresi (varsa)
    warranty_score = calculate_warranty_score(quote.warranty_terms)
    details['warranty_score'] = warranty_score
    score += warranty_score * (weights['warranty'] / 100)

    # Ödeme koşulları
    payment_score = calculate_payment_terms_score(quote.payment_terms, rfq.payment_terms)
    details['payment_score'] = payment_score
    score += payment_score * (weights['payment_terms'] / 100)

    # Uyumluluk (tüm gereksinimleri karşılıyor mu)
    compliance_score = calculate_compliance_score(quote, rfq)
    details['compliance_score'] = compliance_score
    score += compliance_score * (weights['compliance'] / 100)

    return round(score, 2), details
```

### Toptan Satınalma Süreci

```
┌─────────────────────────────────────────────────────────────────────┐
│                  Wholesale Purchase Flow                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. Talep Oluşturma                                                 │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► Wholesale Purchase Request oluştur             │
│     └──────────┘     │                                              │
│                      ├── Ürün/kategori belirle                      │
│                      ├── Miktar ve bütçe belirle                    │
│                      ├── Gerekli sertifikalar seç                   │
│                      └── Değerlendirme kriterleri tanımla           │
│                                                                     │
│  2. Teklif Toplama                                                  │
│     ┌──────────┐                                                    │
│     │ Satıcılar│ ──► Wholesale Offer gönder                         │
│     └──────────┘     │                                              │
│                      ├── Kademeli fiyat teklifi (Tiered Pricing)    │
│                      ├── MOQ ve kapasite bilgisi                    │
│                      ├── Sertifikalar ve referanslar                │
│                      └── Teslim ve ödeme koşulları                  │
│                                                                     │
│  3. Değerlendirme                                                   │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► Teklifleri karşılaştır                         │
│     └──────────┘     │                                              │
│                      ├── Fiyat analizi                              │
│                      ├── Satıcı profili inceleme                    │
│                      ├── Sertifika doğrulama                        │
│                      └── Referans kontrolü                          │
│                                                                     │
│  4. Sonuçlandırma                                                   │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► Teklif kabul ──► Sipariş oluştur               │
│     └──────────┘                                                    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "daily": [
        "tr_trade_hub.scheduled_jobs.check_rfq_deadlines.process_expired_rfqs",
        "tr_trade_hub.scheduled_jobs.send_rfq_reminders.send_deadline_reminders",
        "tr_trade_hub.scheduled_jobs.reset_daily_view_limits.reset_limits"
    ],
    "hourly": [
        "tr_trade_hub.scheduled_jobs.reveal_sealed_quotes.check_and_reveal"
    ],
    "weekly": [
        "tr_trade_hub.scheduled_jobs.send_rfq_reminders.send_rfq_summary"
    ]
}

doc_events = {
    "Marketplace RFQ": {
        "after_insert": "tr_trade_hub.services.rfq_service.on_rfq_created",
        "on_update": "tr_trade_hub.services.rfq_service.on_rfq_updated"
    },
    "RFQ Quote": {
        "after_insert": "tr_trade_hub.services.quote_service.on_quote_submitted",
        "on_update": "tr_trade_hub.services.quote_service.on_quote_updated"
    }
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 008-orders-cart.md (RFQ'dan sipariş oluşturma)
- 009-seller-management.md (Satıcı RFQ performans metrikleri)
- 010-seller-panel.md (Satıcı RFQ yönetim paneli)
- 011-buyer-management.md (Alıcı RFQ geçmişi)
- 012-payments-finance.md (RFQ paket limitleri ile abonelik entegrasyonu)
- 015-contracts-compliance.md (RFQ sözleşmeleri)

### Önerilen Uygulama Sırası

1. **Faz 1:** Marketplace RFQ DocType oluşturma
2. **Faz 2:** RFQ Item Child Table
3. **Faz 3:** RFQ Quote DocType oluşturma
4. **Faz 4:** Quote Item Child Table
5. **Faz 5:** RFQ View Limit ve Log DocType'ları
6. **Faz 6:** Teaser/Blurred view implementasyonu
7. **Faz 7:** Quote Comparison tool
8. **Faz 8:** Award process ve workflow
9. **Faz 9:** Sealed bid özel işlemleri
10. **Faz 10:** Wholesale Purchase Request DocType
11. **Faz 11:** Wholesale Offer ve Tiered Pricing
12. **Faz 12:** RFQ Invited Seller
13. **Faz 13:** Scheduled jobs
14. **Faz 14:** API endpoints
15. **Faz 15:** Dashboard ve raporlama
16. **Faz 16:** Bildirimler

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #43 Satınalma Platformu:
  - B2B Purchase Request DocType
  - Teklif türü (Açık/Kapalı)
  - Teklif mektubu template'i

- Section #44 RFQ:
  - Marketplace RFQ DocType
  - Görüntüleme limiti (subscription pakete göre)
  - Non-subscriber için blurred/teaser view
  - RFQ deadline yönetimi
  - RFQ workflow

- Section #45 RFQ Quote:
  - RFQ Quote DocType
  - Quote Items Child Table
  - Birim fiyat ve toplam fiyat hesaplama
  - Paket kontrolü
  - Teklif karşılaştırma
  - En iyi teklif seçimi

- Section #53 Toptan Satınalma:
  - Wholesale Purchase Request DocType
  - Toptan teklif gönderme
  - Bulk quantity pricing
  - Toptan sipariş oluşturma

### Güvenlik Notları

- RFQ görüntüleme paket kontrolü server-side yapılmalı
- Sealed bid teklifler hash ile korunmalı (SHA-256)
- Deadline manipülasyonuna karşı server timestamp kullanılmalı
- Quote submission IP ve timestamp loglanmalı
- Rate limiting for RFQ creation and quote submission
- Admin dışında award işlemi yapılamamalı
- Satıcı sadece kendi tekliflerini görebilmeli (kapalı teklifte)
- View log audit trail tutulmalı
- Teklif değişiklikleri versiyonlanmalı

---

*Task ID: 016*
*Kategori: RFQ & B2B*
*Oluşturulma Tarihi: 2026-01-30*
