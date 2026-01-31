# Task: Satıcı Paneli - Workspace, Menüler ve Dashboard

## Özet

TR TradeHub pazaryeri platformu için satıcıya özel panel (workspace) altyapısının oluşturulması. Bu task, satıcı yetkilendirmelerinin Frappe workspace seviyesinde yapılandırılması, özelleştirilebilir menü yapısı, müşteri ve sipariş görüntüleme arayüzleri, istatistik dashboard'ları ve iade takip sisteminin satıcı perspektifinden tasarlanmasını kapsar.

## Bağlam

- **Modül:** Seller Panel
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (RBAC/ABAC), 009-seller-management.md (Seller Metrics)

## Kapsam

### Yapılacaklar

#### A. Satıcı Workspace Oluşturma

- [ ] `Seller Workspace` Frappe Workspace tanımla (satıcıya özel panel ana sayfası)
- [ ] Workspace JSON konfigürasyonu oluştur (shortcuts, cards, charts)
- [ ] Satıcı dashboard widget'ları tanımla:
  - Bugünün siparişleri özet kartı
  - Bekleyen işlemler sayacı
  - Performans skoru göstergesi
  - Güncel satış grafiği
- [ ] Workspace içinde hızlı erişim kısayolları ekle (Siparişler, Ürünler, İadeler)
- [ ] Satıcı başlangıç sayfası (landing page) olarak ayarla

#### B. Satıcı Yetkilendirmeleri

- [ ] Satıcı rolü için workspace erişim izinleri tanımla
- [ ] DocType bazlı izin matrisi oluştur:
  - Listing/SKU: Sadece kendi ürünlerini görme/düzenleme
  - Sub Order: Sadece kendi siparişlerini görme
  - Review: Sadece kendi ürünlerine gelen yorumları görme
  - Media Asset: Sadece kendi medyalarını görme
- [ ] User Permission kuralları tanımla (satıcı bazlı veri izolasyonu)
- [ ] Role Permission Manager ile yetki şablonu oluştur
- [ ] Read-only field'lar için admin/satıcı ayrımı (örn: sipariş ID düzenlenemez)

#### C. Satıcı Menü Yapısı

- [ ] `Seller Menu` DocType oluştur (satıcı panel menü öğeleri)
- [ ] Menü hiyerarşisi field'ları tanımla:
  - `label` - Menü başlığı (Data)
  - `parent_menu` - Üst menü (Link, self-reference)
  - `url` - Hedef URL veya DocType (Data)
  - `icon` - Menü ikonu (Data)
  - `order` - Sıralama (Int)
  - `is_active` - Aktif/Pasif (Check)
- [ ] Dropdown menü desteği (HR menüsü gibi aşağı doğru açılır)
- [ ] Varsayılan menü öğeleri fixture'ı hazırla:
  - Anasayfa (Dashboard)
  - Ürünlerim (Listing/SKU)
  - Siparişlerim (Sub Order)
  - Müşterilerim (Buyer list)
  - İadeler (Return Request)
  - Raporlar
  - Ayarlar

#### D. Satıcı Dashboard ve İstatistikler

- [ ] `Seller Dashboard` Number Card tanımları oluştur:
  - Toplam Satış (bu ay)
  - Sipariş Sayısı (bu ay)
  - Ortalama Puan
  - Bekleyen Sipariş
  - İade Oranı
- [ ] Satıcı performans grafiği (Chart) tanımla (aylık trend)
- [ ] `Seller Metrics` DocType'tan veri çekme entegrasyonu
- [ ] Dashboard widget refresh interval ayarları
- [ ] Karşılaştırmalı istatistikler (bu ay vs geçen ay)

#### E. Satıcı Müşteri Görüntüleme

- [ ] Satıcının kendi müşterilerini listeleyebileceği view oluştur
- [ ] `Seller Customer` Virtual DocType veya Report tanımla
- [ ] Müşteri filtreleme kriterleri:
  - Sipariş veren alıcılar
  - Sipariş tutarına göre sıralama
  - Son sipariş tarihine göre filtreleme
- [ ] Müşteri detay görüntüleme (sipariş geçmişi, toplam alışveriş)
- [ ] Gizlilik kuralları: Sadece kendi satıcısından alışveriş yapan müşteriler görülebilir

