# Task: Ödeme ve Finans - Emanet Hesabı, Faturalama ve Abonelik Sistemi

## Özet

TR TradeHub pazaryeri platformu için ödeme ve finans altyapısının oluşturulması. Bu task, emanet hesabı (escrow) yönetimi, platform komisyonu hesaplama, satıcıya ödeme (payout) işlemleri, pazaryeri faturalama ve abonelik sistemi, ödeme koşulları yönetimi, borç takibi ve ülke bazlı KDV oranları yapılandırmasını kapsar.

## Bağlam

- **Modül:** Payments & Finance
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** complex
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 009-seller-management.md (satıcı profili), 011-buyer-management.md (alıcı derecesine göre ödeme koşulları)

## Kapsam

### Yapılacaklar

#### A. Escrow Account (Emanet Hesabı) DocType

- [ ] `Escrow Account` DocType oluştur
- [ ] `seller` Link Field ekle (Seller DocType'a referans)
- [ ] `platform_fee` Link Field ekle (Platform Fee DocType'a)
- [ ] `currency` Link Field ekle (Currency DocType'a)
- [ ] Bakiye field'ları:
  - `total_balance` - Toplam bakiye (Currency)
  - `blocked_balance` - Bloke bakiye (Currency)
  - `available_balance` - Kullanılabilir bakiye (Currency)
  - `pending_payout` - Bekleyen ödeme (Currency)
- [ ] `last_payout_date` Date field ekle
- [ ] `last_payout_amount` Currency field ekle
- [ ] `status` Select field ekle (active, suspended, closed)
- [ ] `created_date` Date field ekle

#### B. Platform Fee (Platform Ücreti) DocType

- [ ] `Platform Fee` DocType oluştur
- [ ] `fee_name` Data field ekle
- [ ] `fee_type` Select field ekle (percentage, fixed, mixed)
- [ ] `percentage_rate` Percent field ekle (komisyon yüzdesi)
- [ ] `fixed_amount` Currency field ekle (sabit tutar)
- [ ] `minimum_fee` Currency field ekle (minimum komisyon)
- [ ] `maximum_fee` Currency field ekle (maksimum komisyon)
- [ ] `category` Link field ekle (Marketplace Category'ye - kategori bazlı komisyon)
- [ ] `seller_tier` Link field ekle (Seller Level'a - seviye bazlı komisyon)
- [ ] `is_default` Checkbox field ekle
- [ ] `effective_from` Date field ekle
- [ ] `effective_to` Date field ekle
- [ ] Komisyon hesaplama logic

#### C. Komisyon Hesaplama Sistemi

- [ ] Komisyon hesaplama server script'i oluştur:
  - Sipariş tutarı × komisyon oranı
  - Kategori bazlı farklı oranlar
  - Satıcı seviyesine göre indirimler
  - Minimum/maksimum komisyon kontrolü
- [ ] `Commission Calculation` log DocType oluştur
- [ ] `order` Link field (Sales Order'a)
- [ ] `gross_amount` Currency field (brüt tutar)
- [ ] `commission_rate` Percent field (uygulanan oran)
- [ ] `commission_amount` Currency field (komisyon tutarı)
- [ ] `net_amount` Currency field (satıcıya aktarılacak tutar)
- [ ] `calculation_date` Datetime field

#### D. Payout (Satıcı Ödemesi) Sistemi

- [ ] `Seller Payout` DocType oluştur
- [ ] `seller` Link field ekle
- [ ] `escrow_account` Link field ekle
- [ ] `payout_amount` Currency field ekle
- [ ] `payout_method` Select field ekle (bank_transfer, wallet, manual)
- [ ] `bank_account` Link field ekle (Bank Account DocType'a)
- [ ] `reference_number` Data field ekle
- [ ] `status` Select field ekle (pending, processing, completed, failed, cancelled)
- [ ] `requested_date` Date field ekle
- [ ] `processed_date` Date field ekle
- [ ] `notes` Text field ekle
- [ ] Payout request workflow
- [ ] Otomatik payout scheduled job (haftalık/aylık)
- [ ] Payout eşiği ayarı (minimum ödeme tutarı)

#### E. Marketplace Subscription (Pazaryeri Aboneliği) DocType

- [ ] `Marketplace Subscription` DocType oluştur
- [ ] `seller` Link field ekle (Seller DocType'a)
- [ ] `subscription_plan` Link field ekle (Subscription Plan'a)
- [ ] `start_date` Date field ekle
- [ ] `end_date` Date field ekle
- [ ] `billing_cycle` Select field ekle (monthly, quarterly, yearly)
- [ ] `status` Select field ekle (active, suspended, cancelled, expired, trial)
- [ ] `last_payment_date` Date field ekle
- [ ] `next_payment_date` Date field ekle
- [ ] `outstanding_amount` Currency field ekle (borç tutarı)
- [ ] `auto_renew` Checkbox field ekle
- [ ] `suspension_reason` Text field ekle
- [ ] `suspended_date` Date field ekle

#### F. Subscription Plan (Abonelik Planı) DocType

- [ ] `Subscription Plan` DocType oluştur
- [ ] `plan_name` Data field ekle
- [ ] `plan_code` Data field ekle (unique identifier)
- [ ] `plan_type` Select field ekle (basic, pro, enterprise)
- [ ] `monthly_price` Currency field ekle
- [ ] `yearly_price` Currency field ekle (yıllık indirimli)
- [ ] `features` Text Editor field ekle (plan özellikleri)
- [ ] `max_listings` Int field ekle (maksimum ilan sayısı)
- [ ] `commission_discount` Percent field ekle (komisyon indirimi)
- [ ] `priority_support` Checkbox field ekle
- [ ] `featured_listings` Int field ekle (öne çıkan ilan hakkı)
- [ ] `is_active` Checkbox field ekle
- [ ] `trial_days` Int field ekle (deneme süresi)
- [ ] Varsayılan abonelik planları fixture

#### G. Abonelik Yönetimi

- [ ] Abonelik başlatma/yenileme logic
- [ ] Abonelik askıya alma workflow:
  - Ödeme yapılmadığında 7 gün uyarı
  - 14 gün sonra askıya alma
  - 30 gün sonra iptal
- [ ] Abonelik yükseltme/düşürme desteği
- [ ] Pro-rata hesaplama (gün bazlı)
- [ ] Deneme süresi (trial) yönetimi
- [ ] Abonelik sona erme bildirimi

#### H. Borç Takibi

- [ ] `Outstanding Balance` tracking
- [ ] Gecikmiş ödeme hesaplama
- [ ] Gecikme faizi/cezası (opsiyonel)
- [ ] Borç ödeme planı oluşturma
- [ ] `Payment Reminder` scheduled job
- [ ] Otomatik hatırlatma bildirimleri:
  - 7 gün önce: bilgilendirme
  - 3 gün önce: uyarı
  - Son gün: acil uyarı
  - Gecikme sonrası: askıya alma bildirimi

#### I. Seller Payment Terms (Satıcı Ödeme Koşulları) DocType

- [ ] `Seller Payment Terms` DocType oluştur
- [ ] `seller` Link field ekle (Seller DocType'a)
- [ ] `payment_term_template` Link field ekle (Payment Terms Template'a)
- [ ] `credit_days` Int field ekle (vade günü)
- [ ] `credit_limit` Currency field ekle (kredi limiti)
- [ ] `discount_percentage` Percent field ekle (erken ödeme indirimi)
- [ ] `discount_days` Int field ekle (indirim geçerlilik günü)
- [ ] `is_cod_only` Checkbox field ekle (sadece kapıda ödeme)
- [ ] `minimum_order_amount` Currency field ekle (minimum sipariş tutarı)
- [ ] `notes` Text field ekle
- [ ] Varsayılan ödeme koşulları şablonları fixture

#### J. Vergi Yönetimi

- [ ] `Tax Rate by Country` DocType oluştur veya mevcut Tax Template'ı genişlet
- [ ] `country` Link field ekle (Country DocType'a)
- [ ] `tax_type` Select field ekle (VAT, GST, Sales Tax)
- [ ] `standard_rate` Percent field ekle (standart KDV oranı)
- [ ] `reduced_rate` Percent field ekle (indirimli oran)
- [ ] `zero_rate_applicable` Checkbox field ekle
- [ ] `category_specific_rates` Child Table (kategori bazlı özel oranlar)
- [ ] Türkiye KDV oranları fixture (%1, %10, %20)
- [ ] Otomatik vergi hesaplama entegrasyonu

#### K. Marketplace Invoice (Pazaryeri Faturası)

- [ ] `Marketplace Invoice` DocType oluştur veya Sales Invoice genişlet
- [ ] `invoice_type` Select field ekle (subscription, commission, penalty, other)
- [ ] `seller` Link field ekle
- [ ] `subscription` Link field ekle (Marketplace Subscription'a)
- [ ] `billing_period_start` Date field ekle
- [ ] `billing_period_end` Date field ekle
- [ ] `subtotal` Currency field ekle
- [ ] `tax_amount` Currency field ekle
- [ ] `total_amount` Currency field ekle
- [ ] `status` Select field ekle (draft, sent, paid, overdue, cancelled)
- [ ] `due_date` Date field ekle
- [ ] `paid_date` Date field ekle
- [ ] Otomatik fatura oluşturma (abonelik yenileme)
- [ ] PDF fatura şablonu

#### L. Dashboard ve Raporlama

- [ ] Finance Dashboard widget'ları:
  - Toplam emanet bakiyesi
  - Bekleyen ödemeler
  - Bu ayki komisyon geliri
  - Aktif abonelik sayısı
  - Gecikmiş ödemeler
- [ ] Seller Payout Report
- [ ] Commission Revenue Report
- [ ] Subscription Status Report
- [ ] Outstanding Balance Report
- [ ] Tax Collection Report

#### M. Bildirimler

- [ ] Payout işlendi bildirimi (satıcıya)
- [ ] Abonelik yenileme hatırlatması
- [ ] Ödeme gecikme uyarısı
- [ ] Hesap askıya alındı bildirimi
- [ ] Fatura oluşturuldu bildirimi
- [ ] Kredi limiti aşımı uyarısı

### Kapsam Dışı

- Ödeme gateway entegrasyonu (iyzico, PayTR vb.) - ayrı entegrasyon task'ı
- Alıcı ödeme işlemleri (checkout) - 008-orders-cart.md task'ında
- Alıcı kredi kartı yönetimi
- Çoklu para birimi dönüşümleri (ilk fazda sadece TRY)
- Muhasebe entegrasyonu (ERPNext Accounting)
- E-fatura entegrasyonu

## Teknik Detaylar

### Etkilenen DocType'lar

- `Escrow Account` (Emanet Hesabı - yeni)
- `Platform Fee` (Platform Ücreti - yeni)
- `Commission Calculation` (Komisyon Hesaplama - yeni)
- `Seller Payout` (Satıcı Ödemesi - yeni)
- `Marketplace Subscription` (Pazaryeri Aboneliği - yeni)
- `Subscription Plan` (Abonelik Planı - yeni)
- `Seller Payment Terms` (Satıcı Ödeme Koşulları - yeni)
- `Tax Rate by Country` (Ülke Bazlı Vergi - yeni)
- `Marketplace Invoice` (Pazaryeri Faturası - yeni)
- `Seller` (Satıcı - mevcut, güncelleme: escrow_account, subscription linkler)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── escrow_account/
│   │   │   ├── escrow_account.json         # DocType tanımı
│   │   │   └── escrow_account.py           # bakiye hesaplama, payout logic
│   │   ├── platform_fee/
│   │   │   ├── platform_fee.json           # DocType tanımı
│   │   │   └── platform_fee.py             # komisyon hesaplama
│   │   ├── commission_calculation/
│   │   │   ├── commission_calculation.json # DocType tanımı
│   │   │   └── commission_calculation.py   # hesaplama logic
│   │   ├── seller_payout/
│   │   │   ├── seller_payout.json          # DocType tanımı
│   │   │   └── seller_payout.py            # payout workflow
│   │   ├── marketplace_subscription/
│   │   │   ├── marketplace_subscription.json # DocType tanımı
│   │   │   └── marketplace_subscription.py   # abonelik yönetimi
│   │   ├── subscription_plan/
│   │   │   ├── subscription_plan.json      # DocType tanımı
│   │   │   └── subscription_plan.py        # plan logic
│   │   ├── seller_payment_terms/
│   │   │   ├── seller_payment_terms.json   # DocType tanımı
│   │   │   └── seller_payment_terms.py     # vade hesaplama
│   │   ├── tax_rate_by_country/
│   │   │   ├── tax_rate_by_country.json    # DocType tanımı
│   │   │   └── tax_rate_by_country.py      # vergi hesaplama
│   │   ├── marketplace_invoice/
│   │   │   ├── marketplace_invoice.json    # DocType tanımı
│   │   │   └── marketplace_invoice.py      # fatura logic
│   │   └── seller/
│   │       └── seller.json                 # escrow_account, subscription link
│   ├── scheduled_jobs/
│   │   ├── process_seller_payouts.py       # otomatik payout job
│   │   ├── check_subscription_renewals.py  # abonelik yenileme kontrolü
│   │   ├── send_payment_reminders.py       # ödeme hatırlatma
│   │   ├── suspend_overdue_accounts.py     # gecikmiş hesap askıya alma
│   │   └── generate_monthly_invoices.py    # aylık fatura oluşturma
│   ├── api/
│   │   ├── escrow_api.py                   # Escrow API'leri
│   │   ├── payout_api.py                   # Payout API'leri
│   │   ├── subscription_api.py             # Subscription API'leri
│   │   └── invoice_api.py                  # Invoice API'leri
│   ├── report/
│   │   ├── seller_payout_report/
│   │   │   ├── seller_payout_report.json
│   │   │   └── seller_payout_report.py
│   │   ├── commission_revenue_report/
│   │   │   ├── commission_revenue_report.json
│   │   │   └── commission_revenue_report.py
│   │   ├── subscription_status_report/
│   │   │   └── subscription_status_report.json
│   │   └── outstanding_balance_report/
│   │       └── outstanding_balance_report.json
│   ├── print_format/
│   │   └── marketplace_invoice/
│   │       └── marketplace_invoice.html    # fatura PDF şablonu
│   └── hooks.py                            # scheduler entries
└── fixtures/
    ├── subscription_plan.json              # varsayılan abonelik planları
    ├── platform_fee.json                   # varsayılan komisyon oranları
    ├── seller_payment_terms.json           # varsayılan ödeme koşulları
    └── tax_rate_by_country.json            # Türkiye KDV oranları
```

### Kabul Kriterleri

1. Escrow Account oluşturulabilmeli ve satıcıya bağlanabilmeli
2. Platform komisyonu sipariş bazında otomatik hesaplanabilmeli
3. Satıcı kullanılabilir bakiyesini görebilmeli
4. Payout talebi oluşturulabilmeli ve işlenebilmeli
5. Abonelik planı seçilebilmeli ve satıcıya atanabilmeli
6. Abonelik durumu (aktif, askıya alınmış, iptal) yönetilebilmeli
7. Ödeme geciktiğinde otomatik hatırlatma gönderilmeli
8. 30 gün gecikmede hesap otomatik askıya alınmalı
9. Satıcı bazlı özel ödeme koşulları tanımlanabilmeli
10. Ülke bazlı KDV oranları doğru uygulanmalı
11. Pazaryeri faturası otomatik oluşturulabilmeli
12. Finance dashboard doğru metrikleri göstermeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (seller, subscription_plan) |
| `Currency Field` | Para birimi field (TRY formatında) |
| `Scheduled Job` | Zamanlanmış arka plan görevi (payout, reminder) |
| `Workflow` | Durum geçişleri (payout status, subscription status) |
| `Print Format` | PDF çıktı şablonu (fatura) |
| `Fixture` | Varsayılan veri yükleme (planlar, oranlar) |

### Komisyon Hesaplama Formülü

```python
def calculate_commission(order_amount, seller, category):
    """
    Sipariş için komisyon hesaplama.
    Returns: (commission_amount, net_amount)
    """
    # Platform fee al (kategori ve satıcı seviyesine göre)
    platform_fee = get_applicable_platform_fee(seller, category)

    if platform_fee.fee_type == 'percentage':
        commission = order_amount * (platform_fee.percentage_rate / 100)
    elif platform_fee.fee_type == 'fixed':
        commission = platform_fee.fixed_amount
    else:  # mixed
        commission = (order_amount * (platform_fee.percentage_rate / 100)) + platform_fee.fixed_amount

    # Minimum/maksimum kontrolü
    if platform_fee.minimum_fee and commission < platform_fee.minimum_fee:
        commission = platform_fee.minimum_fee
    if platform_fee.maximum_fee and commission > platform_fee.maximum_fee:
        commission = platform_fee.maximum_fee

    # Satıcı abonelik indirimi
    subscription = get_seller_subscription(seller)
    if subscription and subscription.subscription_plan.commission_discount:
        discount = commission * (subscription.subscription_plan.commission_discount / 100)
        commission -= discount

    net_amount = order_amount - commission

    return commission, net_amount
```

### Emanet Hesabı Akışı

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Escrow Account Flow                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. Sipariş Oluşturma                                               │
│     ┌──────────┐                                                    │
│     │  Alıcı   │ ──► Sipariş ödeme ──► Escrow'a para girişi         │
│     └──────────┘                                                    │
│                                                                     │
│  2. Sipariş Teslimi                                                 │
│     ┌──────────┐                                                    │
│     │ Teslimat │ ──► Onay ──► Bakiye serbest bırakılır              │
│     └──────────┘                                                    │
│                                                                     │
│  3. Komisyon Hesaplama                                              │
│     ┌──────────┐                                                    │
│     │  Sistem  │ ──► Brüt tutar - Komisyon = Net tutar              │
│     └──────────┘                                                    │
│                                                                     │
│  4. Payout                                                          │
│     ┌──────────┐                                                    │
│     │  Satıcı  │ ◄── Kullanılabilir bakiye transferi                │
│     └──────────┘                                                    │
│                                                                     │
│  Bakiye Durumları:                                                  │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Total Balance     = Tüm gelen paralar                        │   │
│  │ Blocked Balance   = Teslim edilmemiş siparişler              │   │
│  │ Available Balance = Total - Blocked - Pending Payout         │   │
│  │ Pending Payout    = Onaylanmış ama işlenmemiş ödemeler       │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Abonelik Askıya Alma Süreci

```
┌─────────────────────────────────────────────────────────────────────┐
│                 Subscription Suspension Timeline                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Ödeme Tarihi                                                       │
│      │                                                              │
│      ▼                                                              │
│  ┌────────┐  7 gün   ┌────────┐  14 gün  ┌────────┐  30 gün ┌────┐ │
│  │ AKTIF  │ ──────► │ UYARI  │ ───────► │ ASKIYA │ ──────► │İPTAL│ │
│  └────────┘         └────────┘          │ ALINDI │         └────┘ │
│                                         └────────┘                  │
│                                                                     │
│  Bildirimler:                                                       │
│  • Gün 0: Ödeme hatırlatması                                        │
│  • Gün 7: İlk uyarı - "Ödemeniz gecikti"                            │
│  • Gün 14: Hesap askıya alındı bildirimi                            │
│  • Gün 30: Hesap iptal edildi bildirimi                             │
│                                                                     │
│  Askıya Alındığında:                                                │
│  • Yeni ilan eklenemez                                              │
│  • Mevcut ilanlar pasif olur                                        │
│  • Dashboard'a erişim devam eder                                    │
│  • Ödeme yapılırsa hesap yeniden aktif olur                         │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Abonelik Planları (Varsayılan)

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Marketplace Subscription Plans                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────┬────────────┬────────────┬────────────────────────┐ │
│  │ Plan       │ Aylık      │ Yıllık     │ Özellikler             │ │
│  ├────────────┼────────────┼────────────┼────────────────────────┤ │
│  │ Basic      │ ₺299/ay    │ ₺2,990/yıl │ • 100 ilan limiti      │ │
│  │            │            │ (%17 off)  │ • Standart komisyon    │ │
│  │            │            │            │ • E-posta destek       │ │
│  ├────────────┼────────────┼────────────┼────────────────────────┤ │
│  │ Pro        │ ₺599/ay    │ ₺5,990/yıl │ • 500 ilan limiti      │ │
│  │            │            │ (%17 off)  │ • %10 komisyon indirimi│ │
│  │            │            │            │ • Öncelikli destek     │ │
│  │            │            │            │ • 5 öne çıkan ilan/ay  │ │
│  ├────────────┼────────────┼────────────┼────────────────────────┤ │
│  │ Enterprise │ ₺1,499/ay  │ ₺14,990/yıl│ • Sınırsız ilan        │ │
│  │            │            │ (%17 off)  │ • %20 komisyon indirimi│ │
│  │            │            │            │ • 7/24 destek          │ │
│  │            │            │            │ • 20 öne çıkan ilan/ay │ │
│  │            │            │            │ • API erişimi          │ │
│  └────────────┴────────────┴────────────┴────────────────────────┘ │
│                                                                     │
│  Deneme Süresi: 14 gün (tüm planlar için)                           │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Türkiye KDV Oranları

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Turkey VAT Rates (2024)                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Standart Oran: %20                                                 │
│  ├── Genel ürünler ve hizmetler                                     │
│  ├── Elektronik ürünler                                             │
│  └── Lüks tüketim malları                                           │
│                                                                     │
│  İndirimli Oran: %10                                                │
│  ├── Gıda ürünleri (temel dışı)                                     │
│  ├── Tekstil ürünleri                                               │
│  └── Bazı hizmetler                                                 │
│                                                                     │
│  Düşük Oran: %1                                                     │
│  ├── Temel gıda maddeleri                                           │
│  ├── Kitap ve süreli yayınlar                                       │
│  └── Tarımsal ürünler                                               │
│                                                                     │
│  Sıfır Oran: %0                                                     │
│  ├── İhracat işlemleri                                              │
│  └── Uluslararası taşımacılık                                       │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "daily": [
        "tr_trade_hub.scheduled_jobs.send_payment_reminders.check_upcoming_payments",
        "tr_trade_hub.scheduled_jobs.check_subscription_renewals.check_expiring_subscriptions"
    ],
    "daily_long": [
        "tr_trade_hub.scheduled_jobs.suspend_overdue_accounts.process_overdue_subscriptions"
    ],
    "weekly": [
        "tr_trade_hub.scheduled_jobs.process_seller_payouts.process_automatic_payouts"
    ],
    "monthly": [
        "tr_trade_hub.scheduled_jobs.generate_monthly_invoices.generate_subscription_invoices"
    ]
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 008-orders-cart.md (Sipariş ödemesi escrow'a aktarma)
- 009-seller-management.md (Satıcı finansal dashboard'u)
- 014-integrations.md (Ödeme gateway entegrasyonu)
- 018-seller-panel.md (Satıcı finans paneli)

### Önerilen Uygulama Sırası

1. **Faz 1:** Platform Fee DocType oluşturma
2. **Faz 2:** Escrow Account DocType oluşturma
3. **Faz 3:** Commission Calculation sistemi
4. **Faz 4:** Seller Payout DocType ve workflow
5. **Faz 5:** Subscription Plan DocType ve fixture
6. **Faz 6:** Marketplace Subscription DocType
7. **Faz 7:** Abonelik yönetimi ve askıya alma
8. **Faz 8:** Seller Payment Terms DocType
9. **Faz 9:** Tax Rate by Country ve vergi hesaplama
10. **Faz 10:** Marketplace Invoice DocType
11. **Faz 11:** Scheduled jobs (payout, reminder, invoice)
12. **Faz 12:** Dashboard ve raporlama
13. **Faz 13:** Bildirimler

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #33 Emanet Hesabı:
  - Escrow Account DocType
  - Platform Fee bağlantısı
  - Satıcı ödemesi (payout)
  - Bakiye takibi

- Section #52 Pazaryeri Faturalama:
  - Abonelik yönetimi
  - Borç takibi
  - Ödeme hatırlatma
  - Hesap askıya alma

- Ek Notlar:
  - Ödeme koşulları ayrı DocType
  - Satıcıya özel ödeme belirleme
  - Abonelik takibi, askıya alma
  - Ülke bazlı KDV oranları

### Güvenlik Notları

- Escrow bakiye manipülasyonuna karşı audit trail
- Payout işlemleri için 2FA zorunlu (ileride)
- Finansal veriler için encryption at rest
- Komisyon hesaplama logları tutulmalı
- Satıcı sadece kendi finansal verilerini görebilmeli
- Admin dışında manuel bakiye düzeltmesi yapılamamalı
- Rate limiting for API endpoints
- Scheduled job'lar için idempotency

---

*Task ID: 012*
*Kategori: Payments & Finance*
*Oluşturulma Tarihi: 2026-01-30*
