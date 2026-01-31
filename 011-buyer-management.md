# Task: Alıcı Yönetimi - KPI Sistemi ve Segmentasyon

## Özet

TR TradeHub pazaryeri platformu için alıcı yönetimi altyapısının oluşturulması. Bu task, alıcı kategorileri ve MYK meslek sınıflandırması, alıcı derecelendirme sistemi (A-F), seviye yapısı (Gold, Silver, Platinum, Bronze), KPI şablonları ve metrik hesaplama, alıcı-satıcı dual role desteği ve dashboard görselleştirmelerini kapsar.

## Bağlam

- **Modül:** Buyer Management
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-buyer ilişkileri), 009-seller-management.md (polymorphic tag rule yapısı)

## Kapsam

### Yapılacaklar

#### A. Buyer DocType Geliştirmeleri

- [ ] `Buyer` DocType oluştur (alıcı profili için)
- [ ] `user` Link Field ekle (User DocType'a referans)
- [ ] `buyer_category` Select field ekle (bireysel, kurumsal, toptancı, perakende)
- [ ] `myk_classification` Link field ekle (`MYK Classification` DocType'a)
- [ ] `grade` Select field ekle (A, B, C, D, E, F derecelendirme)
- [ ] `level` Select field ekle (Bronze, Silver, Gold, Platinum)
- [ ] `is_also_seller` Checkbox field ekle (alıcı-satıcı dual role)
- [ ] `linked_seller` Link field ekle (Seller DocType'a, koşullu)
- [ ] `registration_date` Date field ekle
- [ ] `verified` Checkbox field ekle

#### B. MYK Meslek Sınıflandırması

- [ ] `MYK Classification` DocType oluştur
- [ ] `classification_code` Data field (MYK kodu)
- [ ] `classification_name` Data field (meslek adı)
- [ ] `sector` Link field (Sector DocType)
- [ ] `level` Select field (1-8 MYK seviyesi)
- [ ] `description` Text field
- [ ] Varsayılan MYK sınıflandırmaları için fixture

#### C. Alıcı Derecelendirme Sistemi

- [ ] Derecelendirme hesaplama algoritması oluştur:
  - A: Mükemmel (90-100 puan)
  - B: Çok İyi (80-89 puan)
  - C: İyi (70-79 puan)
  - D: Orta (60-69 puan)
  - E: Düşük (50-59 puan)
  - F: Çok Düşük (0-49 puan)
- [ ] Puan hesaplama kriterleri:
  - Ödeme geçmişi: %35
  - Sipariş hacmi: %25
  - İade oranı (ters): %20
  - Hesap yaşı: %10
  - İletişim kalitesi: %10
- [ ] Otomatik derece güncelleme scheduled job

#### D. Alıcı Seviye Sistemi

- [ ] `Buyer Level` DocType oluştur (seviye tanımları)
- [ ] Seviye kriterleri tanımla:
  - Bronze: Yeni alıcı (varsayılan)
  - Silver: 6+ ay, 10+ sipariş
  - Gold: 12+ ay, 50+ sipariş, A/B derece
  - Platinum: 24+ ay, 200+ sipariş, A derece
- [ ] `minimum_months` Int field
- [ ] `minimum_orders` Int field
- [ ] `minimum_grade` Select field
- [ ] `benefits` Text field (seviye avantajları)
- [ ] Otomatik seviye güncelleme logic

#### E. Buyer KPI DocType

- [ ] `Buyer KPI` DocType oluştur (alıcı performans metrikleri)
- [ ] `buyer` Link field ekle (Buyer DocType'a)
- [ ] Temel metrik field'ları:
  - `total_purchases` - Toplam alışveriş tutarı (Currency)
  - `order_count` - Sipariş sayısı (Int)
  - `average_order_value` - Ortalama sipariş değeri (Currency)
  - `return_rate` - İade oranı (Percent)
  - `payment_timeliness` - Ödeme zamanlaması skoru (Float)
  - `days_as_customer` - Müşteri olarak gün sayısı (Int)
- [ ] `kpi_score` Computed field (0-100)
- [ ] `calculation_period` Select field (monthly, quarterly, yearly)
- [ ] `last_calculated` Datetime field

#### F. KPI Template Sistemi

- [ ] `KPI Template` DocType oluştur
- [ ] `template_name` Data field
- [ ] `template_type` Select field (buyer, seller, both)
- [ ] `is_default` Checkbox field
- [ ] `description` Text field
- [ ] `KPI Template Parameter` Child Table oluştur
- [ ] Parametre field'ları:
  - `parameter_name` - Parametre adı (Data)
  - `data_source` - Veri kaynağı (Select: manual, computed, linked)
  - `weight` - Ağırlık (Percent)
  - `threshold_low` - Alt eşik (Float)
  - `threshold_high` - Üst eşik (Float)
- [ ] Template atama mekanizması (Buyer'a link)

#### G. Metrik Hesaplama

- [ ] Buyer KPI hesaplama server script'i
- [ ] Scheduled job oluştur (otomatik veri çekme)
- [ ] hooks.py'da scheduler konfigürasyonu (daily, weekly)
- [ ] Sales Order'dan alışveriş verileri çekme
- [ ] Payment Entry'den ödeme verileri çekme
- [ ] Return Request'ten iade verileri çekme
- [ ] Metrik trend analizi (önceki döneme göre değişim)

#### H. Alıcı-Satıcı Dual Role

- [ ] Buyer-Seller ilişki yönetimi
- [ ] Kullanıcı rol değiştirme UI/UX
- [ ] Ayrı dashboard görünümleri (alıcı/satıcı modu)
- [ ] Ortak profil bilgileri senkronizasyonu
- [ ] User Permission yapılandırması (rol bazlı veri erişimi)

#### I. Dashboard ve Raporlama

- [ ] Buyer KPI dashboard widget'ı
- [ ] Grafik görselleştirme (radar chart, bar chart)
- [ ] KPI trend grafiği (son 12 ay)
- [ ] Segment dağılımı raporu
- [ ] Derece dağılımı raporu
- [ ] Buyer Performance Report (Report Builder)

#### J. Bildirimler

- [ ] Seviye değişikliği bildirimi (alıcıya)
- [ ] Derece değişikliği bildirimi
- [ ] KPI eşik aşımı bildirimi (platform adminine)
- [ ] Tebrik bildirimi (seviye yükselme)

### Kapsam Dışı

- Alıcı satınalma işlemleri (008-orders-cart.md task'ında)
- Alıcı ödeme işlemleri (012-payments-finance.md task'ında)
- Satıcı metrikleri (009-seller-management.md task'ında tamamlandı)
- Satıcı tag rule'ları (009-seller-management.md task'ında tamamlandı)
- Premium alıcı özellikleri (strikethrough - tamamlanmış)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Buyer` (Alıcı - yeni)
- `MYK Classification` (MYK Sınıflandırması - yeni)
- `Buyer Level` (Alıcı Seviyesi - yeni)
- `Buyer KPI` (Alıcı KPI - yeni)
- `KPI Template` (KPI Şablonu - yeni)
- `KPI Template Parameter` (KPI Şablon Parametresi Child Table - yeni)
- `User` (Kullanıcı - mevcut, güncelleme: buyer/seller role)
- `Seller` (Satıcı - mevcut, güncelleme: linked_buyer field)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── buyer/
│   │   │   ├── buyer.json              # DocType tanımı
│   │   │   └── buyer.py                # validasyon, grade hesaplama
│   │   ├── myk_classification/
│   │   │   ├── myk_classification.json # DocType tanımı
│   │   │   └── myk_classification.py   # MYK logic
│   │   ├── buyer_level/
│   │   │   ├── buyer_level.json        # DocType tanımı
│   │   │   └── buyer_level.py          # seviye kriterleri
│   │   ├── buyer_kpi/
│   │   │   ├── buyer_kpi.json          # DocType tanımı
│   │   │   └── buyer_kpi.py            # KPI hesaplama logic
│   │   ├── kpi_template/
│   │   │   ├── kpi_template.json       # DocType tanımı
│   │   │   └── kpi_template.py         # şablon yönetimi
│   │   ├── kpi_template_parameter/
│   │   │   └── kpi_template_parameter.json  # Child Table tanımı
│   │   └── seller/
│   │       └── seller.json             # linked_buyer field ekleme
│   ├── scheduled_jobs/
│   │   ├── update_buyer_kpi.py         # KPI güncelleme job
│   │   ├── update_buyer_grades.py      # derece güncelleme job
│   │   └── update_buyer_levels.py      # seviye güncelleme job
│   ├── api/
│   │   ├── buyer_api.py                # Buyer API'leri
│   │   └── buyer_kpi_api.py            # KPI API'leri
│   ├── report/
│   │   ├── buyer_performance_report/
│   │   │   ├── buyer_performance_report.json  # rapor tanımı
│   │   │   └── buyer_performance_report.py    # rapor logic
│   │   ├── buyer_segment_report/
│   │   │   ├── buyer_segment_report.json      # segment raporu
│   │   │   └── buyer_segment_report.py        # segment query logic
│   │   └── buyer_grade_distribution/
│   │       ├── buyer_grade_distribution.json  # derece dağılımı
│   │       └── buyer_grade_distribution.py    # derece query logic
│   └── hooks.py                        # scheduler entries
└── fixtures/
    ├── myk_classification.json         # varsayılan MYK verileri
    ├── buyer_level.json                # varsayılan seviye tanımları
    └── kpi_template.json               # varsayılan KPI şablonları
```

### Kabul Kriterleri

1. `Buyer` DocType oluşturulabilmeli ve `user` Link Field ile `User` DocType'a bağlanabilmeli (alıcı profili yönetimi için temel yapı)
2. Alıcıya `buyer_category` Select Field ile kategori (bireysel, kurumsal, toptancı, perakende) ve `myk_classification` Link Field ile `MYK Classification` DocType'a atama yapılabilmeli
3. Alıcı derecesi (A-F) `grade` Select Field'da tutulmalı ve `update_buyer_grades.py` scheduled job ile ağırlıklı formül (ödeme %35, hacim %25, iade %20, yaş %10, iletişim %10) kullanılarak otomatik hesaplanabilmeli
4. Alıcı seviyesi (Bronze, Silver, Gold, Platinum) `level` Select Field'da tutulmalı ve `Buyer Level` DocType'taki minimum kriterlere (`minimum_months`, `minimum_orders`, `minimum_grade`) göre `update_buyer_levels.py` job ile otomatik güncellenebilmeli
5. `KPI Template` DocType ve `KPI Template Parameter` Child Table ile şablon oluşturulabilmeli (`template_type` Select Field: buyer/seller/both değerleri, `weight` Percent Field parametreler için)
6. `Buyer KPI` metrikleri (`total_purchases`, `order_count`, `average_order_value`, `return_rate`, `payment_timeliness`, `days_as_customer`) `update_buyer_kpi.py` scheduled job ile `calculation_period` (monthly, quarterly, yearly) bazında otomatik hesaplanabilmeli
7. `kpi_score` Computed Field 0-100 arasında doğru hesaplanmalı ve `last_calculated` Datetime Field ile son hesaplama zamanı takip edilmeli
8. Dual role için `Buyer` DocType'ta `is_also_seller` Checkbox ve `linked_seller` Link Field, `Seller` DocType'ta karşılıklı `linked_buyer` Link Field bulunmalı ve User Permission ile rol bazlı veri erişimi sağlanmalı
9. Buyer KPI Dashboard'da radar chart, bar chart ve son 12 ay trend grafiği ile KPI verileri görselleştirilebilmeli (segment dağılımı, derece dağılımı widget'ları)
10. Notification DocType ile seviye yükselme (tebrik bildirimi), derece değişikliği ve KPI eşik aşımı (platform admin'e) bildirimleri gönderilmeli
11. `buyer_performance_report`, `buyer_segment_report` ve `buyer_grade_distribution` raporları Report Builder ile oluşturulabilmeli (filtreleme: tarih aralığı, kategori, seviye, derece)
12. `myk_classification.json`, `buyer_level.json` ve `kpi_template.json` fixture dosyaları ile varsayılan MYK sınıflandırmaları, seviye tanımları ve KPI şablonları yüklenebilmeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (user, seller, myk_classification) |
| `Child Table` | DocType içinde tablo yapısı (KPI Template Parameter) |
| `Scheduled Job` | Zamanlanmış arka plan görevi (hooks.py) |
| `Workflow` | Doküman durum geçişleri (seviye yükselme) |
| `Notification` | Bildirim şablonu (seviye/derece değişikliği) |
| `User Permission` | Kullanıcı bazlı veri filtreleme |
| `Report Builder` | Frappe rapor oluşturma aracı |
| `Server Script` | Sunucu tarafı Python logic |
| `Computed Field` | Hesaplanan alan (kpi_score) |
| `Fixture` | Varsayılan veri yükleme (JSON dosyaları) |

### Alıcı Derecelendirme Hesaplama Formülü

```python
def calculate_buyer_grade(buyer_kpi):
    """
    Alıcı derecelendirme hesaplama.
    A-F arası derece döndürür.
    """
    weights = {
        'payment_history': 0.35,       # 35 puan - Ödeme geçmişi
        'order_volume': 0.25,          # 25 puan - Sipariş hacmi
        'return_rate_inverse': 0.20,   # 20 puan - İade oranı tersi
        'account_age': 0.10,           # 10 puan - Hesap yaşı
        'communication': 0.10          # 10 puan - İletişim kalitesi
    }

    score = 0

    # Ödeme geçmişi (zamanında ödeme oranı)
    score += buyer_kpi.payment_timeliness * weights['payment_history']

    # Sipariş hacmi (normalize edilmiş)
    volume_score = normalize_order_volume(buyer_kpi.order_count)
    score += volume_score * weights['order_volume']

    # İade oranı (ters - düşük iade = yüksek puan)
    return_inverse = 100 - buyer_kpi.return_rate
    score += return_inverse * weights['return_rate_inverse']

    # Hesap yaşı (gün → normalize)
    age_score = min(buyer_kpi.days_as_customer / 730 * 100, 100)  # 2 yıl max
    score += age_score * weights['account_age']

    # İletişim kalitesi (varsayılan 80)
    score += buyer_kpi.communication_score * weights['communication']

    # Derece belirleme
    if score >= 90:
        return 'A'  # Mükemmel
    elif score >= 80:
        return 'B'  # Çok İyi
    elif score >= 70:
        return 'C'  # İyi
    elif score >= 60:
        return 'D'  # Orta
    elif score >= 50:
        return 'E'  # Düşük
    else:
        return 'F'  # Çok Düşük
```

### Alıcı Seviye Kriterleri

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Buyer Level System                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────┬───────────┬───────────┬───────────┬─────────────┐ │
│  │ Seviye      │ Min Ay    │ Min Sipariş│ Min Derece│ Avantajlar  │ │
│  ├─────────────┼───────────┼───────────┼───────────┼─────────────┤ │
│  │ Bronze      │ 0         │ 0         │ -         │ Temel       │ │
│  │ Silver      │ 6         │ 10        │ D         │ %5 indirim  │ │
│  │ Gold        │ 12        │ 50        │ B         │ %10 indirim │ │
│  │ Platinum    │ 24        │ 200       │ A         │ %15 indirim │ │
│  └─────────────┴───────────┴───────────┴───────────┴─────────────┘ │
│                                                                     │
│  Seviye Yükselme Süreci:                                            │
│  1. Scheduled job ile kriterler kontrol edilir                      │
│  2. Tüm kriterler sağlanırsa seviye güncellenir                     │
│  3. Alıcıya bildirim gönderilir                                     │
│  4. Yeni avantajlar aktif hale gelir                                │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Buyer KPI Dashboard

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Buyer KPI Dashboard                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Alıcı: Ahmet Yılmaz                 Seviye: Gold    Derece: B      │
│  Kategori: Kurumsal                  MYK: Bilişim Teknolojileri     │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ KPI Metrikleri                                               │   │
│  ├────────────────────────┬────────────────────────────────────┤   │
│  │ Toplam Alışveriş       │ ₺45,750.00                         │   │
│  │ Sipariş Sayısı         │ 67                                 │   │
│  │ Ortalama Sipariş       │ ₺682.84                            │   │
│  │ İade Oranı             │ 2.1%                               │   │
│  │ Ödeme Zamanlaması      │ 94.5%                              │   │
│  │ Müşteri Süresi         │ 487 gün                            │   │
│  └────────────────────────┴────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ KPI Skoru                                                    │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │                                                              │   │
│  │  [██████████████████████████████████░░░░░░░░]  82.4 / 100    │   │
│  │                                                              │   │
│  │  Breakdown:                                                  │   │
│  │  • Ödeme Geçmişi:     33.1 / 35 pts                          │   │
│  │  • Sipariş Hacmi:     19.8 / 25 pts                          │   │
│  │  • İade Skoru:        19.6 / 20 pts                          │   │
│  │  • Hesap Yaşı:         6.7 / 10 pts                          │   │
│  │  • İletişim:           3.2 / 10 pts                          │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  Trend: ▲ +4.2 pts (vs last quarter)                                │
│  Platinum'a: 26 sipariş ve 1 derece yükselme gerekli                │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Dual Role (Alıcı-Satıcı) Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Dual Role Architecture                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────┐                                               │
│  │      User       │                                               │
│  │  (Kullanıcı)    │                                               │
│  └────────┬────────┘                                               │
│           │                                                         │
│     ┌─────┴─────┐                                                   │
│     │           │                                                   │
│     ▼           ▼                                                   │
│  ┌──────┐   ┌──────┐                                               │
│  │Buyer │   │Seller│                                               │
│  │      │◄──│      │  linked_seller / linked_buyer                  │
│  └──────┘   └──────┘                                               │
│                                                                     │
│  Özellikler:                                                        │
│  • Tek kullanıcı hesabı, çift profil                                │
│  • Dashboard'da mod değiştirme butonu                               │
│  • Ayrı KPI ve metrikler                                            │
│  • Ortak adres ve iletişim bilgileri                                │
│  • Rol bazlı veri erişimi (User Permission)                         │
│                                                                     │
│  UI/UX:                                                             │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ [👤 Alıcı Modu]  ──────────────────  [🏪 Satıcı Modu]       │   │
│  │     ◉ Aktif                              ○                   │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "daily": [
        "tr_trade_hub.scheduled_jobs.update_buyer_kpi.run_daily",
        "tr_trade_hub.scheduled_jobs.update_buyer_grades.run_daily"
    ],
    "weekly": [
        "tr_trade_hub.scheduled_jobs.update_buyer_levels.evaluate_levels"
    ],
    "monthly": [
        "tr_trade_hub.scheduled_jobs.update_buyer_kpi.run_monthly_analysis"
    ]
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 008-orders-cart.md (Alıcı seviyesine göre sepet avantajları)
- 012-payments-finance.md (Alıcı derecesine göre ödeme koşulları)
- 016-rfq-b2b.md (Alıcı segmentasyonuna göre RFQ erişimi)
- 017-buybox-brand.md (Alıcı KPI'larına göre özel fiyatlandırma)

### Önerilen Uygulama Sırası

1. **Faz 1:** Buyer DocType temel yapısı
2. **Faz 2:** MYK Classification DocType ve fixture
3. **Faz 3:** Buyer Level DocType ve seviye kriterleri
4. **Faz 4:** Derecelendirme sistemi (A-F)
5. **Faz 5:** Buyer KPI DocType oluşturma
6. **Faz 6:** KPI Template sistemi
7. **Faz 7:** Metrik hesaplama ve scheduled job'lar
8. **Faz 8:** Dual role (Alıcı-Satıcı) desteği
9. **Faz 9:** Dashboard ve raporlama
10. **Faz 10:** Bildirimler

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #31 Alıcı:
  - Alıcı kategorisi
  - MYK karşılıkları
  - Müşteri derecelendirme (A,B,C,D,E,F)

- Section #32 Alıcı KPI:
  - KPI şablonları
  - Otomatik veri çekme
  - KPI parametreleri
  - Template ataması

- Ek Notlar:
  - Alıcı aynı zamanda satıcı olabilir (dual role)
  - Alıcı seviyesi (gold, silver, platinum)
  - Alıcı metrikleri satıcıdan farklı
  - Grafik gösterimi
  - Puanlama sistemi

### Güvenlik Notları

1. **Kullanıcı Doğrulama (Authentication)**
   - Alıcı profili işlemlerinde kullanıcı authentication zorunlu
   - Dual role geçişinde re-authentication gerekebilir
   - KPI dashboard erişiminde oturum kontrolü

2. **Veri İzolasyonu (User Permission)**
   - Alıcı sadece kendi KPI'larını görebilmeli (`User Permission` ile filtreleme)
   - Dual role geçişinde veri izolasyonu (alıcı/satıcı verileri ayrı)
   - `Buyer`, `Buyer KPI` DocType'larında kullanıcı bazlı filtreleme

3. **Sunucu Tarafı Validasyon (Server-side Validation)**
   - KPI değerleri için min-max aralık kontrolü sunucu tarafında
   - Seviye kriterleri değişikliklerinde tutarlılık validasyonu
   - Derece hesaplama formülü bypass edilemez olmalı

4. **Yetkilendirme Kontrolleri (Authorization)**
   - KPI hesaplama sadece sistem tarafından tetiklenebilmeli
   - Admin dışında seviye/derece manuel değiştirilemez
   - `Buyer Level` DocType düzenleme yetkisi sadece admin'de

5. **Denetim İzi (Audit Trail)**
   - Seviye/derece değişikliklerinde audit log kaydı
   - KPI değeri manipülasyonuna karşı değişiklik takibi
   - Dual role aktivasyonu/deaktivasyonunda kayıt tutma

6. **Rate Limiting (Scheduled Jobs)**
   - `update_buyer_kpi.py` için günlük çalışma limiti
   - `update_buyer_grades.py` için batch işlem kontrolü
   - `update_buyer_levels.py` için haftalık değerlendirme limiti
   - Toplu KPI hesaplamalarında chunk size kontrolü

---

*Task ID: 011*
*Kategori: Buyer Management*
*Oluşturulma Tarihi: 2026-01-30*