#### F. Satıcı Sipariş Yönetimi Arayüzü

- [ ] Satıcı perspektifinden sipariş listesi view'ı
- [ ] Sub Order için satıcı-specific list view tanımla
- [ ] Sipariş durumu filtreleri (Bekliyor, İşleniyor, Kargoda, Teslim)
- [ ] Toplu işlem aksiyonları (çoklu sipariş durumu güncelleme)
- [ ] Sipariş detay sayfasında satıcı aksiyonları:
  - Siparişi Onayla
  - Kargoya Ver
  - Fatura Oluştur (link)
- [ ] Sipariş bildirimleri (yeni sipariş, iptal vb.)

#### G. Satıcı İade Takip Sistemi

- [ ] Satıcı perspektifinden iade listesi view'ı
- [ ] İade talepleri için satıcı-specific list view
- [ ] İade durumu workflow'u (Bekliyor, İnceleniyor, Onaylandı, Reddedildi)
- [ ] İade nedeni kategorileri görüntüleme
- [ ] İade yanıtlama arayüzü (satıcı yanıtı, karşı teklif)
- [ ] İade istatistikleri özet kartı

#### H. Sayfa Tasarlama ve Özelleştirme

- [ ] Satıcı profil sayfası banner alanı
- [ ] Banner içi tab menüleri (Anasayfa, Ürünler, Hakkımızda)
- [ ] Satıcı sayfa teması seçimi (renk, logo)
- [ ] Özelleştirilebilir widget alanları (vitrin ürünleri, kampanyalar)
- [ ] Satıcı sayfa önizleme modu

### Kapsam Dışı

