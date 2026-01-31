# Task: Katalog - Listing ve SKU Yönetimi

## Özet

TR TradeHub pazaryeri platformu için ürün listeleme (Listing) ve stok birimi (SKU) yönetimi altyapısının oluşturulması. Bu task, ilan türleri, ürün kondisyonu, miktara bağlı fiyatlandırma, depo entegrasyonu, birim yönetimi, veri kalitesi skoru ve otomatik SKU üretimi gibi temel ürün yönetimi özelliklerini kapsar.

## Bağlam

- **Modül:** Catalog / Listing & SKU
- **Öncelik:** high
- **Tahmini Karmaşıklık:** complex
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 004-catalog-categories.md (kategori seçimi)

## Kapsam

### Yapılacaklar

#### A. Listing (İlan) Yönetimi

- [ ] `Listing` DocType'a ilan türü Select field ekle (satılık, kiralık, takas, hizmet)
- [ ] Ürün kondisyonu Select field ekle (yeni, demo ürün, sıfırlanmış, ikinci el)
- [ ] Sadece satıcıya verilen kategorilerden son kategoriyi seçebilme kısıtlaması
- [ ] İlişkili ürünler için Table MultiSelect field (cross-sell/up-sell)
- [ ] Miktara bağlı fiyat JSON field ve düzenleme arayüzü
- [ ] Listing görünüm şablonları (farklı listeleme biçimleri)

#### B. SKU (Stok Birimi) Yönetimi

