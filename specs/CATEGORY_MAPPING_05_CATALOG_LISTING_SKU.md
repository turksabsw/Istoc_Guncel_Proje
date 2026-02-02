# Kategori Eşleştirmesi: Catalog - Listing & SKU (Kategori 5)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 5 |
| **Kategori Adı** | Catalog - Listing & SKU |
| **Öncelik** | high |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- SKU/Listing yapısı
- Varyantlar
- Veri kalitesi

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 35 | **Listeleme** | ✅ Aktif | İlan türü, kondisyon (yeni/demo/ikinci el), ilişkili ürünler, miktara bağlı JSON |
| 36 | **SKU** | ✅ Aktif | Veri kalitesi, depo DocType, fiyat listesi, birimler (koli/kutu/adet), minimum satış, miktar adımı, ürün özelleştirme, SKU generator |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 693 | Child table hesaplamaları düzeltilmeli | high | ✅ Aktif |
| 700 | Farklı listeleme biçimleri | medium | ✅ Aktif |
| 706 | Manuel JSON'lar düzenlenecek | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Catalog - Listing & SKU Kategorisine Dahil Edilecek Maddeler

#### Section #35 Listeleme (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | İlan türü (satılık/kiralık/takas) | Select field |
| 2 | Kondisyon (yeni/demo/ikinci el) | Select field |
| 3 | İlişkili ürünler | Table MultiSelect / Link |
| 4 | Miktara bağlı fiyat JSON | JSON field |

#### Section #36 SKU (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | Veri kalitesi skoru | Computed field |
| 6 | Depo DocType bağlantısı | Link Field (Warehouse) |
| 7 | Fiyat listesi entegrasyonu | Link Field (Price List) |
| 8 | Birimler (koli/kutu/adet) | Select field (UOM) |
| 9 | Minimum satış miktarı | Int/Float field |
| 10 | Miktar adımı | Int/Float field |
| 11 | Ürün özelleştirme seçenekleri | Child Table |
| 12 | SKU generator (otomatik kod üretimi) | Auto-naming, naming series |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 13 | Child table hesaplama düzeltmesi | Server script / hooks |
| 14 | Farklı listeleme biçimleri | Template selection |
| 15 | Manuel JSON düzenleme arayüzü | JSON Editor widget |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Varyant yönetimi | Attributes kategorisinde | 006 |
| Media/resim yönetimi | Media Assets kategorisinde | 007 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Catalog - Listing & SKU kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **15 aktif madde:** Section #35, #36 ve ek notlardan toplam 15 aktif gereksinim.

2. **Temel ürün yapısı:** Listing ve SKU pazaryerinin temel veri yapısıdır.

3. **Karmaşık özellikler:** Fiyat listesi, birim yönetimi, SKU generator gelişmiş özellikler.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/005-catalog-listing-sku.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #35 Listeleme | Catalog - Listing & SKU | 005 |
| Section #36 SKU | Catalog - Listing & SKU | 005 |
| Child table hesaplama (Ek notlar) | Catalog - Listing & SKU | 005 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Listing DocType
- [ ] İlan türü Select field ekle (satılık, kiralık, takas, hizmet)
- [ ] Kondisyon Select field ekle (yeni, demo, ikinci el, yenilenmiş)
- [ ] İlişkili ürünler için Table MultiSelect field
- [ ] Miktara bağlı fiyat JSON field ve editor

#### SKU DocType
- [ ] Veri kalitesi skoru hesaplama (computed field)
- [ ] Warehouse DocType Link field
- [ ] Price List entegrasyonu
- [ ] UOM (Unit of Measure) Select field (koli, kutu, adet, kg, lt)
- [ ] Minimum satış miktarı field
- [ ] Miktar adımı (step) field
- [ ] Ürün özelleştirme Child Table
- [ ] SKU generator (naming series + custom logic)

#### Genel
- [ ] Child table hesaplama hook'ları düzelt
- [ ] Listeleme görünüm şablonları
- [ ] JSON field için editor arayüzü

### Kabul Kriterleri

1. Listing'e ilan türü ve kondisyon atanabilmeli
2. SKU'ya depo ve fiyat listesi bağlanabilmeli
3. Birim seçimi yapılabilmeli (koli/kutu/adet)
4. Minimum satış miktarı ve adım belirlenebilmeli
5. SKU kodu otomatik üretilmeli
6. Child table hesaplamaları doğru çalışmalı
7. Miktara bağlı fiyat JSON'u düzenlenebilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
