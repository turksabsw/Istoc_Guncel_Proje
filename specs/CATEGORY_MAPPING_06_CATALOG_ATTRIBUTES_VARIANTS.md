# Kategori Eşleştirmesi: Catalog - Attributes & Variants (Kategori 6)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 6 |
| **Kategori Adı** | Catalog - Attributes & Variants |
| **Öncelik** | medium |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Attribute Set
- Miras alma mekanizması
- Çoklu set desteği

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 37 | **Attribute Set** | ✅ Aktif | Miras alma mekanizması, çoklu set desteği, attribute grup |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 902 | Eksik varyant talebi gönderme | medium | ✅ Aktif |
| 904 | Marka sahibi varyant onayı | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Catalog - Attributes & Variants Kategorisine Dahil Edilecek Maddeler

#### Section #37 Attribute Set (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Attribute Set DocType | Custom DocType |
| 2 | Miras alma mekanizması (inheritance) | Parent-child relationship |
| 3 | Çoklu set desteği | Table MultiSelect |
| 4 | Attribute grup (gruplandırma) | Attribute Group DocType |
| 5 | Attribute değer tanımları | Attribute Value Child Table |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 6 | Eksik varyant talebi | Variant Request DocType |
| 7 | Marka sahibi varyant onayı | Workflow approval |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Marka sahipliği | BuyBox & Brand kategorisinde | 017 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Catalog - Attributes & Variants kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **7 aktif madde:** Section #37 ve ek notlardan toplam 7 aktif gereksinim.

2. **Ürün çeşitliliği:** Attribute ve varyant sistemi farklı ürün tiplerini destekler.

3. **E-ticaret standardı:** Attribute set yapısı tüm büyük pazaryerlerinde standart.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/006-catalog-attributes-variants.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #37 Attribute Set | Catalog - Attributes & Variants | 006 |
| Varyant talebi (Ek notlar) | Catalog - Attributes & Variants | 006 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Attribute Set DocType
- [ ] Attribute Set DocType oluştur
- [ ] Parent Attribute Set field (miras alma için)
- [ ] Attribute değerleri Child Table
- [ ] Çoklu set atama için Table MultiSelect

#### Attribute Group
- [ ] Attribute Group DocType oluştur
- [ ] Gruplama ve sıralama field'ları
- [ ] Görünüm ayarları (collapsed, expanded)

#### Variant System
- [ ] Variant Request DocType oluştur (eksik varyant talebi)
- [ ] Varyant onay workflow'u
- [ ] Marka sahibi onay mekanizması
- [ ] Varyant oluşturma otomasyonu

### Kabul Kriterleri

1. Attribute Set oluşturulabilmeli ve kategoriye atanabilmeli
2. Bir Attribute Set başka bir set'ten miras alabilmeli
3. Bir ürüne birden fazla Attribute Set atanabilmeli
4. Attribute'lar gruplandırılabilmeli
5. Satıcı eksik varyant talebi gönderebilmeli
6. Marka sahibi varyant taleplerini onaylayabilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