- [ ] Ürün veri kalitesi skoru hesaplama (computed field)
- [ ] Profil gücü göstergesi (doluluk yüzdesi)
- [ ] Warehouse (Depo) DocType bağlantısı için Link field
- [ ] Depo-satıcı ilişkilendirmesi (satıcının kendi depolarını görebilmesi)
- [ ] Price List (Fiyat Listesi) entegrasyonu
- [ ] UOM (Unit of Measure) Select field (koli, kutu, adet, palet, kg, lt)
- [ ] Minimum satış miktarı field tanımla
- [ ] Miktar adımı (step) field tanımla (ör: 6'nın katları şeklinde satış)
- [ ] Miktara bağlı indirim tanımlama (quantity-based discount)

#### C. SKU Generator ve Ürün Özelleştirme

- [ ] Otomatik SKU Generator (naming series + custom logic)
- [ ] SKU formatı konfigürasyonu (prefix-category-sequence)
- [ ] Ürün özelleştirme seçenekleri için Child Table
- [ ] Özelleştirme kombinasyonlarından otomatik varyant oluşturma desteği

#### D. Child Table ve Hesaplamalar

- [ ] Child table hesaplama hook'larını düzelt (server script)
- [ ] Satır toplamı ve genel toplam senkronizasyonu
- [ ] Birim dönüşümü hesaplamaları (koli → adet)
- [ ] İndirim ve vergi hesaplama düzeltmeleri

#### E. JSON Alanları ve Editörler

- [ ] Miktara bağlı fiyat JSON yapısı tanımla
- [ ] JSON field için kullanıcı dostu editor arayüzü
- [ ] Manuel JSON düzenleme arayüzü (admin için)
- [ ] JSON validasyonu ve hata mesajları

### Kapsam Dışı

- Varyant yönetimi ve attribute set (006-catalog-attributes-variants.md task'ında)
- Media/resim yönetimi (007-catalog-media-assets.md task'ında)
- Kategori ağacı yapısı (004-catalog-categories.md task'ında)
- Frontend ürün detay sayfası (020-frontend-ux.md task'ında)
- Sipariş ve sepet entegrasyonu (008-orders-cart.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Listing` (İlan - mevcut, güncelleme)
- `SKU` (Stok Birimi - mevcut, güncelleme)
- `Product Customization Option` (Ürün Özelleştirme Seçeneği Child Table - yeni)
- `Quantity Price Rule` (Miktara Bağlı Fiyat Kuralı Child Table - yeni)
- `Related Product` (İlişkili Ürün Child Table - yeni)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── listing/
│   │   │   ├── listing.json              # listing_type, condition, related_products
│   │   │   └── listing.py                # kategori kısıtlama, JSON validasyon
│   │   ├── sku/
│   │   │   ├── sku.json                  # warehouse, price_list, uom, qty fields
│   │   │   └── sku.py                    # data quality score, SKU generator
│   │   ├── product_customization_option/
│   │   │   └── product_customization_option.json  # child table
│   │   ├── quantity_price_rule/
│   │   │   └── quantity_price_rule.json  # miktara bağlı fiyat child table
│   │   └── related_product/
│   │       └── related_product.json      # ilişkili ürün child table
│   ├── hooks/
│   │   └── sku_calculations.py           # child table hesaplama düzeltmeleri
│   └── public/
│       └── js/
│           └── json_editor.js            # JSON editor widget
└── fixtures/
    ├── uom.json                          # birim fixtures
    └── listing_type.json                 # ilan türü fixtures
```

### Kabul Kriterleri

1. Listing'e ilan türü (satılık/kiralık/takas/hizmet) atanabilmeli
2. Listing'e ürün kondisyonu (yeni/demo/ikinci el) atanabilmeli
3. Satıcı sadece kendisine atanmış kategorilerden seçim yapabilmeli
4. İlişkili ürünler child table ile seçilebilmeli
5. SKU'ya depo ve fiyat listesi bağlanabilmeli
6. Birim seçimi yapılabilmeli (koli/kutu/adet/kg/lt)
7. Minimum satış miktarı ve miktar adımı belirlenebilmeli
8. Miktara bağlı fiyat kuralları tanımlanabilmeli
9. SKU kodu otomatik olarak üretilmeli (generator)
10. Veri kalitesi skoru hesaplanmalı ve gösterilmeli
11. Child table hesaplamaları doğru çalışmalı (toplam güncellenmeli)
12. Miktara bağlı fiyat JSON'u kullanıcı dostu arayüzle düzenlenebilmeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (Warehouse, Price List) |
| `Table MultiSelect` | Çoklu seçim için tablo alan tipi |
| `Child Table` | DocType içinde tablo yapısı |
| `Computed Field` | Hesaplanan alan (veri kalitesi skoru) |
| `Naming Series` | Otomatik sıralı isimlendirme |
| `Server Script` | Sunucu tarafı Python hook'ları |
| `UOM` | Unit of Measure - Birim |

### İlan Türü Seçenekleri

| Değer | Açıklama |
|-------|----------|
| `sale` | Satılık |
| `rent` | Kiralık |
| `swap` | Takas |
| `service` | Hizmet |

### Ürün Kondisyonu Seçenekleri

| Değer | Açıklama |
|-------|----------|
| `new` | Yeni (sıfır ürün) |
| `demo` | Demo ürün (teşhir) |
| `refurbished` | Sıfırlanmış/Yenilenmiş |
| `used` | İkinci el |

### Miktara Bağlı Fiyat JSON Örneği

```json
{
  "quantity_rules": [
    {"min_qty": 1, "max_qty": 9, "price": 100, "discount_percent": 0},
    {"min_qty": 10, "max_qty": 49, "price": 95, "discount_percent": 5},
    {"min_qty": 50, "max_qty": 99, "price": 90, "discount_percent": 10},
    {"min_qty": 100, "max_qty": null, "price": 85, "discount_percent": 15}
  ],
  "currency": "TRY",
  "base_price": 100
}
```

### Veri Kalitesi Skoru Hesaplama

Önerilen skor hesaplama mantığı:

| Alan | Ağırlık | Açıklama |
|------|---------|----------|
| Ürün başlığı | 15% | Min 10 karakter |
| Açıklama | 20% | Min 100 karakter |
| Görseller | 25% | Min 3 görsel |
| Fiyat bilgisi | 15% | Fiyat girilmiş mi |
| Kategori | 10% | Kategori seçilmiş mi |
| Özellikler | 15% | Attribute'lar dolu mu |

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 006-catalog-attributes-variants.md (Varyant-SKU ilişkisi)
- 007-catalog-media-assets.md (SKU görselleri)
- 008-orders-cart.md (Sepete ekleme, stok kontrolü)
- 009-seller-management.md (Satıcı ürün yönetimi)

### Önerilen Uygulama Sırası

1. **Faz 1:** Listing DocType güncelleme (ilan türü, kondisyon, kategori kısıtlama)
2. **Faz 2:** SKU DocType güncelleme (depo, fiyat listesi, birimler)
3. **Faz 3:** Child table'lar oluşturma (özelleştirme, miktara bağlı fiyat, ilişkili ürün)
4. **Faz 4:** SKU Generator ve veri kalitesi skoru
5. **Faz 5:** Child table hesaplama düzeltmeleri
6. **Faz 6:** JSON editor arayüzü

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- **Section #35 Listeleme** (satır 499-510):
  - İlan türü → Kapsam A.1
  - Ürün kondisyonu (yeni, demo, sıfırlanmış, ikinci el) → Kapsam A.2
  - Miktara bağlı JSON → Kapsam A.5, E
  - İlişkili ürünler → Kapsam A.4

- **Section #36 SKU** (satır 511-532):
  - Ürün veri kalitesi kontrolü ve profil gücü → Kapsam B.1, B.2
  - Depo DocType ve satıcı bağlantısı → Kapsam B.3, B.4
  - Minimum satış miktarı, miktar adımı → Kapsam B.7, B.8
  - Miktara bağlı indirim → Kapsam B.9
  - Fiyat listesi entegrasyonu → Kapsam B.5
  - Birimler (koli/kutu/adet) → Kapsam B.6
  - Ürün özelleştirme ve otomatik SKU Generator → Kapsam C

- **Ek notlar:**
  - Satır 703/842: Child table hesaplamaları düzeltilmeli → Kapsam D
  - Satır 832: Manuel JSON'lar düzenlenecek → Kapsam E.3
  - Satır 796-802: Listing ve SKU = PIM entegrasyonu → Kapsam A, B genel

> **Doğrulama Notu:** Bu referanslar BIG TRADE HUB.md ana backlog dosyasına işaret etmektedir.
> Satır numaraları backlog'un 2026-01-30 tarihli versiyonuna göredir. Backlog güncellenirse
> satır numaralarının yeniden kontrol edilmesi önerilir.

---

*Task ID: 005*
*Kategori: Catalog - Listing & SKU*
*Oluşturulma Tarihi: 2026-01-30*
