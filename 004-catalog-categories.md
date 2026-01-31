# Task: Katalog - Kategori Yönetimi ve Ağaç Yapısı

## Özet

TR TradeHub pazaryeri platformu için ürün kategori yönetimi, hiyerarşik kategori ağacı yapısı, sanal/koşullu kategoriler, kategori şablonları ve görünüm ayarlarının oluşturulması. Bu task, ürün listeleme ve filtrelemenin temelini oluşturan kategori altyapısını sağlar.

## Bağlam

- **Modül:** Catalog / Categories
- **Öncelik:** high
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri için)

## Kapsam

### Yapılacaklar

#### A. Kategori Ağaç Yapısı ve Hiyerarşi

- [ ] `Product Category` DocType'ta ağaç modunu (is_tree) etkinleştir
- [ ] Kompleks hiyerarşik kategori ağacı yapısını kur (ana → alt → alt-alt)
- [ ] Kategori listelerinde ağaç görünümünü (tree view) aktif et
- [ ] Kategorilerin ana yerden açılmaması için konfigürasyon
- [ ] Ağaç görünümü olmadığında list view'da görünmeme ayarı
- [ ] Satıcıya özel kategori kırılımları oluşturabilme desteği

#### B. Kategori Görünüm Şablonları (Template Engine)

- [ ] `Category Template` DocType oluştur - görünüm şablonları için
- [ ] Şablon parametreleri tanımla: grid/line modu, kolon sayısı, resim ölçüsü
- [ ] Filtre konumu ayarları: sidebar mı, üst mü
- [ ] `Product Category` DocType'a default_template Link Field ekle
- [ ] Ürün görünüm şablonu için otomatik varsayılan atama
- [ ] Kullanıcı tercihlerini cache'de tutma mekanizması

#### C. Sanal Kategori (Koşullu Kategoriler)

- [ ] `Virtual Category` DocType oluştur - koşullu kategoriler için
- [ ] Miras alma mekanizması (cs-cart benzeri)
- [ ] Koşul JSON formatı tanımla (fiyat aralığı, stok durumu, etiket vb.)
- [ ] Ana kategoriden özellik miras alma (`inherit_from`)
- [ ] Drupal taksonomisi benzeri esnek yapı desteği
- [ ] Sanal kategorilerin product listesine dinamik çekilmesi

#### D. Kategori İkon ve Görsel Yönetimi

- [ ] `Product Category` DocType'a icon alanı ekle (Data veya Attach)
- [ ] SVG ikon seçici/picker component desteği
- [ ] İkon upload ve önizleme özelliği
- [ ] Varsayılan ikon seti hazırla (e-ticaret için)
- [ ] İkon boyut ve renk ayarları

#### E. İlgili Kategoriler ve Navigasyon

- [ ] `Related Category` Child Table oluştur
- [ ] `Product Category` DocType'a ilgili kategoriler child table ekle
- [ ] İlgili kategoriler carousel/carousel görünümü için alan
- [ ] Sol filtre bar entegrasyonu için kategori seçici
- [ ] Kategori anasayfası yapılandırma alanları

### Kapsam Dışı

