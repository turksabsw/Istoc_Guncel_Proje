# Kategori Eşleştirmesi: Catalog - Media Assets (Kategori 7)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 7 |
| **Kategori Adı** | Catalog - Media Assets |
| **Öncelik** | medium |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Media Asset DocType
- Varlık sahipliği

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 38 | **Media Asset** | ✅ Aktif | Varlık sahipliği (kiracı mı/satıcı mı?) |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 830 | Media library: Her kullanıcı sadece kendi medyalarını görmeli | high | ✅ Aktif |
| 832 | Varlığın sahibi satıcı olmalı | high | ✅ Aktif |
| 834 | Resimler sol tarafta başlık altında | low | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Catalog - Media Assets Kategorisine Dahil Edilecek Maddeler

#### Section #38 Media Asset (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Media Asset DocType | Custom DocType |
| 2 | Varlık sahipliği belirleme (tenant vs seller) | Owner field + permission |
| 3 | Asset tipi (image, video, document) | Select field |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 4 | Kullanıcı bazlı medya izolasyonu | User Permission |
| 5 | Satıcı sahipliği | Owner = Seller Link |
| 6 | Resim görünüm pozisyonu | Frontend layout config |
| 7 | Medya library arayüzü | Custom page/component |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Frontend medya gösterimi | Frontend & UX kategorisinde | 020 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Catalog - Media Assets kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **7 aktif madde:** Section #38 ve ek notlardan toplam 7 aktif gereksinim.

2. **Veri güvenliği:** Medya sahipliği ve izolasyonu kritik güvenlik gereksinimi.

3. **Multi-tenancy:** Kiracı/satıcı bazlı medya yönetimi multi-tenant yapının parçası.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/007-catalog-media-assets.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #38 Media Asset | Catalog - Media Assets | 007 |
| Media library izolasyonu (Ek notlar) | Catalog - Media Assets | 007 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Media Asset DocType
- [ ] Media Asset DocType oluştur
- [ ] Asset tipi Select field (image, video, document, 3d_model)
- [ ] Seller Link field (sahiplik için)
- [ ] Tenant Link field (kiracı bağlantısı)
- [ ] File field (medya dosyası)
- [ ] Thumbnail field (önizleme)

#### Sahiplik ve İzolasyon
- [ ] User Permission ile satıcı bazlı filtreleme
- [ ] Satıcı sadece kendi medyalarını görsün
- [ ] Kiracı tüm satıcılarının medyalarını görsün

#### Media Library
- [ ] Media library arayüzü tasarla
- [ ] Dosya yükleme ve düzenleme
- [ ] Toplu yükleme desteği
- [ ] Dosya boyutu ve format validasyonu

### Kabul Kriterleri

1. Media Asset oluşturulabilmeli ve satıcıya atanabilmeli
2. Satıcı sadece kendi medyalarını görmeli
3. Kiracı tüm satıcılarının medyalarını görebilmeli
4. Farklı medya tipleri desteklenmeli (resim, video, belge)
5. Medya library'den ürüne medya eklenebilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
