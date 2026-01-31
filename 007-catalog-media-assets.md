# Task: Katalog - Medya Varlıkları Yönetimi

## Özet

TR TradeHub pazaryeri platformu için medya varlıkları (Media Asset) yönetimi altyapısının oluşturulması. Bu task, ürün görselleri, videolar ve belgelerin sahiplik bazlı yönetimi, satıcı/kiracı izolasyonu, medya kütüphanesi arayüzü ve çoklu medya tipi desteğini kapsar.

## Bağlam

- **Modül:** Catalog / Media Assets
- **Öncelik:** medium
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 005-catalog-listing-sku.md (ürün-medya ilişkisi)

## Kapsam

### Yapılacaklar

#### A. Media Asset DocType

- [ ] `Media Asset` DocType oluştur (medya varlıkları için)
- [ ] Asset adı, açıklama ve durum field'ları tanımla
- [ ] Asset tipi Select field ekle (image, video, document, 3d_model)
- [ ] `seller` Link Field ekle (satıcı sahipliği için)
- [ ] `tenant` Link Field ekle (kiracı bağlantısı için)
- [ ] `file` Attach field ekle (medya dosyası)
- [ ] `thumbnail` Attach Image field ekle (önizleme görseli)
- [ ] Dosya boyutu ve çözünürlük bilgileri (metadata fields)

#### B. Sahiplik ve İzolasyon

- [ ] User Permission ile satıcı bazlı medya filtreleme
- [ ] Satıcı sadece kendi medyalarını görebilsin
- [ ] Kiracı (tenant) tüm satıcılarının medyalarını görebilsin
- [ ] Platform admin tüm medyaları yönetebilsin
- [ ] Owner field ile gerçek sahipliği takip etme
- [ ] Medya paylaşım izinleri (satıcılar arası paylaşım için)

#### C. Medya Kütüphanesi Arayüzü

- [ ] Media library sayfası tasarla (Frappe Page)
- [ ] Grid view ve list view görüntüleme modları
- [ ] Medya arama ve filtreleme (tip, tarih, boyut)
- [ ] Dosya yükleme dialog'u (drag & drop desteği)
- [ ] Toplu yükleme desteği (bulk upload)
- [ ] Medya önizleme ve detay görüntüleme

#### D. Dosya Validasyonu ve İşleme

- [ ] Dosya boyutu limiti kontrolü (configurable)
- [ ] İzin verilen dosya formatları validasyonu
- [ ] Görsel boyutlandırma (resize) ve optimize etme
- [ ] Thumbnail otomatik oluşturma
- [ ] Video format kontrolü ve thumbnail çıkarma
- [ ] MIME type validasyonu

#### E. Ürün-Medya İlişkisi

- [ ] `Product Media` Child Table oluştur (Listing/SKU için)
- [ ] Medya sıralama (sort_order) field'ı
- [ ] Ana görsel (primary) işaretleme
- [ ] Media Asset'ten ürüne medya ekleme mekanizması
- [ ] Medya library'den ürüne sürükle-bırak atama

#### F. Medya Görüntüleme Ayarları

- [ ] Resim pozisyon ayarları (sol tarafta başlık altında)
- [ ] Görsel galeri düzeni (gallery layout config)
- [ ] Zoom ve lightbox desteği için altyapı
- [ ] Mobil ve masaüstü için responsive ayarlar

### Kapsam Dışı