- Satıcı metrik hesaplama algoritmaları (009-seller-management.md task'ında)
- Satıcı başvuru ve onay süreci (tamamlanmış - Section #28)
- Satıcı profil temel bilgileri (tamamlanmış - Section #29)
- Satıcı seviye sistemi (tamamlanmış - Section #30)
- Sipariş oluşturma ve ödeme akışı (008-orders-cart.md task'ında)
- Frontend public satıcı sayfası (020-frontend-ux.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Seller Menu` (Satıcı Menü - yeni)
- `Seller Workspace` (Satıcı Workspace - yeni, Frappe Workspace extension)
- `Seller Dashboard Card` (Dashboard Kart Tanımları - yeni, isteğe bağlı)
- `Sub Order` (Alt Sipariş - mevcut, satıcı view ekleme)
- `Return Request` (İade Talebi - mevcut, satıcı view ekleme)
- `Seller` (Satıcı - mevcut, workspace ilişkisi)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── seller_menu/
│   │   │   ├── seller_menu.json           # DocType tanımı
│   │   │   └── seller_menu.py             # menü logic
│   │   ├── sub_order/
│   │   │   └── sub_order_list.js          # satıcı list view override
│   │   └── return_request/
│   │       └── return_request_list.js     # satıcı list view override
│   ├── workspace/
│   │   └── seller_workspace/
│   │       └── seller_workspace.json      # Workspace tanımı (JSON-only)
│   ├── page/
│   │   └── seller_dashboard/
│   │       ├── seller_dashboard.json      # Dashboard page
│   │       ├── seller_dashboard.js        # Dashboard frontend
│   │       └── seller_dashboard.py        # Dashboard API
│   ├── api/
│   │   ├── seller_panel_api.py            # Panel API'leri
│   │   └── seller_customer_api.py         # Müşteri listesi API
│   └── report/
│       └── seller_customers/
│           ├── seller_customers.json      # Rapor tanımı
│           └── seller_customers.py        # Müşteri raporu logic
├── fixtures/
│   └── seller_menu.json                   # Varsayılan menü öğeleri
└── public/
    └── js/
        └── seller_panel/
            ├── dashboard_widgets.js       # Widget komponentleri
            └── menu_handler.js            # Menü işleyici
```

### Kabul Kriterleri

1. `Seller Workspace` Frappe Workspace oluşturulabilmeli (JSON konfigürasyonunda shortcuts, cards, charts tanımları) ve satıcı rolüne `Role Permission` ile atanabilmeli
2. Satıcı sadece kendi verilerini görebilmeli (`Listing`, `SKU`, `Sub Order`, `Review`, `Media Asset` DocType'larında satıcı bazlı filtreleme)
3. `User Permission` kuralları ile veri izolasyonu sağlanmalı (`allow: Seller`, `applicable_for` listesinde ilgili DocType'lar tanımlı olmalı)
4. `Seller Menu` DocType menü hiyerarşisi desteklemeli (`parent_menu` self-reference Link Field, `label`, `icon`, `order`, `is_active` field'ları ile dropdown menü yapısı)
5. Dashboard Number Card'ları güncel metrikleri göstermeli (Toplam Satış, Sipariş Sayısı, Ortalama Puan, Bekleyen Sipariş, İade Oranı - `Sub Order` ve `Seller Metrics` verilerinden)
6. Satıcı kendi müşterilerini listeleyebilmeli (`Seller Customer` Virtual DocType veya Report ile `Sub Order` üzerinden sipariş veren alıcılar görüntülenebilmeli)
7. `Sub Order` sipariş listesi satıcı filtrelemesiyle çalışmalı (satıcı-specific `list_view` ayarları ile durum filtreleri: Bekliyor, İşleniyor, Kargoda, Teslim)
8. `Return Request` iade talepleri satıcı perspektifinden görüntülenebilmeli (satıcı-specific list view ve workflow durumları: Bekliyor, İnceleniyor, Onaylandı, Reddedildi)
9. Sayfa tasarlama için banner ve tab menüleri çalışmalı (banner alanı, içerik sekmeleri: Anasayfa/Ürünler/Hakkımızda, tema seçimi: renk/logo)
10. Read-only field'lar admin/satıcı ayrımına göre çalışmalı (`order_id`, `seller`, `commission_rate` gibi alanlar satıcı için read-only, admin için editable)
11. Workspace shortcuts doğru sayfalara yönlendirmeli (Siparişler→`Sub Order` list, Ürünler→`Listing` list, İadeler→`Return Request` list, Müşteriler→Seller Customer raporu)
12. Dashboard Chart widget'ları `Seller Metrics` DocType verilerini kullanmalı (aylık satış trend grafiği, performans göstergeleri `Seller Metrics.performance_score` alanından)

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (seller, user) |
| `Child Table` | DocType içinde tablo yapısı (Seller Menu items) |
| `Scheduled Job` | Zamanlanmış arka plan görevi (dashboard refresh) |
| `Workflow` | Doküman durum geçişleri (iade workflow'u) |
| `Notification` | Bildirim şablonu (yeni sipariş, iade talebi) |
| `User Permission` | Kullanıcı bazlı veri filtreleme (satıcı izolasyonu) |
| `Report Builder` | Frappe rapor oluşturma aracı (müşteri raporu) |
| `Server Script` | Sunucu tarafı Python logic |
| `Computed Field` | Hesaplanan alan (dashboard metrikleri) |
| `Workspace` | Frappe modül ana sayfası (shortcuts, cards, charts) |
| `Role Permission` | Rol bazlı DocType erişim izinleri |
| `Number Card` | Dashboard'da tek değer gösteren kart |
| `Chart` | Dashboard'da grafik widget'ı |
| `List View` | DocType liste görünümü özelleştirme |
| `Virtual DocType` | Veritabanı tablosu olmayan, API-driven DocType |

### Satıcı Workspace Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                      SELLER WORKSPACE                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ SHORTCUTS                                                    │   │
│  ├─────────────────────────────────────────────────────────────┤   │
│  │  [📦 Ürünlerim]  [📋 Siparişlerim]  [↩️ İadeler]  [👥 Müşteriler] │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌──────────────────────┐  ┌──────────────────────┐               │
│  │ 📊 NUMBER CARDS      │  │ 📈 CHARTS            │               │
│  ├──────────────────────┤  ├──────────────────────┤               │
│  │                      │  │                      │               │
│  │  Toplam Satış        │  │  Aylık Satış Grafiği │               │
│  │  ₺45,230.00          │  │  ████████████        │               │
│  │  ▲ +12% vs geçen ay  │  │  █████████           │               │
│  │                      │  │  ████████████████    │               │
│  │  Sipariş Sayısı      │  │                      │               │
│  │  127                 │  │  Oca  Şub  Mar  Nis  │               │
│  │  ▲ +8%               │  │                      │               │
│  │                      │  └──────────────────────┘               │
│  │  Bekleyen Sipariş    │                                         │
│  │  23 ⚠️               │  ┌──────────────────────┐               │
│  │                      │  │ Son Siparişler       │               │
│  │  Ortalama Puan       │  ├──────────────────────┤               │
│  │  ⭐ 4.7 / 5.0        │  │ #ORD-001  ₺350 Yeni  │               │
│  │                      │  │ #ORD-002  ₺120 Kargo │               │
│  │  İade Oranı          │  │ #ORD-003  ₺890 İşlem │               │
│  │  2.3%                │  │ ...                  │               │
│  └──────────────────────┘  └──────────────────────┘               │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Menü Hiyerarşisi Örneği

```
┌─────────────────────────────────────────────────────────────────────┐
│                    SATICI PANEL MENÜ YAPISI                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  📊 Dashboard                                                       │
│                                                                     │
│  📦 Ürünler ▼                                                       │
│     ├── Tüm Ürünler (Listing)                                       │
│     ├── SKU Yönetimi                                                │
│     ├── Stok Durumu                                                 │
│     └── Yeni Ürün Ekle                                              │
│                                                                     │
│  📋 Siparişler ▼                                                    │
│     ├── Tüm Siparişler                                              │
│     ├── Bekleyen Siparişler                                         │
│     ├── Kargoda Olanlar                                             │
│     └── Tamamlananlar                                               │
│                                                                     │
│  👥 Müşteriler                                                      │
│                                                                     │
│  ↩️ İadeler ▼                                                       │
│     ├── İade Talepleri                                              │
│     └── İade Geçmişi                                                │
│                                                                     │
│  📈 Raporlar ▼                                                      │
│     ├── Satış Raporu                                                │
│     ├── Performans Raporu                                           │
│     └── Müşteri Analizi                                             │
│                                                                     │
│  ⚙️ Ayarlar ▼                                                       │
│     ├── Mağaza Bilgileri                                            │
│     ├── Sayfa Tasarımı                                              │
│     └── Bildirim Tercihleri                                         │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### User Permission Konfigürasyonu

```python
# Satıcı veri izolasyonu için User Permission örneği

# Her satıcı sadece kendi verilerini görsün
def apply_seller_permissions(user, seller):
    """
    Satıcı kullanıcısına User Permission uygula.
    Bu sayede satıcı sadece kendi kayıtlarını görebilir.
    """
    doctypes_to_restrict = [
        "Listing",
        "SKU",
        "Sub Order",
        "Return Request",
        "Media Asset",
        "Seller Metrics"
    ]

    for doctype in doctypes_to_restrict:
        frappe.get_doc({
            "doctype": "User Permission",
            "user": user,
            "allow": "Seller",
            "for_value": seller,
            "apply_to_all_doctypes": 0,
            "applicable_for": doctype
        }).insert()
```

### Dashboard Number Card Tanımları

```json
{
  "seller_total_sales": {
    "document_type": "Sub Order",
    "function": "Sum",
    "aggregate_function_based_on": "grand_total",
    "filters_json": "[['Sub Order', 'seller', '=', 'session_user_seller']]",
    "timespan": "This Month"
  },
  "seller_order_count": {
    "document_type": "Sub Order",
    "function": "Count",
    "filters_json": "[['Sub Order', 'seller', '=', 'session_user_seller']]",
    "timespan": "This Month"
  },
  "seller_pending_orders": {
    "document_type": "Sub Order",
    "function": "Count",
    "filters_json": "[['Sub Order', 'seller', '=', 'session_user_seller'], ['Sub Order', 'status', '=', 'Pending']]"
  }
}
```

### Satıcı Müşteri Listesi Sorgusu

```sql
-- Satıcının kendi müşterilerini listele
SELECT DISTINCT
    buyer.name,
    buyer.buyer_name,
    COUNT(so.name) as order_count,
    SUM(so.grand_total) as total_spent,
    MAX(so.creation) as last_order_date
FROM `tabBuyer` buyer
INNER JOIN `tabSub Order` so ON so.buyer = buyer.name
WHERE so.seller = %(current_seller)s
GROUP BY buyer.name
ORDER BY total_spent DESC
```

### Read-Only Field Ayrımı

```
┌─────────────────────────────────────────────────────────────────────┐
│              READ-ONLY FIELD KURALARI                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Field               │ Admin  │ Satıcı │ Açıklama                   │
│  ────────────────────┼────────┼────────┼───────────────────────────│
│  order_id            │ Edit   │ Read   │ Sipariş ID değiştirilemez  │
│  creation_date       │ Read   │ Read   │ Herkes için salt okunur    │
│  seller              │ Edit   │ Read   │ Satıcı ataması admin işi   │
│  status              │ Edit   │ Edit   │ Her iki rol değiştirebilir │
│  commission_rate     │ Edit   │ Read   │ Komisyon admin kontrolünde │
│  buyer_info          │ Read   │ Read   │ Alıcı bilgisi korumalı     │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 011-buyer-management.md (Alıcı paneli için benzer yapı kullanılabilir)
- 020-frontend-ux.md (Public satıcı sayfası için banner/menü veri kaynağı)

### Önerilen Uygulama Sırası

1. **Faz 1:** Satıcı Workspace temel yapısı ve shortcuts
2. **Faz 2:** User Permission ve Role Permission konfigürasyonu
3. **Faz 3:** Seller Menu DocType ve dropdown menü yapısı
4. **Faz 4:** Dashboard Number Cards ve Charts
5. **Faz 5:** Sipariş ve İade satıcı view'ları
6. **Faz 6:** Müşteri listesi ve raporu
7. **Faz 7:** Sayfa tasarlama ve özelleştirme özellikleri

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #51 Satıcı Paneli:
  - 1. Satıcı yetkilendirmeleri
  - 2. Satıcı sayfa tasarlama
  - 3. Satıcı menüleri
  - 4. Satıcı müşterileri
  - 5. Satıcı istatistik verileri
  - 6. Siparişler (satıcı perspektifi)
  - 7. İadeler (satıcı perspektifi)

- Ek Notlar:
  - SATICI PANELİ: menü items
  - Dashboard (alıcı ve satıcı için)
  - TR Tradehub sidebar HR menüsü gibi dropdown
  - Banner içindeki menü tabları
  - Media library => Her kullanıcı sadece kendi medyalarını görmeli

### Güvenlik Notları

1. **Kullanıcı Doğrulama (Authentication)**
   - Session bazlı satıcı belirleme güvenli olmalı
   - Tüm panel API'lerinde kullanıcı authentication kontrolü zorunlu
   - Token/session expiry mekanizması aktif olmalı

2. **Veri İzolasyonu (User Permission)**
   - `User Permission` ile satıcı bazlı veri izolasyonu zorunlu
   - Satıcı başka satıcının verilerine erişememeli
   - `Listing`, `SKU`, `Sub Order`, `Review`, `Media Asset` DocType'larında filtreleme

3. **Sunucu Tarafı Validasyon (Server-side Validation)**
   - API endpoint'lerinde seller ID sunucu tarafında doğrulanmalı
   - Sipariş durumu değişikliklerinde geçerli state transition kontrolü
   - Müşteri verileri sorgularında satıcı filtresi backend'de uygulanmalı

4. **Yetkilendirme Kontrolleri (Authorization)**
   - Read-only field'lar için admin/satıcı ayrımı zorunlu
   - Admin override yetkisi Role Permission ile kısıtlanmalı
   - Menü erişim yetkileri Workspace seviyesinde tanımlanmalı

5. **Denetim İzi (Audit Trail)**
   - Admin override işlemleri audit trail ile izlenmeli
   - Sipariş durumu değişikliklerinde log kaydı
   - Müşteri verisi erişimlerinde KVKK uyumlu kayıt tutma

6. **Rate Limiting (Scheduled Jobs)**
   - Dashboard widget refresh için interval limiti
   - Müşteri listesi API'sinde sayfalama zorunlu
   - Toplu sipariş güncelleme işlemlerinde batch size kontrolü

**Ek: KVKK Uyumu**
- Müşteri kişisel bilgileri maskelenmiş gösterilmeli
- Müşteri iletişim bilgileri sadece sipariş bağlamında erişilebilir olmalı

---

*Task ID: 010*
*Kategori: Seller Panel*
*Oluşturulma Tarihi: 2026-01-30*
