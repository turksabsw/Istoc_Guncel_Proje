# Kategori Eşleştirmesi: Address & Location (Kategori 3)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 3 |
| **Kategori Adı** | Address & Location |
| **Öncelik** | high |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Adres hiyerarşisi (Ülke → İl → İlçe → Mahalle)
- Telefon/plaka kodları
- OpenStreetMap entegrasyonu

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Address İlişkisi |
|----------|--------|-------|------------------|
| - | - | - | Ana bölümlerde aktif madde yok |

**Sonuç:** Ana bölümlerde Address & Location ile ilgili bağımsız bölüm bulunmamaktadır, ancak Ek Notlarda aktif gereksinimler mevcuttur.

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 820 | Mahalleye kadar seçebilmeli, yazabilmeli | high | ✅ Aktif |
| 822 | Birden fazla adres eklenebilmeli | high | ✅ Aktif |
| 824 | Birden fazla lokasyon/depo/dükkan (child table) | high | ✅ Aktif |
| 826 | İstanbul filtresi koyunca sadece orası gelmeli | medium | ✅ Aktif |
| 934 | Telefon kodu ve ticari bölgeler (GitHub repo) | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Address & Location Kategorisine Dahil Edilecek Maddeler

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Ülke → İl → İlçe → Mahalle hiyerarşisi | Cascading Link Fields |
| 2 | Mahalleye kadar seçim ve yazabilme | Link Field + Data Field |
| 3 | Birden fazla adres ekleme | Child Table (Address) |
| 4 | Lokasyon/depo/dükkan child table | Child Table (Location) |
| 5 | Coğrafi filtreleme (İstanbul filtresi) | `set_query` with filters |
| 6 | Telefon kodları entegrasyonu | External data import |
| 7 | Ticari bölgeler (plaka kodları) | Static data / DocType |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| OpenStreetMap harita entegrasyonu | Frontend/UX kapsamında | 020 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Address & Location kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **7 aktif madde:** Ek notlardan toplam 7 aktif gereksinim tespit edildi.

2. **Temel veri yapısı:** Adres ve lokasyon bilgileri Seller, Buyer ve Shipping için kritik.

3. **Türkiye'ye özel:** İl-ilçe-mahalle hiyerarşisi Türkiye'ye özel yapı gerektiriyor.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/003-address-location.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Adres hiyerarşisi (Ek notlar) | Address & Location | 003 |
| Lokasyon/depo yönetimi (Ek notlar) | Address & Location | 003 |
| Telefon kodları (Ek notlar) | Address & Location | 003 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

- [ ] Türkiye adres hiyerarşisi DocType'ları: Country → City → District → Neighborhood
- [ ] Address Child Table oluştur (birden fazla adres desteği)
- [ ] Location/Warehouse Child Table oluştur (depo/dükkan yönetimi)
- [ ] Cascading dropdown için `set_query` filtresi
- [ ] Telefon kodu DocType ve GitHub repo entegrasyonu
- [ ] Plaka kodu / ticari bölge tanımları
- [ ] Coğrafi filtreleme mantığı (İl bazlı sorgular)

### Kabul Kriterleri

1. Kullanıcı Ülke → İl → İlçe → Mahalle sırasıyla seçebilmeli
2. Bir kayda birden fazla adres eklenebilmeli
3. Bir satıcının birden fazla depo/lokasyonu olabilmeli
4. İl seçildiğinde sadece o ile ait ilçeler görünmeli
5. Telefon kodları doğru formatta görünmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