- Varyant bazlı görsel yönetimi (006-catalog-attributes-variants.md task'ında)
- Listing/SKU temel özellikleri (005-catalog-listing-sku.md task'ında)
- Frontend medya görüntüleme widget'ları (020-frontend-ux.md task'ında)
- CDN entegrasyonu ve dış depolama servisleri (018-integrations.md task'ında)
- AI ile otomatik görsel işleme (019-ai-features.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Media Asset` (Medya Varlığı - yeni)
- `Product Media` (Ürün Medyası Child Table - yeni)
- `Media Asset Type` (Medya Tipi - yeni, isteğe bağlı)
- `Listing` (İlan - mevcut, güncelleme)
- `SKU` (Stok Birimi - mevcut, güncelleme)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── media_asset/
│   │   │   ├── media_asset.json            # DocType tanımı
│   │   │   └── media_asset.py              # sahiplik, validasyon logic
│   │   ├── product_media/
│   │   │   └── product_media.json          # ürün-medya child table
│   │   ├── media_asset_type/
│   │   │   └── media_asset_type.json       # medya tipi tanımları
│   │   ├── listing/
│   │   │   └── listing.json                # media child table ekleme
│   │   └── sku/
│   │       └── sku.json                    # media child table ekleme
│   ├── page/
│   │   └── media_library/
│   │       ├── media_library.html          # sayfa şablonu
│   │       ├── media_library.js            # frontend logic
│   │       └── media_library.py            # backend API
│   ├── api/
│   │   └── media_asset_api.py              # medya işleme API'leri
│   └── public/
│       ├── js/
│       │   ├── media_uploader.js           # yükleme widget
│       │   └── media_gallery.js            # galeri widget
│       └── css/
│           └── media_library.css           # medya kütüphanesi stilleri
└── fixtures/
    └── media_asset_type.json               # varsayılan medya tipleri
```

### Kabul Kriterleri

1. Media Asset DocType oluşturulabilmeli ve satıcıya atanabilmeli
2. Satıcı sadece kendi medyalarını listede görmeli
3. Kiracı (tenant) altındaki tüm satıcıların medyalarını görebilmeli
4. Platform admin tüm medyalara erişebilmeli
5. Farklı medya tipleri desteklenmeli (resim, video, belge, 3D model)
6. Dosya boyutu ve format validasyonu çalışmalı
7. Toplu medya yükleme yapılabilmeli
8. Thumbnail otomatik oluşturulmalı
9. Ürüne (Listing/SKU) medya child table ile bağlanabilmeli
10. Medya library arayüzünden ürüne medya eklenebilmeli
11. Medyalar sıralanabilmeli ve ana görsel seçilebilmeli
12. Görsel pozisyonu ayarlanabilmeli (sol taraf, başlık altı)

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (seller, tenant) |
| `Attach` | Dosya yükleme alan tipi |
| `Attach Image` | Görsel yükleme alan tipi |
| `Child Table` | DocType içinde tablo yapısı (Product Media) |
| `User Permission` | Kullanıcı bazlı veri filtreleme |
| `Frappe Page` | Özel sayfa oluşturma (media library) |
| `Server Script` | Sunucu tarafı Python hook'ları |

### Medya Tipi Seçenekleri

| Değer | Açıklama | İzin Verilen Formatlar |
|-------|----------|------------------------|
| `image` | Görsel | jpg, jpeg, png, gif, webp |
| `video` | Video | mp4, webm, mov, avi |
| `document` | Belge | pdf, doc, docx, xls, xlsx |
| `3d_model` | 3D Model | glb, gltf, obj, fbx |

### Dosya Boyutu Limitleri (Varsayılan)

| Medya Tipi | Maksimum Boyut |
|------------|----------------|
| Görsel | 10 MB |
| Video | 100 MB |
| Belge | 25 MB |
| 3D Model | 50 MB |

### Sahiplik Hiyerarşisi

```
┌─────────────────────────────────────────────────┐
│ Platform Admin                                   │
│ ─────────────────────────────────────────────── │
│ • Tüm medyalara erişim                          │
│ • Medya politikalarını yönetme                  │
│ • Depolama limitlerini belirleme                │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│ Kiracı (Tenant)                                  │
│ ─────────────────────────────────────────────── │
│ • Kendi satıcılarının medyalarını görme         │
│ • Tenant bazlı depolama limiti                  │
│ • Raporlama ve istatistikler                    │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│ Satıcı (Seller)                                  │
│ ─────────────────────────────────────────────── │
│ • Sadece kendi medyalarını görme/düzenleme      │
│ • Satıcı bazlı depolama limiti                  │
│ • Ürünlerine medya ekleme                       │
└─────────────────────────────────────────────────┘
```

### User Permission Konfigürasyonu

```python
# media_asset.py örnek izolasyon logic

def get_permission_query_conditions(user):
    """Kullanıcı bazlı medya filtreleme."""
    if frappe.session.user == "Administrator":
        return ""

    seller = get_user_seller(user)
    tenant = get_user_tenant(user)

    if seller:
        # Satıcı sadece kendi medyalarını görsün
        return f"(`tabMedia Asset`.seller = '{seller}')"
    elif tenant:
        # Kiracı tüm satıcılarının medyalarını görsün
        sellers = get_tenant_sellers(tenant)
        return f"(`tabMedia Asset`.seller IN {tuple(sellers)})"

    return "1=0"  # Hiçbir erişim yok
```

### Ürün-Medya İlişkisi Şeması

```
┌─────────────────┐     ┌─────────────────────┐     ┌─────────────────┐
│ Listing/SKU     │     │ Product Media       │     │ Media Asset     │
│                 │     │ (Child Table)       │     │                 │
│ - name          │     │ - media_asset (Link)│     │ - name          │
│ - title         │◄────│ - sort_order        │────►│ - asset_type    │
│ - media (Table) │     │ - is_primary        │     │ - file          │
│                 │     │ - parent (Listing)  │     │ - thumbnail     │
└─────────────────┘     └─────────────────────┘     │ - seller (Link) │
                                                    └─────────────────┘
```

### Medya Kütüphanesi Arayüz Tasarımı

```
┌──────────────────────────────────────────────────────────────────┐
│ Media Library                                        [Upload] [+] │
├──────────────────────────────────────────────────────────────────┤
│ [Search...]  [Type ▼] [Date ▼] [Size ▼]    [Grid] [List]         │
├──────────────────────────────────────────────────────────────────┤
│ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐     │
│ │ 🖼️      │ │ 🖼️      │ │ 🎬      │ │ 📄      │ │ 🖼️      │     │
│ │         │ │         │ │         │ │         │ │         │     │
│ │ img1.jpg│ │ img2.png│ │ vid.mp4 │ │ doc.pdf │ │ img3.jpg│     │
│ │ 1.2 MB  │ │ 800 KB  │ │ 15 MB   │ │ 500 KB  │ │ 2.1 MB  │     │
│ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘     │
│                                                                  │
│ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐     │
│ │ 🖼️      │ │ 🖼️      │ │ 🖼️      │ │ 🎬      │ │ 📄      │     │
│ │         │ │         │ │         │ │         │ │         │     │
│ │ img4.jpg│ │ img5.png│ │ img6.jpg│ │ vid2.mp4│ │ spec.pdf│     │
│ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘     │
├──────────────────────────────────────────────────────────────────┤
│ Showing 10 of 156 items                          [1] [2] [3] [>] │
└──────────────────────────────────────────────────────────────────┘
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 006-catalog-attributes-variants.md (Varyant görselleri)
- 008-orders-cart.md (Ürün görselleri sepette)
- 010-seller-panel.md (Satıcı medya yönetimi)
- 020-frontend-ux.md (Görsel galeri widget'ları)

### Önerilen Uygulama Sırası

1. **Faz 1:** Media Asset DocType oluşturma (temel yapı)
2. **Faz 2:** Sahiplik ve izolasyon (User Permission)
3. **Faz 3:** Dosya validasyonu ve thumbnail oluşturma
4. **Faz 4:** Product Media Child Table ve ürün ilişkisi
5. **Faz 5:** Media Library sayfası (Frappe Page)
6. **Faz 6:** Toplu yükleme ve sürükle-bırak özelliği

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

**Section #38 Media Asset:**
- Varlık sahipliği belirleme (kiracı mı/satıcı mı?) → Kapsam B.1-B.5

**Ek notlar:**
- Satır 830: Media library: Her kullanıcı sadece kendi medyalarını görmeli → Kapsam B.2, C.1
- Satır 832: Varlığın sahibi satıcı olmalı → Kapsam A.4, B.5
- Satır 834: Resimler sol tarafta başlık altında → Kapsam F.1

> **Doğrulama Notu:** Yukarıdaki satır numaraları BIG TRADE HUB.md dosyasının 2026-01-30 tarihli versiyonunu referans almaktadır.

### Güvenlik Notları

- Dosya yükleme sırasında MIME type doğrulaması yapılmalı
- Executable dosyalar engellenmeli
- Path traversal saldırılarına karşı koruma
- Dosya adları sanitize edilmeli
- Depolama limitleri aşıldığında uyarı ve engelleme

---

*Task ID: 007*
*Kategori: Catalog - Media Assets*
*Oluşturulma Tarihi: 2026-01-30*
