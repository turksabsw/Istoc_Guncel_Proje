# Kategori Eşleştirmesi: Catalog - Categories (Kategori 4)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 4 |
| **Kategori Adı** | Catalog - Categories |
| **Öncelik** | high |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Kategori ağacı
- Sanal kategoriler
- Görünüm şablonları

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 34 | **Kategoriler** | ✅ Aktif | Görünüm şablonları (grid/line), ikon (SVG), ağaç modu, sanal kategori, template engine, ilgili kategoriler |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 880 | Kompleks kategori ağacı yapısı | high | ✅ Aktif |
| 882 | Satıcı kendi kırılımlarını oluşturabilmeli | medium | ✅ Aktif |
| 884 | Kategorilere icon (SVG) koyulabilmeli | medium | ✅ Aktif |
| 886 | Kategoriler ana yerden açılmamalı | low | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Catalog - Categories Kategorisine Dahil Edilecek Maddeler

#### Section #34 Kategoriler (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Görünüm şablonları (grid/line) | Template selection field |
| 2 | SVG icon desteği | Attach Image field |
| 3 | Ağaç modu (tree view) | `is_tree: 1` DocType |
| 4 | Sanal kategori (virtual category) | Computed category |
| 5 | Template engine | Category Template DocType |
| 6 | İlgili kategoriler | Link Field / Table MultiSelect |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 7 | Kompleks kategori ağacı | Nested Set Model |
| 8 | Satıcı özel kırılımları | Seller-specific subcategories |
| 9 | Kategori erişim kontrolü | Permission rules |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Filtre ayarları | Ayrı kategori (Frontend & UX) | 020 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Catalog - Categories kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **9 aktif madde:** Section #34 ve ek notlardan toplam 9 aktif gereksinim.

2. **Temel katalog yapısı:** Kategoriler tüm ürün/listing yapısının temelidir.

3. **Karmaşık yapı:** Ağaç yapısı, sanal kategoriler ve template engine gelişmiş özellikler gerektirir.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/004-catalog-categories.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #34 Kategoriler | Catalog - Categories | 004 |
| Kategori ağacı (Ek notlar) | Catalog - Categories | 004 |
| SVG icon desteği (Ek notlar) | Catalog - Categories | 004 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

- [ ] Marketplace Category DocType'ı `is_tree: 1` olarak yapılandır
- [ ] Görünüm şablonu seçimi için Select field ekle (grid, line, mixed)
- [ ] SVG icon için Attach Image field veya Code field ekle
- [ ] Sanal kategori mantığı (computed categories based on attributes)
- [ ] Category Template DocType oluştur
- [ ] İlgili kategoriler için Table MultiSelect veya Link field
- [ ] Nested Set Model implementasyonu
- [ ] Satıcı bazlı özel alt kategori oluşturma
- [ ] Kategori erişim kontrolleri (hangi satıcı hangi kategoriye erişebilir)

### Kabul Kriterleri

1. Kategoriler ağaç yapısında görüntülenebilmeli
2. Her kategoriye SVG icon atanabilmeli
3. Sanal kategoriler attribute bazlı oluşturulabilmeli
4. Satıcı kendi alt kategorilerini oluşturabilmeli
5. Kategori görünüm şablonu seçilebilmeli (grid/line)
6. İlgili kategoriler tanımlanabilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
