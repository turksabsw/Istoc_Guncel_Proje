# Task: Katalog - Attribute Set ve Varyant Yönetimi

## Özet

TR TradeHub pazaryeri platformu için ürün özellik setleri (Attribute Set), attribute gruplandırma, miras alma mekanizması ve varyant yönetimi altyapısının oluşturulması. Bu task, farklı ürün kategorilerinin kendine özgü özelliklerini tanımlayabilmesini, özellik setlerinin kategoriler arasında miras alınabilmesini ve eksik varyant talep/onay süreçlerini kapsar.

## Bağlam

- **Modül:** Catalog / Attributes & Variants
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 004-catalog-categories.md (kategori yapısı), 005-catalog-listing-sku.md (SKU-varyant ilişkisi)

## Kapsam

### Yapılacaklar

#### A. Attribute Set DocType

- [ ] `Attribute Set` DocType oluştur (ürün özellik setleri için)
- [ ] Set adı, açıklama ve durum field'ları tanımla
- [ ] `parent_attribute_set` Link Field ekle (miras alma için)
- [ ] Miras alma mantığı: parent set'ten özellikleri otomatik devral
- [ ] Miras alınan ve özgün özellikleri ayırt edebilme (inherited vs local)
- [ ] Kategori-Attribute Set ilişkilendirmesi (hangi set hangi kategoride)

#### B. Attribute Group (Özellik Gruplandırma)

- [ ] `Attribute Group` DocType oluştur (özellik grupları için)
- [ ] Grup adı, sıralama (sort_order) ve görünüm ayarları
- [ ] Görünüm modu: collapsed (kapalı) veya expanded (açık) başlangıç durumu
- [ ] Attribute Set'e grup atama mekanizması
- [ ] Grupların ürün detay sayfasında tab/accordion olarak gösterimi için altyapı

#### C. Attribute Değer Tanımları