- Ürün-kategori ilişkilendirmesi (005-catalog-listing-sku.md task'ında)
- Kategori bazlı fiyatlandırma kuralları
- Frontend kategori sayfası tasarımı (020-frontend-ux.md task'ında)
- Arama ve filtreleme motoru (046-filter-settings.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Product Category` (Ürün Kategorisi - mevcut, güncelleme)
- `Category Template` (Kategori Şablonu - yeni)
- `Virtual Category` (Sanal Kategori - yeni)
- `Related Category` (İlgili Kategori Child Table - yeni)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── product_category/
│   │   │   ├── product_category.json      # is_tree, icon, template link
│   │   │   └── product_category.py        # tree node hooks
│   │   ├── category_template/
│   │   │   ├── category_template.json     # şablon parametreleri
│   │   │   └── category_template.py       # varsayılan değer logic
│   │   ├── virtual_category/
│   │   │   ├── virtual_category.json      # koşullu kategori
│   │   │   └── virtual_category.py        # miras alma logic
│   │   └── related_category/
│   │       └── related_category.json      # child table
│   └── setup/
│       └── setup_default_categories.py    # varsayılan kategori verisi
└── fixtures/
    ├── category_template.json              # şablon export
    └── product_category.json               # örnek kategori yapısı
```

### Kabul Kriterleri

1. Kategoriler ağaç yapısında (tree view) hiyerarşik görünmeli
2. Alt kategoriler parent'tan bağımsız olarak açılabilmeli
3. Her kategoriye SVG ikon atanabilmeli ve önizlenebilmeli
4. Kategori şablonu (grid/line/kolon sayısı) seçilebilmeli
5. Sanal kategori oluşturulabilmeli ve koşullar tanımlanabilmeli
6. Sanal kategori ana kategoriden özellikleri miras alabilmeli
7. İlgili kategoriler child table ile seçilebilmeli
8. Satıcı kendi alt kategorilerini (kırılımlarını) oluşturabilmeli
9. Ağaç modu kapalıyken kategoriler list view'da görünmemeli
10. Kullanıcı görünüm tercihi (grid/line) cache'de saklanmalı

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `is_tree` | DocType'ı hiyerarşik ağaç yapısında yapar |
| `parent_field` | Ağaç yapısında üst kayıt referansı |
| `nsm_parent_field` | Nested Set Model için parent field |
| `tree_view` | Frappe'nin yerleşik ağaç görünümü |
| `Child Table` | DocType içinde tablo yapısı |
| `Link Field` | Başka DocType'a referans |
| `Attach` | Dosya yükleme alan tipi |

### Kategori Şablon Parametreleri

Önerilen şablon alanları:

| Parametre | Tip | Değerler |
|-----------|-----|----------|
| view_mode | Select | Grid, Line, Compact |
| columns | Int | 2, 3, 4, 5, 6 |
| image_size | Select | Small, Medium, Large |
| filter_position | Select | Sidebar, Top, Hidden |
| show_price | Check | Evet/Hayır |
| show_stock | Check | Evet/Hayır |

### Sanal Kategori Koşul Örneği

```json
{
  "conditions": [
    {"field": "price", "operator": "between", "value": [0, 500]},
    {"field": "stock_qty", "operator": ">", "value": 0},
    {"field": "tags", "operator": "contains", "value": "indirimli"}
  ],
  "inherit_from": "parent_category_name",
  "sort_by": "price",
  "sort_order": "asc"
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 005-catalog-listing-sku.md (Ürün kategorisi seçimi)
- 006-catalog-attributes-variants.md (Kategori bazlı özellik setleri)
- 020-frontend-ux.md (Kategori sayfası görünümü)

### Önerilen Uygulama Sırası

1. **Faz 1:** `Product Category` DocType'a is_tree ve icon ekle
2. **Faz 2:** `Category Template` DocType oluştur
3. **Faz 3:** `Virtual Category` DocType ve miras alma logic
4. **Faz 4:** `Related Category` Child Table ve entegrasyon
5. **Faz 5:** SVG ikon picker ve görünüm cache mekanizması

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- **Section #34 Kategoriler** (satır 473-498):
  - Default kategori görünümü (line, grid, şema) → Kapsam B
  - Kategori template engine → Kapsam B
  - İlgili kategoriler seçebilmeli → Kapsam E
  - Kategori ikonu (SVG selector picker) → Kapsam D
  - Kategori ağaç modunda gelmeli → Kapsam A
  - Sanal kategori (koşullu, cs-cart/drupal gibi) → Kapsam C
- **Ek notlar:**
  - Satır 820: Kompleks kategori ağacı, satıcı kırılımları → Kapsam A.2, A.6
  - Satır 936: Kategorilere SVG icon koyulabilmeli → Kapsam D.1, D.2
  - Satır 938: Ana yerden açılmamalı, list view'da görünmemeli → Kapsam A.4, A.5

> **Doğrulama Notu:** Bu referanslar BIG TRADE HUB.md ana backlog dosyasına işaret etmektedir.
> Satır numaraları backlog'un 2026-01-30 tarihli versiyonuna göredir. Backlog güncellenirse
> satır numaralarının yeniden kontrol edilmesi önerilir.

---

*Task ID: 004*
*Kategori: Catalog - Categories*
*Oluşturulma Tarihi: 2026-01-30*
