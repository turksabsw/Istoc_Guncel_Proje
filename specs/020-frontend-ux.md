# Task: Frontend & UX - Filtre Sistemi, SEO ve Form Geliştirmeleri

## Özet

TR TradeHub pazaryeri platformu için frontend ve kullanıcı deneyimi iyileştirmelerinin gerçekleştirilmesi. Bu task, dinamik filtre yapılandırma sistemi, hedef segment tanımlama, SEO ve yapısal veri (JSON-LD) implementasyonu, PWA desteği, form özelleştirme araçları ve liste görünüm şablonlarını kapsar.

## Bağlam

- **Modül:** Frontend / UX
- **Öncelik:** low
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 004-catalog-categories.md (kategori filtreleri), 005-catalog-listing-sku.md (ürün listeleme)

## Kapsam

### Yapılacaklar

#### A. Filter Configuration Sistemi

- [ ] `Filter Configuration` DocType oluştur (filtre tanımları için)
- [ ] `filter_name` Data field ekle (filtre adı)
- [ ] `filter_type` Select field ekle (checkbox, slider, dropdown, range, color_picker)
- [ ] `data_source` Link field ekle (kategori, attribute, veya custom)
- [ ] `linked_doctype` Link field ekle (hangi DocType'tan veri çekilecek)
- [ ] `linked_field` Data field ekle (hangi field filtrelenecek)
- [ ] `display_order` Int field ekle (görüntüleme sırası)
- [ ] `is_active` Checkbox field ekle
- [ ] `show_count` Checkbox field ekle (her seçenekte kaç ürün var gösterimi)
- [ ] `is_collapsible` Checkbox field ekle (açılır/kapanır)
- [ ] `default_collapsed` Checkbox field ekle (varsayılan kapalı)

#### B. Filter Generator Engine

- [ ] `Filter Generator` server-side logic oluştur
- [ ] Kategori bazlı otomatik filtre üretimi
- [ ] Attribute bazlı dinamik filtre oluşturma
- [ ] Fiyat aralığı slider filtresi
- [ ] Stok durumu checkbox filtresi
- [ ] Marka multi-select filtresi
- [ ] Satıcı checkbox filtresi
- [ ] Konum/Şehir dropdown filtresi
- [ ] Filtre sonuç sayısı hesaplama (faceted search)

#### C. Filter Admin Panel

- [ ] Filtre yönetim arayüzü oluştur
- [ ] Sürükle-bırak ile filtre sıralama
- [ ] Kategori bazlı filtre ataması
- [ ] Filtre tipi önizleme
- [ ] Filtre performans metrikleri (en çok kullanılan filtreler)
- [ ] Bulk filtre aktif/pasif işlemi

#### D. Target Segment DocType

- [ ] `Target Segment` DocType oluştur (hedef kitle tanımlama)
- [ ] `segment_name` Data field ekle
- [ ] `segment_type` Select field ekle (demographic, industry, behavioral, custom)
- [ ] `description` Text field ekle
- [ ] `is_active` Checkbox field ekle
- [ ] `Target Segment Criteria` Child Table oluştur
- [ ] Kriter field'ları:
  - `criteria_type` - Select (age, gender, location, industry, order_history, tag)
  - `operator` - Select (equals, contains, greater_than, less_than, in_list)
  - `value` - Data
- [ ] Segment bazlı kullanıcı listesi çekme API

#### E. Demografik ve Sektör Hedefleme

- [ ] Yaş grubu tanımlama (18-24, 25-34, 35-44, 45-54, 55+)
- [ ] Cinsiyet hedefleme (erkek, kadın, belirtilmemiş)
- [ ] Konum hedefleme (şehir, bölge, ülke bazlı)
- [ ] Sektör hedefleme (B2B için iş kolları)
- [ ] Etiket bazlı hedefleme (user tag'leri)
- [ ] Takipçi/Takip edilen sistemi
- [ ] Segment kombinasyonları (AND/OR logic)

#### F. SEO Meta Tag Yönetimi

- [ ] `SEO Settings` DocType oluştur (global SEO ayarları)
- [ ] `default_title_template` Data field (örn: "{product_name} | TR TradeHub")
- [ ] `default_description_template` Text field
- [ ] `default_keywords` Data field
- [ ] `og_image_default` Attach Image field
- [ ] DocType bazlı meta tag override:
  - [ ] Category için SEO meta'ları
  - [ ] Product/Listing için SEO meta'ları
  - [ ] Seller için SEO meta'ları
  - [ ] Brand için SEO meta'ları

#### G. JSON-LD Yapısal Veri

- [ ] Schema.org uyumlu JSON-LD generator oluştur
- [ ] Product schema (ürün sayfaları için)
- [ ] Organization schema (satıcı/marka sayfaları)
- [ ] BreadcrumbList schema (navigasyon)
- [ ] AggregateRating schema (ürün değerlendirmeleri)
- [ ] Offer schema (fiyat ve stok bilgisi)
- [ ] FAQPage schema (SSS sayfaları)
- [ ] LocalBusiness schema (fiziksel mağazalar)
- [ ] JSON-LD template yönetimi

#### H. PWA Desteği

- [ ] Web App Manifest dosyası oluştur (manifest.json)
- [ ] `name`, `short_name`, `description` alanları
- [ ] `icons` - farklı boyutlarda ikon seti (72x72 - 512x512)
- [ ] `start_url`, `scope`, `display` ayarları
- [ ] `theme_color`, `background_color` ayarları
- [ ] Service Worker temel yapısı
- [ ] Offline sayfa desteği
- [ ] Cache stratejisi (static assets, API responses)
- [ ] Push notification altyapısı

#### I. Form Özelleştirme Geliştirmeleri

- [ ] `Form Customization` DocType geliştirmeleri
- [ ] Field bazlı görünürlük kuralları (depends_on)
- [ ] Koşullu zorunluluk (mandatory_depends_on)
- [ ] Field grouping ve section düzenlemesi
- [ ] Custom CSS injection desteği
- [ ] Form preview modu
- [ ] Rol bazlı field gizleme

#### J. DocType Rehber Sistemi

- [ ] `DocType Guide` DocType oluştur
- [ ] `linked_doctype` Link field (hangi DocType için)
- [ ] `guide_title` Data field
- [ ] `guide_content` Text Editor field (zengin içerik)
- [ ] `display_position` Select field (top, sidebar, modal)
- [ ] `is_active` Checkbox field
- [ ] `Field Guide` Child Table oluştur:
  - `fieldname` - Data (alan adı)
  - `help_text` - Text (yardım metni)
  - `placeholder` - Data (örnek değer)
  - `validation_hint` - Data (doğrulama ipucu)
- [ ] Form üzerinde ? (help) ve ! (required) işaretleri
- [ ] Tooltip ile detaylı açıklama gösterimi

#### K. JSON Field Editor Widget

- [ ] JSON field için görsel editör widget
- [ ] Syntax highlighting desteği
- [ ] JSON validation (real-time)
- [ ] Format/Beautify butonu
- [ ] Minify butonu
- [ ] JSON path explorer (ağaç görünümü)
- [ ] Schema-based autocomplete (opsiyonel)
- [ ] Import/Export JSON dosyası

#### L. JSON Generator Mini Uygulama

- [ ] JSON Generator Page oluştur
- [ ] Template seçimi (mevcut JSON yapıları)
- [ ] Form-based JSON oluşturma (alan alan)
- [ ] Preview panel (canlı önizleme)
- [ ] Kopyala/İndir butonları
- [ ] Geçmiş JSON'lar (recent)
- [ ] Sık kullanılanlar (favorites)
- [ ] DocType'a hızlı kaydetme

#### M. Liste Görünüm Şablonları

- [ ] `List View Template` DocType oluştur
- [ ] `template_name` Data field
- [ ] `template_type` Select field (grid, list, compact, card)
- [ ] `columns` JSON field (görüntülenecek kolonlar)
- [ ] `default_sort` Data field
- [ ] `rows_per_page` Int field
- [ ] `show_filters` Checkbox field
- [ ] `show_sidebar` Checkbox field
- [ ] Kullanıcı bazlı şablon tercihi kaydetme
- [ ] Grid view - resimli kart görünümü
- [ ] List view - detaylı satır görünümü
- [ ] Compact view - minimal bilgi görünümü

#### N. Filtre Paneli UX

- [ ] Collapsible/Expandable filtre paneli
- [ ] Mobile-friendly filtre drawer
- [ ] Aktif filtre chip'leri (temizle butonu ile)
- [ ] "Tümünü Temizle" butonu
- [ ] Filtre uygula/sıfırla butonları
- [ ] Filtre sayısı badge'i (kaç filtre aktif)
- [ ] Filtre preset'leri kaydetme (kullanıcı bazlı)
- [ ] Filtre URL parametreleri (paylaşılabilir linkler)

### Kapsam Dışı

- Ürün katalog yapısı (004-catalog-categories.md task'ında)
- Ürün listeleme ve SKU (005-catalog-listing-sku.md task'ında)
- Media asset yönetimi (007-catalog-media-assets.md task'ında)
- Rol bazlı erişim kontrolü (002-core-architecture.md task'ında)
- Review ve değerlendirme sistemi (014-reviews-moderation.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Filter Configuration` (Filtre Yapılandırması - yeni)
- `Target Segment` (Hedef Segment - yeni)
- `Target Segment Criteria` (Segment Kriteri Child Table - yeni)
- `SEO Settings` (SEO Ayarları - yeni)
- `DocType Guide` (DocType Rehberi - yeni)
- `Field Guide` (Alan Rehberi Child Table - yeni)
- `List View Template` (Liste Görünüm Şablonu - yeni)
- `Category` (Kategori - mevcut, güncelleme: filter assignments)
- `Listing` (İlan - mevcut, güncelleme: SEO fields)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── filter_configuration/
│   │   │   ├── filter_configuration.json    # DocType tanımı
│   │   │   └── filter_configuration.py      # filtre logic
│   │   ├── target_segment/
│   │   │   ├── target_segment.json          # DocType tanımı
│   │   │   └── target_segment.py            # segment logic
│   │   ├── target_segment_criteria/
│   │   │   └── target_segment_criteria.json # Child Table tanımı
│   │   ├── seo_settings/
│   │   │   ├── seo_settings.json            # DocType tanımı
│   │   │   └── seo_settings.py              # meta tag generator
│   │   ├── doctype_guide/
│   │   │   ├── doctype_guide.json           # DocType tanımı
│   │   │   └── doctype_guide.py             # rehber logic
│   │   ├── field_guide/
│   │   │   └── field_guide.json             # Child Table tanımı
│   │   └── list_view_template/
│   │       ├── list_view_template.json      # DocType tanımı
│   │       └── list_view_template.py        # template logic
│   ├── api/
│   │   ├── filter_api.py                    # Filtre API'leri
│   │   ├── segment_api.py                   # Segment API'leri
│   │   └── seo_api.py                       # SEO API'leri
│   ├── utils/
│   │   ├── filter_generator.py              # Filtre üretici
│   │   ├── json_ld_generator.py             # JSON-LD üretici
│   │   └── meta_tag_generator.py            # Meta tag üretici
│   ├── public/
│   │   ├── js/
│   │   │   ├── filter_panel.js              # Filtre paneli JS
│   │   │   ├── json_editor_widget.js        # JSON editör widget
│   │   │   └── list_view_switcher.js        # Görünüm değiştirici
│   │   ├── css/
│   │   │   ├── filter_panel.css             # Filtre paneli stili
│   │   │   └── list_views.css               # Liste görünüm stilleri
│   │   └── manifest.json                    # PWA manifest
│   ├── templates/
│   │   ├── includes/
│   │   │   ├── json_ld/
│   │   │   │   ├── product.html             # Product schema
│   │   │   │   ├── organization.html        # Organization schema
│   │   │   │   └── breadcrumb.html          # Breadcrumb schema
│   │   │   └── meta_tags.html               # Meta tag template
│   │   └── pages/
│   │       └── json_generator.html          # JSON generator sayfası
│   ├── www/
│   │   └── json-generator.py                # JSON generator page controller
│   └── hooks.py                             # PWA ve asset konfigürasyonları
├── public/
│   ├── icons/                               # PWA ikonları
│   │   ├── icon-72x72.png
│   │   ├── icon-96x96.png
│   │   ├── icon-128x128.png
│   │   ├── icon-144x144.png
│   │   ├── icon-152x152.png
│   │   ├── icon-192x192.png
│   │   ├── icon-384x384.png
│   │   └── icon-512x512.png
│   └── service-worker.js                    # Service Worker
└── fixtures/
    ├── filter_configuration.json            # varsayılan filtreler
    ├── seo_settings.json                    # varsayılan SEO ayarları
    └── list_view_template.json              # varsayılan şablonlar
```

### Kabul Kriterleri

1. Filter Configuration DocType'tan yeni filtre tanımlanabilmeli
2. Filtre tipi seçimine göre uygun UI component render edilmeli (slider, checkbox, dropdown)
3. Admin panelinden filtre sıralaması ve aktifliği yönetilebilmeli
4. Target Segment oluşturulabilmeli ve kriterlere göre kullanıcı listesi çekilebilmeli
5. SEO meta tag'lar otomatik oluşturulmalı (title, description, og:image)
6. JSON-LD yapısal veri ürün sayfalarında doğru schema ile render edilmeli
7. PWA olarak "Ana Ekrana Ekle" seçeneği görünmeli
8. DocType'lar için help tooltip'leri görüntülenmeli
9. JSON alanları görsel editör ile düzenlenebilmeli (syntax highlighting aktif)
10. JSON Generator'dan yeni JSON oluşturulup kopyalanabilmeli
11. Liste görünümü şablonlar arasında geçiş yapılabilmeli (grid, list, compact)
12. Filtre paneli mobilde drawer olarak açılabilmeli
13. Aktif filtreler chip olarak görünmeli ve tek tıkla temizlenebilmeli
14. Filtre URL parametreleri ile paylaşılabilir link oluşturulabilmeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Page` | Özel sayfa (json_generator için) |
| `Widget` | UI bileşeni (json_editor_widget) |
| `Client Script` | Frontend JavaScript logic |
| `depends_on` | Koşullu görünürlük |
| `mandatory_depends_on` | Koşullu zorunluluk |
| `fetch_from` | Otomatik değer çekme |
| `Service Worker` | PWA offline desteği |
| `Jinja Template` | HTML template (meta tags için) |

### Filtre Sistemi Mimarisi

```
┌─────────────────────────────────────────────────────────────────────┐
│                      Filter System Architecture                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐  │
│  │  Filter Config  │    │ Filter Generator│    │  Filter Panel   │  │
│  │    (DocType)    │───▶│    (Server)     │───▶│     (UI)        │  │
│  └─────────────────┘    └─────────────────┘    └─────────────────┘  │
│           │                      │                      │            │
│           │                      ▼                      │            │
│           │              ┌───────────────┐              │            │
│           │              │ Faceted Search│              │            │
│           │              │   (Counts)    │              │            │
│           │              └───────────────┘              │            │
│           │                      │                      │            │
│           ▼                      ▼                      ▼            │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │                     Filter Types                              │   │
│  ├──────────────────────────────────────────────────────────────┤   │
│  │  □ Checkbox       ├──────┤ Slider        ▼ Dropdown          │   │
│  │  ├── Marka A (45) │ ₺0   │               ├── Tümü            │   │
│  │  ├── Marka B (32) │──────│ ₺10000        ├── Seçenek 1       │   │
│  │  └── Marka C (18) │      │               └── Seçenek 2       │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  Filtre Akışı:                                                       │
│  1. Admin filtre yapılandırmasını tanımlar                          │
│  2. Generator kategori/ürün bazlı filtreleri üretir                 │
│  3. UI component'ları filtreleri render eder                        │
│  4. Kullanıcı filtre seçer → URL güncellenir → Liste filtrelenir    │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

### SEO ve JSON-LD Yapısı

```
┌─────────────────────────────────────────────────────────────────────┐
│                      SEO & Structured Data                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │ Meta Tags (HTML Head)                                          │  │
│  ├───────────────────────────────────────────────────────────────┤  │
│  │ <title>Ürün Adı | TR TradeHub</title>                          │  │
│  │ <meta name="description" content="Ürün açıklaması...">         │  │
│  │ <meta property="og:title" content="Ürün Adı">                  │  │
│  │ <meta property="og:image" content="https://...product.jpg">    │  │
│  │ <meta property="og:type" content="product">                    │  │
│  │ <link rel="canonical" href="https://...product-url">           │  │
│  └───────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │ JSON-LD (Schema.org)                                           │  │
│  ├───────────────────────────────────────────────────────────────┤  │
│  │ <script type="application/ld+json">                            │  │
│  │ {                                                              │  │
│  │   "@context": "https://schema.org",                            │  │
│  │   "@type": "Product",                                          │  │
│  │   "name": "Ürün Adı",                                          │  │
│  │   "image": "https://...product.jpg",                           │  │
│  │   "description": "Ürün açıklaması",                            │  │
│  │   "brand": {                                                   │  │
│  │     "@type": "Brand",                                          │  │
│  │     "name": "Marka Adı"                                        │  │
│  │   },                                                           │  │
│  │   "offers": {                                                  │  │
│  │     "@type": "Offer",                                          │  │
│  │     "price": "199.99",                                         │  │
│  │     "priceCurrency": "TRY",                                    │  │
│  │     "availability": "InStock"                                  │  │
│  │   },                                                           │  │
│  │   "aggregateRating": {                                         │  │
│  │     "@type": "AggregateRating",                                │  │
│  │     "ratingValue": "4.5",                                      │  │
│  │     "reviewCount": "89"                                        │  │
│  │   }                                                            │  │
│  │ }                                                              │  │
│  │ </script>                                                      │  │
│  └───────────────────────────────────────────────────────────────┘  │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

### PWA Manifest Örneği

```json
{
  "name": "TR TradeHub - B2B Pazaryeri",
  "short_name": "TR TradeHub",
  "description": "Türkiye'nin B2B Pazaryeri Platformu",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#1a73e8",
  "icons": [
    {
      "src": "/assets/tr_trade_hub/icons/icon-192x192.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "/assets/tr_trade_hub/icons/icon-512x512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ]
}
```

### JSON Editor Widget Örneği

```
┌─────────────────────────────────────────────────────────────────────┐
│                       JSON Field Editor                              │
├─────────────────────────────────────────────────────────────────────┤
│  [Format] [Minify] [Copy] [Download]              [Tree View] [Raw] │
├─────────────────────────────────────────────────────────────────────┤
│  1 │ {                                                              │
│  2 │   "filter_options": {                                          │
│  3 │     "show_count": true,                                        │
│  4 │     "collapsible": true,                                       │
│  5 │     "default_expanded": ["brand", "price"],                    │
│  6 │     "max_visible": 5,                                          │
│  7 │     "show_more_button": true                                   │
│  8 │   },                                                           │
│  9 │   "display_options": {                                         │
│ 10 │     "columns": 2,                                              │
│ 11 │     "show_images": true                                        │
│ 12 │   }                                                            │
│ 13 │ }                                                              │
├─────────────────────────────────────────────────────────────────────┤
│  ✓ Valid JSON                              Lines: 13 │ Size: 342B   │
└─────────────────────────────────────────────────────────────────────┘
```

### Liste Görünüm Şablonları

```
┌─────────────────────────────────────────────────────────────────────┐
│                    List View Templates                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Görünüm Seçici: [▦ Grid] [≡ List] [▤ Compact]                       │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────────┐│
│  │ GRID VIEW                                                        ││
│  │ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐            ││
│  │ │  [IMG]   │ │  [IMG]   │ │  [IMG]   │ │  [IMG]   │            ││
│  │ │ Ürün A   │ │ Ürün B   │ │ Ürün C   │ │ Ürün D   │            ││
│  │ │ ₺199.00  │ │ ₺249.00  │ │ ₺149.00  │ │ ₺299.00  │            ││
│  │ │ ★★★★☆    │ │ ★★★★★    │ │ ★★★☆☆    │ │ ★★★★☆    ││            ││
│  │ └──────────┘ └──────────┘ └──────────┘ └──────────┘            ││
│  └─────────────────────────────────────────────────────────────────┘│
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────────┐│
│  │ LIST VIEW                                                        ││
│  │ ┌─────────────────────────────────────────────────────────────┐ ││
│  │ │ [IMG] │ Ürün A │ Açıklama... │ ₺199.00 │ ★★★★☆ │ [Sepete]  │ ││
│  │ └─────────────────────────────────────────────────────────────┘ ││
│  │ ┌─────────────────────────────────────────────────────────────┐ ││
│  │ │ [IMG] │ Ürün B │ Açıklama... │ ₺249.00 │ ★★★★★ │ [Sepete]  │ ││
│  │ └─────────────────────────────────────────────────────────────┘ ││
│  └─────────────────────────────────────────────────────────────────┘│
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────────┐│
│  │ COMPACT VIEW                                                     ││
│  │  Ürün A - ₺199.00 │ Ürün B - ₺249.00 │ Ürün C - ₺149.00        ││
│  │  Ürün D - ₺299.00 │ Ürün E - ₺179.00 │ Ürün F - ₺229.00        ││
│  └─────────────────────────────────────────────────────────────────┘│
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

### Filtre Paneli UX

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Filter Panel UX                                  │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────┐  ┌────────────────────────────────────────┐   │
│  │ FİLTRELER [X]    │  │ Aktif Filtreler:                        │   │
│  │                  │  │ [Marka: Apple ×] [Fiyat: ₺500-₺2000 ×]  │   │
│  │ ▼ Kategori       │  │ [Stok: Var ×]          [Tümünü Temizle] │   │
│  │   □ Elektronik   │  └────────────────────────────────────────┘   │
│  │   □ Bilgisayar   │                                               │
│  │   □ Telefon (45) │  ┌────────────────────────────────────────┐   │
│  │                  │  │                                          │   │
│  │ ▼ Fiyat Aralığı  │  │            Ürün Listesi                  │   │
│  │   ₺0 ───●────    │  │                                          │   │
│  │        ₺5000     │  │    (Filtre uygulanmış sonuçlar)          │   │
│  │   [Uygula]       │  │                                          │   │
│  │                  │  │                                          │   │
│  │ ► Marka (+)      │  │                                          │   │
│  │ ► Satıcı (+)     │  │                                          │   │
│  │ ► Stok Durumu    │  │                                          │   │
│  │   ○ Tümü         │  │                                          │   │
│  │   ● Stokta Var   │  │                                          │   │
│  │   ○ Tükendi      │  │                                          │   │
│  └──────────────────┘  └────────────────────────────────────────┘   │
│                                                                       │
│  Mobile Drawer:                                                      │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │ [Filtreler ▾] (2 filtre aktif)                                  │ │
│  │ Drawer aşağıdan yukarı açılır                                   │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki iyileştirmeler yapılabilir:

- 004-catalog-categories.md (Kategori bazlı filtre preset'leri)
- 005-catalog-listing-sku.md (Ürün SEO meta tag'ları)
- 009-seller-management.md (Satıcı profil SEO'su)
- 014-reviews-moderation.md (Review AggregateRating JSON-LD)

### Önerilen Uygulama Sırası

1. **Faz 1:** Filter Configuration DocType ve temel filtre tipleri
2. **Faz 2:** Filter Generator Engine ve faceted search
3. **Faz 3:** Filter Admin Panel ve sıralama
4. **Faz 4:** Target Segment DocType ve kriterleri
5. **Faz 5:** SEO Settings ve meta tag generator
6. **Faz 6:** JSON-LD generator ve şablonları
7. **Faz 7:** PWA manifest ve service worker
8. **Faz 8:** Form özelleştirme ve DocType rehberleri
9. **Faz 9:** JSON editor widget
10. **Faz 10:** JSON Generator mini uygulama
11. **Faz 11:** Liste görünüm şablonları
12. **Faz 12:** Filtre paneli UX ve mobile drawer

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #46 Filtre Ayarları:
  - Filter generator engine
  - Filtre sıralama
  - Gösterim şekli (checkbox, slider, dropdown)
  - Facets yapısı
  - Admin yönetimi

- Section #48 Hedef Segment:
  - Demografik segmentasyon
  - Sektör segmentasyonu
  - Etiket bazlı hedefleme
  - Takipçi sistemi
  - Target Segment DocType

- Ek Notlar:
  - Satır 980: SEO, JSON-LD, schema
  - Satır 982: Headless frontend PWA uyumlu manifest
  - Satır 984: Resimler sol tarafta başlık altında
  - Satır 986: Farklı listeleme biçimleri
  - Satır 988: Filtre paneli açılıp kapanabilmeli
  - Satır 706: Manuel JSON'lar düzenlenecek
  - Satır 690: Form özelleştirme sayfası gerekli
  - Satır 694: Her DocType için rehber
  - Satır 696: Her field için rehber (? ve ! detaylı placeholder)
  - Satır 698: JSON alanlar için generator mini app

### Performans Notları

- Filtre sayısı hesaplaması (facets) cache'lenmeli
- JSON-LD render'ı sayfa yüküne ek yük getirmemeli (lazy load)
- Service Worker static asset'leri agresif cache'lemeli
- Liste görünümü değişimi client-side olmalı (server round-trip yok)
- Filtre paneli state'i URL'de tutulmalı (geri tuşu desteği)

### Güvenlik Notları

- JSON editor XSS koruması içermeli
- SEO meta tag'larda HTML escape uygulanmalı
- Service Worker sadece aynı origin'den cache yapmalı
- Segment kriterleri admin tarafından kısıtlanabilmeli
- Filter configuration sadece admin rolü tarafından düzenlenebilmeli

---

*Task ID: 020*
*Kategori: Frontend & UX*
*Oluşturulma Tarihi: 2026-01-30*
