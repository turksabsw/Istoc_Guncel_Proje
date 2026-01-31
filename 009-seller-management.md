# Task: Satıcı Yönetimi - Metrikler ve Etiket Kuralları

## Özet

TR TradeHub pazaryeri platformu için satıcı performans metrikleri ve otomatik etiketleme sistemi altyapısının oluşturulması. Bu task, Seller Metrics DocType ile satıcı istatistiklerinin otomatik hesaplanması, Seller Tag Rule DocType ile koşula bağlı etiket atama mekanizması ve her iki sistemin alıcı tarafında da kullanılabilir olacak şekilde tasarlanmasını kapsar.

## Bağlam

- **Modül:** Seller Management
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri)

## Kapsam

### Yapılacaklar

#### A. Seller Metrics DocType

- [ ] `Seller Metrics` DocType oluştur (satıcı performans metrikleri için)
- [ ] `seller` Link Field ekle (Seller DocType'a referans)
- [ ] Temel metrik field'ları tanımla:
  - `total_sales` - Toplam satış tutarı (Currency)
  - `order_count` - Toplam sipariş sayısı (Int)
  - `average_rating` - Ortalama puan (Float, 0-5)
  - `review_count` - Değerlendirme sayısı (Int)
  - `return_rate` - İade oranı (Percent)
  - `on_time_delivery_rate` - Zamanında teslimat oranı (Percent)
- [ ] Hesaplama periyodu Select field ekle (daily, weekly, monthly, yearly)
- [ ] Son hesaplama tarihi (last_calculated) Datetime field ekle
- [ ] Performans skoru (performance_score) computed field ekle (0-100)

#### B. Metrik Hesaplama Algoritması

- [ ] Performans skoru hesaplama formülü tanımla:
  - Ortalama puan ağırlığı: %30
  - Zamanında teslimat: %25
  - İade oranı (ters): %20
  - Sipariş hacmi: %15
  - Yanıt süresi: %10
- [ ] Ağırlıklı ortalama hesaplama server script'i
- [ ] Skor normalizasyonu (min-max scaling)
- [ ] Metrik trend analizi (önceki döneme göre değişim)

#### C. Otomatik Veri Çekme

- [ ] Scheduled job oluştur (metrik güncelleme için)
- [ ] hooks.py'da scheduler konfigürasyonu (daily, weekly frequency)
- [ ] Sales Order'dan satış verileri çekme
- [ ] Review DocType'tan puan verileri çekme
- [ ] Delivery Note'tan teslimat verileri çekme
- [ ] Return Request'ten iade verileri çekme

#### D. Seller Tag Rule DocType

- [ ] `Seller Tag Rule` DocType oluştur (otomatik etiketleme kuralları için)
- [ ] Kural adı ve açıklama field'ları
- [ ] `target_doctype` Select field ekle (Seller, Buyer - polymorphic)
- [ ] `tag_to_assign` Link field ekle (Tag DocType'a)
- [ ] `is_active` Checkbox field ekle (kural aktif/pasif)
- [ ] `priority` Int field ekle (kural önceliği)
- [ ] `evaluation_frequency` Select field (on_save, scheduled, manual)

#### E. Tag Rule Koşulları

- [ ] `Tag Rule Condition` Child Table oluştur
- [ ] Koşul field'ları tanımla:
  - `field_name` - Kontrol edilecek alan (Data)
  - `operator` - Karşılaştırma operatörü (=, !=, >, <, >=, <=, in, not_in, contains)
  - `value` - Karşılaştırma değeri (Data)
  - `logic_operator` - Koşullar arası mantık (AND, OR)
- [ ] JSON alternatif: `conditions_json` field (karmaşık kurallar için)
- [ ] Koşul validasyonu (geçerli field kontrolü)

#### F. Otomatik Tag Atama

- [ ] Tag rule evaluation logic oluştur
- [ ] Tüm koşulların değerlendirilmesi (AND/OR mantığı)
- [ ] Eşleşen kurallarda tag atama
- [ ] Eşleşmeyen kurallarda tag kaldırma (opsiyonel)
- [ ] Hook: on_update event'inde kural değerlendirme
- [ ] Scheduled evaluation job (toplu değerlendirme için)

#### G. Bildirimler ve Raporlama

- [ ] Performans değişikliği bildirimi (threshold aşımında)
- [ ] Tag değişikliği bildirimi (satıcıya)
- [ ] Metrik dashboard widget'ı
- [ ] Seller Metrics raporu (Report Builder)
- [ ] Tag dağılımı raporu

### Kapsam Dışı

- Satıcı başvuru süreci (tamamlanmış - Section #28)
- Satıcı profil yönetimi (tamamlanmış - Section #29)
- Satıcı seviye sistemi (tamamlanmış - Section #30)
- Satıcı rolleri tanımı (002-core-architecture.md task'ında)
- Satıcı panel arayüzü (010-seller-panel.md task'ında)
- Alıcı metrikleri implementasyonu (011-buyer-management.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Seller Metrics` (Satıcı Metrikleri - yeni)
- `Seller Tag Rule` (Satıcı Etiket Kuralı - yeni)
- `Tag Rule Condition` (Etiket Kuralı Koşulu Child Table - yeni)
- `Seller` (Satıcı - mevcut, güncelleme: tag field'ları)
- `Tag` (Etiket - mevcut veya yeni, Frappe tags ile entegrasyon)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── seller_metrics/
│   │   │   ├── seller_metrics.json            # DocType tanımı
│   │   │   └── seller_metrics.py              # hesaplama logic
│   │   ├── seller_tag_rule/
│   │   │   ├── seller_tag_rule.json           # DocType tanımı
│   │   │   └── seller_tag_rule.py             # kural değerlendirme logic
│   │   ├── tag_rule_condition/
│   │   │   └── tag_rule_condition.json        # Child Table tanımı
│   │   └── seller/
│   │       └── seller.json                    # tag ilişkileri ekleme
│   ├── scheduled_jobs/
│   │   ├── update_seller_metrics.py           # metrik güncelleme job
│   │   └── evaluate_tag_rules.py              # tag kuralları değerlendirme
│   ├── api/
│   │   ├── seller_metrics_api.py              # metrik API'leri
│   │   └── tag_rule_api.py                    # tag rule API'leri
│   ├── report/
│   │   ├── seller_performance_report/
│   │   │   ├── seller_performance_report.json # rapor tanımı
│   │   │   └── seller_performance_report.py   # rapor logic
│   │   └── tag_distribution_report/
│   │       ├── tag_distribution_report.json   # rapor tanımı
│   │       └── tag_distribution_report.py     # tag dağılımı hesaplama logic
│   └── hooks.py                               # scheduler entries
└── fixtures/
    └── seller_tag_rule.json                   # varsayılan tag kuralları
```

### Kabul Kriterleri

1. `Seller Metrics` DocType oluşturulabilmeli ve `seller` Link Field ile `Seller` DocType'a bağlanabilmeli
2. Satıcı metrikleri otomatik olarak hesaplanabilmeli (`hooks.py` scheduler_events ile `update_seller_metrics` job günlük/haftalık tetiklenmeli)
3. Performans puanı 0-100 arasında doğru hesaplanmalı (`performance_score` computed field, ağırlıklı formül: rating %30, teslimat %25, iade %20, hacim %15, yanıt süresi %10)
4. Metrikler periyodik olarak güncellenebilmeli (`calculation_period` Select Field: daily/weekly/monthly/yearly, `last_calculated` Datetime Field ile takip)
5. `Seller Tag Rule` DocType oluşturulabilmeli (`Tag Rule Condition` Child Table, `target_doctype` Select Field, `tag_to_assign` Link Field, `is_active` Checkbox, `priority` Int Field içermeli)
6. Tag kuralları JSON formatında da tanımlanabilmeli (`conditions_json` Text Field ile karmaşık kurallar desteklenmeli)
7. Koşullar AND/OR mantığıyla değerlendirilmeli (`Tag Rule Condition` tablosunda `logic_operator` field: AND/OR)
8. Koşullar sağlandığında otomatik tag atanmalı (on_save hook ve `evaluate_tag_rules` scheduled job ile değerlendirme)
9. Aynı tag rule yapısı alıcı için de çalışmalı (`target_doctype` Select Field: Seller/Buyer seçimi ile polymorphic yapı)
10. Performans değişikliğinde bildirim gönderilmeli (Notification DocType ile threshold aşımında e-posta/sistem bildirimi)
11. Metrik raporu oluşturulabilmeli (`seller_performance_report` Report Builder raporu ile satıcı performans analizi)
12. Tag dağılımı görüntülenebilmeli (`tag_distribution_report` raporu ve dashboard widget ile tag istatistikleri)

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (seller, tag) |
| `Child Table` | DocType içinde tablo yapısı (Tag Rule Condition) |
| `Scheduled Job` | Zamanlanmış arka plan görevi (hooks.py) |
| `Workflow` | Doküman durum geçişleri (tag rule evaluation) |
| `Notification` | Bildirim şablonu (performans değişikliği, tag atama) |
| `User Permission` | Kullanıcı bazlı veri filtreleme |
| `Report Builder` | Frappe rapor oluşturma aracı |
| `Server Script` | Sunucu tarafı Python logic |
| `Computed Field` | Hesaplanan alan (performance_score) |

### Performans Skoru Hesaplama Formülü

```python
def calculate_performance_score(metrics):
    """
    Satıcı performans puanı hesaplama.
    Toplam: 100 puan
    """
    weights = {
        'average_rating': 0.30,        # 30 puan - Ortalama puan (0-5 → 0-100)
        'on_time_delivery_rate': 0.25, # 25 puan - Zamanında teslimat (%)
        'return_rate_inverse': 0.20,   # 20 puan - İade oranı tersi (100 - iade%)
        'order_volume': 0.15,          # 15 puan - Sipariş hacmi (normalize)
        'response_time': 0.10          # 10 puan - Yanıt süresi (normalize)
    }

    score = 0

    # Ortalama puan (0-5 → 0-100)
    rating_score = (metrics.average_rating / 5) * 100
    score += rating_score * weights['average_rating']

    # Zamanında teslimat oranı
    score += metrics.on_time_delivery_rate * weights['on_time_delivery_rate']

    # İade oranı (ters - düşük iade = yüksek puan)
    return_inverse = 100 - metrics.return_rate
    score += return_inverse * weights['return_rate_inverse']

    # Sipariş hacmi (min-max normalize)
    volume_score = normalize_order_volume(metrics.order_count)
    score += volume_score * weights['order_volume']

    # Yanıt süresi (ters - hızlı yanıt = yüksek puan)
    response_score = normalize_response_time(metrics.avg_response_time)
    score += response_score * weights['response_time']

    return round(score, 2)
```

### Tag Rule Koşul Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Tag Rule Condition Example                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Rule: "Premium Satıcı" Tag'i Atama                                 │
│  Target DocType: Seller                                             │
│  Tag: Premium Seller                                                │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Conditions                                                   │   │
│  ├─────────────────┬──────────┬────────────┬──────────────────┤   │
│  │ Field           │ Operator │ Value      │ Logic            │   │
│  ├─────────────────┼──────────┼────────────┼──────────────────┤   │
│  │ performance_score │ >=     │ 80         │ AND              │   │
│  │ order_count     │ >=       │ 100        │ AND              │   │
│  │ return_rate     │ <=       │ 5          │ -                │   │
│  └─────────────────┴──────────┴────────────┴──────────────────┘   │
│                                                                     │
│  JSON Alternative:                                                  │
│  {                                                                  │
│    "logic": "AND",                                                  │
│    "conditions": [                                                  │
│      {"field": "performance_score", "op": ">=", "value": 80},       │
│      {"field": "order_count", "op": ">=", "value": 100},            │
│      {"field": "return_rate", "op": "<=", "value": 5}               │
│    ]                                                                │
│  }                                                                  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Seller Metrics Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Seller Metrics                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Seller: ABC Ticaret Ltd.                                           │
│  Period: Monthly                                                    │
│  Last Calculated: 2026-01-30 08:00:00                               │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Core Metrics                                                 │   │
│  ├────────────────────────┬────────────────────────────────────┤   │
│  │ Toplam Satış           │ ₺125,450.00                        │   │
│  │ Sipariş Sayısı         │ 342                                │   │
│  │ Ortalama Puan          │ 4.6 / 5.0                          │   │
│  │ Değerlendirme Sayısı   │ 287                                │   │
│  │ İade Oranı             │ 3.2%                               │   │
│  │ Zamanında Teslimat     │ 94.5%                              │   │
│  └────────────────────────┴────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ Performance Score                                            │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │                                                              │   │
│  │  [████████████████████████████████████░░░░░░]  85.7 / 100    │   │
│  │                                                              │   │
│  │  Breakdown:                                                  │   │
│  │  • Rating Score:     27.6 / 30 pts                           │   │
│  │  • Delivery Score:   23.6 / 25 pts                           │   │
│  │  • Return Score:     19.4 / 20 pts                           │   │
│  │  • Volume Score:     10.1 / 15 pts                           │   │
│  │  • Response Score:    5.0 / 10 pts                           │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  Trend: ▲ +2.3 pts (vs last month)                                  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Polymorphic Tag Rule Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│               Polymorphic Tag Rule (Seller & Buyer)                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Aynı Tag Rule yapısı hem Satıcı hem Alıcı için kullanılabilir:     │
│                                                                     │
│  ┌─────────────────────────┐    ┌─────────────────────────┐        │
│  │ Seller Tag Rule         │    │ Buyer Tag Rule          │        │
│  ├─────────────────────────┤    ├─────────────────────────┤        │
│  │ target_doctype: Seller  │    │ target_doctype: Buyer   │        │
│  │ tag: Premium Seller     │    │ tag: VIP Customer       │        │
│  │                         │    │                         │        │
│  │ Conditions:             │    │ Conditions:             │        │
│  │ • performance >= 80     │    │ • total_purchases >= 10K│        │
│  │ • orders >= 100         │    │ • member_since <= 1 year│        │
│  └─────────────────────────┘    └─────────────────────────┘        │
│                                                                     │
│  Base Class: Tag Rule                                               │
│  ↓                                                                  │
│  ├── Seller Tag Rule (target_doctype = "Seller")                    │
│  └── Buyer Tag Rule  (target_doctype = "Buyer")                     │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "daily": [
        "tr_trade_hub.scheduled_jobs.update_seller_metrics.run_daily"
    ],
    "weekly": [
        "tr_trade_hub.scheduled_jobs.update_seller_metrics.run_weekly"
    ],
    "hourly": [
        "tr_trade_hub.scheduled_jobs.evaluate_tag_rules.evaluate_all"
    ]
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 010-seller-panel.md (Satıcı dashboard'unda metrik görüntüleme)
- 011-buyer-management.md (Alıcı metrikleri için aynı yapıyı kullanma)
- 017-buybox-brand.md (BuyBox hesaplamasında metrik kullanımı)

### Önerilen Uygulama Sırası

1. **Faz 1:** Seller Metrics DocType oluşturma (temel yapı)
2. **Faz 2:** Metrik hesaplama algoritması ve formüller
3. **Faz 3:** Otomatik veri çekme scheduled job'ları
4. **Faz 4:** Seller Tag Rule DocType oluşturma
5. **Faz 5:** Tag Rule Condition Child Table ve koşul yapısı
6. **Faz 6:** Otomatik tag atama logic ve hooks
7. **Faz 7:** Bildirimler ve raporlama

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #39 Seller Metrics:
  - Seller Metrics DocType
  - Otomatik veri çekme (scheduled job)
  - İstatistik hesaplama (computed fields)
  - Performans puanı (scoring algorithm)

- Section #40 Seller Tag Rule:
  - Tag Rule DocType
  - Kural JSON yapısı
  - Alıcı için de kullanım (polymorphic design)
  - Otomatik tag atama

### Güvenlik Notları

1. **Kullanıcı Doğrulama (Authentication)**
   - API endpoint'lerinde kullanıcı authentication zorunlu
   - Metrik hesaplama sadece authenticated kullanıcılar tarafından tetiklenebilmeli

2. **Veri İzolasyonu (User Permission)**
   - Satıcı sadece kendi metriklerini görebilmeli (`User Permission` ile filtreleme)
   - `Seller Metrics` DocType'ında satıcı bazlı veri izolasyonu

3. **Sunucu Tarafı Validasyon (Server-side Validation)**
   - Tag kuralı koşullarının geçerliliği sunucu tarafında kontrol edilmeli
   - Metrik değerleri için min-max aralık validasyonu
   - `conditions_json` alanında JSON schema validasyonu

4. **Yetkilendirme Kontrolleri (Authorization)**
   - Tag kuralları sadece admin tarafından oluşturulabilmeli
   - Metrik manuel düzeltme yetkisi sadece sistem yöneticisinde
   - Scheduled job tetikleme yetkisi kısıtlanmalı

5. **Denetim İzi (Audit Trail)**
   - Metrik değeri değişikliklerinde audit log kaydı
   - Tag atama/kaldırma işlemlerinde kayıt tutma
   - Manuel metrik düzeltmelerinde gerekçe zorunluluğu

6. **Rate Limiting (Scheduled Jobs)**
   - `update_seller_metrics.py` için günlük/haftalık çalışma limiti
   - `evaluate_tag_rules.py` için saatlik batch işlem limiti
   - Toplu değerlendirmelerde performans için chunk size kontrolü

---

*Task ID: 009*
*Kategori: Seller Management*
*Oluşturulma Tarihi: 2026-01-30*