- [ ] `Attribute Item` Child Table oluştur (Attribute Set içinde)
- [ ] Attribute adı, tipi (Text, Select, Number, Boolean, Date) ve zorunluluk
- [ ] Select tipi için `Attribute Value` DocType (değer listesi)
- [ ] Varsayılan değer tanımlama
- [ ] Validasyon kuralları (min/max, regex, custom)
- [ ] Attribute görünürlük ayarları (frontend'de göster/gizle)

#### D. Çoklu Attribute Set Desteği

- [ ] Bir ürüne birden fazla Attribute Set atanabilmesi
- [ ] `Product Attribute Set` Child Table (ürün DocType'ında)
- [ ] Set öncelik sıralaması (attribute çakışmalarında hangisi geçerli)
- [ ] Çoklu set'ten gelen attribute'ları birleştirme mantığı
- [ ] Attribute Set kombinasyonlarının yönetimi

#### E. Varyant Talep ve Onay Sistemi

- [ ] `Variant Request` DocType oluştur (eksik varyant talebi)
- [ ] Talep eden satıcı, hedef marka sahibi Link Field'ları
- [ ] Talep edilen varyant bilgileri (özellik değerleri)
- [ ] Varyant onay workflow'u oluştur (Pending → Approved/Rejected)
- [ ] Marka sahibi onay mekanizması ve yetkilendirme
- [ ] Onaylanan varyantın otomatik oluşturulması

#### F. Attribute-SKU İlişkisi

- [ ] SKU'ya attribute değerlerini atama mekanizması
- [ ] Attribute kombinasyonlarından otomatik varyant (SKU) oluşturma desteği
- [ ] Configurable product mantığı (ana ürün + varyantlar)
- [ ] Varyant attribute'larının filtreleme için indekslenmesi

### Kapsam Dışı

- Kategori ağacı yapısı (004-catalog-categories.md task'ında)
- Listing/SKU temel özellikleri (005-catalog-listing-sku.md task'ında)
- Media/resim yönetimi (007-catalog-media-assets.md task'ında)
- Frontend filtre arayüzü (020-frontend-ux.md task'ında)
- Marka sahipliği ve BuyBox mantığı (017-buybox-brand.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Attribute Set` (Özellik Seti - yeni)
- `Attribute Group` (Özellik Grubu - yeni)
- `Attribute Item` (Özellik Kalemi Child Table - yeni)
- `Attribute Value` (Özellik Değeri - yeni)
- `Product Attribute Set` (Ürün Özellik Seti Child Table - yeni)
- `Variant Request` (Varyant Talebi - yeni)
- `SKU` (Stok Birimi - mevcut, güncelleme)
- `Listing` (İlan - mevcut, güncelleme)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── attribute_set/
│   │   │   ├── attribute_set.json            # DocType tanımı
│   │   │   └── attribute_set.py              # miras alma logic
│   │   ├── attribute_group/
│   │   │   ├── attribute_group.json          # grup tanımı
│   │   │   └── attribute_group.py            # sıralama logic
│   │   ├── attribute_item/
│   │   │   └── attribute_item.json           # child table
│   │   ├── attribute_value/
│   │   │   ├── attribute_value.json          # select değerleri
│   │   │   └── attribute_value.py            # validasyon
│   │   ├── product_attribute_set/
│   │   │   └── product_attribute_set.json    # ürün-set ilişkisi child table
│   │   ├── variant_request/
│   │   │   ├── variant_request.json          # varyant talebi
│   │   │   └── variant_request.py            # onay workflow hooks
│   │   ├── sku/
│   │   │   └── sku.py                        # attribute değer atama
│   │   └── listing/
│   │       └── listing.py                    # attribute set seçimi
│   ├── workflow/
│   │   └── variant_request_workflow.json     # onay workflow tanımı
│   └── public/
│       └── js/
│           └── attribute_editor.js           # attribute form widget
└── fixtures/
    ├── attribute_set.json                    # örnek attribute setleri
    └── attribute_group.json                  # örnek gruplar
```

### Kabul Kriterleri

1. Attribute Set oluşturulabilmeli ve kategoriye atanabilmeli
2. Bir Attribute Set başka bir set'ten miras alabilmeli (parent-child)
3. Miras alınan attribute'lar görsel olarak ayırt edilebilmeli
4. Bir ürüne birden fazla Attribute Set atanabilmeli
5. Attribute'lar gruplandırılabilmeli (Attribute Group)
6. Attribute tipleri doğru çalışmalı (Text, Select, Number, Boolean, Date)
7. Select tipi attribute için değer listesi tanımlanabilmeli
8. Satıcı eksik varyant talebi gönderebilmeli
9. Marka sahibi varyant taleplerini onaylayabilmeli/reddedebilmeli
10. Onaylanan varyant otomatik oluşturulabilmeli
11. SKU'ya attribute değerleri atanabilmeli
12. Attribute kombinasyonlarından varyant oluşturulabilmeli

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (parent_attribute_set) |
| `Child Table` | DocType içinde tablo yapısı (Attribute Item) |
| `Table MultiSelect` | Çoklu seçim için tablo alan tipi |
| `Workflow` | Belge durumu geçişleri (Varyant onay) |
| `Controller Hooks` | DocType Python logic (validate, before_save) |
| `Select Field` | Açılır liste seçimi |

### Attribute Tipleri

| Tip | Açıklama | Örnek |
|-----|----------|-------|
| `Text` | Serbest metin girişi | Ürün açıklaması |
| `Select` | Sabit değer listesinden seçim | Renk, Beden |
| `Number` | Sayısal değer (int/float) | Ağırlık, Uzunluk |
| `Boolean` | Evet/Hayır | Garanti var mı |
| `Date` | Tarih değeri | Üretim tarihi |

### Miras Alma Mekanizması (Inheritance)

```
┌─────────────────────────────────────┐
│ Genel Elektronik (Parent Set)       │
│ ─────────────────────────────────── │
│ • Marka (Text)                      │
│ • Garanti Süresi (Number)           │
│ • Menşei (Select)                   │
└─────────────────┬───────────────────┘
                  │ inherits
                  ▼
┌─────────────────────────────────────┐
│ Cep Telefonu (Child Set)            │
│ ─────────────────────────────────── │
│ • [Miras] Marka                     │
│ • [Miras] Garanti Süresi            │
│ • [Miras] Menşei                    │
│ • Ekran Boyutu (Number) ← Özgün     │
│ • RAM Kapasitesi (Select) ← Özgün   │
│ • Depolama (Select) ← Özgün         │
└─────────────────────────────────────┘
```

### Çoklu Attribute Set Örneği

Bir ürün hem "Giyim" hem de "Spor Malzemesi" kategorisinde olabilir:

| Set | Attribute'lar |
|-----|---------------|
| Giyim Set | Beden, Renk, Kumaş Tipi |
| Spor Set | Spor Türü, Kullanım Alanı |
| **Birleşik** | Beden, Renk, Kumaş Tipi, Spor Türü, Kullanım Alanı |

### Varyant Talep Workflow

```
┌──────────┐    ┌─────────┐    ┌──────────┐
│ Satıcı   │───►│ Pending │───►│ Marka    │
│ Talep    │    │         │    │ Sahibi   │
│ Gönderir │    │         │    │ İnceler  │
└──────────┘    └─────────┘    └────┬─────┘
                                    │
                    ┌───────────────┴───────────────┐
                    ▼                               ▼
              ┌──────────┐                   ┌──────────┐
              │ Approved │                   │ Rejected │
              │          │                   │          │
              └────┬─────┘                   └──────────┘
                   │
                   ▼
              ┌──────────┐
              │ Varyant  │
              │ Oluştur  │
              └──────────┘
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 007-catalog-media-assets.md (Varyant görselleri)
- 008-orders-cart.md (Varyant seçimi, sepete ekleme)
- 017-buybox-brand.md (Marka sahibi varyant kontrolü)
- 020-frontend-ux.md (Attribute filtreleme, varyant seçici)

### Önerilen Uygulama Sırası

1. **Faz 1:** Attribute Set ve Attribute Group DocType'ları oluştur
2. **Faz 2:** Attribute Item Child Table ve Attribute Value DocType
3. **Faz 3:** Miras alma mekanizması (parent-child ilişki)
4. **Faz 4:** Çoklu set desteği (Product Attribute Set)
5. **Faz 5:** SKU-Attribute ilişkisi ve varyant oluşturma
6. **Faz 6:** Variant Request ve onay workflow'u

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- **Section #37 Attribute Set** (satır 533-540):
  - Attribute grup olmalı → Kapsam B
  - Miras alma mekanizması nasıl çalışıyor → Kapsam A.3, A.4
  - Bir ürün birden fazla sete sahip olabilir → Kapsam D

- **Ek notlar:**
  - Satır 940: Attribute set kısmında miras alma kısmı ne işe yarıyor, miras edildiğinde neye yarıyor, işlevi ne? → Kapsam A.3, A.4, A.5
  - Satır 942: Bir ürüne birden fazla attribute set eklenebilmeli → Kapsam D.1, D.2
  - Satır 996: Satıcı marka sahibine eksik varyant var ise talep göndersin, marka sahibi kabul ederse varyantı eklesin → Kapsam E

> **Doğrulama Notu:** Bu referanslar BIG TRADE HUB.md ana backlog dosyasına işaret etmektedir.
> Satır numaraları backlog'un 2026-01-30 tarihli versiyonuna göredir. Backlog güncellenirse
> satır numaralarının yeniden kontrol edilmesi önerilir.

---

*Task ID: 006*
*Kategori: Catalog - Attributes & Variants*
*Oluşturulma Tarihi: 2026-01-30*
