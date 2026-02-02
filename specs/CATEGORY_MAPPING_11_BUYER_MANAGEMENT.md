# Kategori Eşleştirmesi: Buyer Management (Kategori 11)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 11 |
| **Kategori Adı** | Buyer Management |
| **Öncelik** | medium |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Alıcı profili
- KPI sistemi
- Premium özellikler
- Segmentasyon

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 31 | **Alıcı** | ✅ Aktif | Alıcı kategorisi, MYK karşılıkları, müşteri derecelendirme (A,B,C,D,E,F) |
| 32 | **Alıcı KPI** | ✅ Aktif | KPI şablonları, otomatik veri çekme, parametreler, template ataması |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 850 | Alıcı aynı zamanda satıcı olabilir | high | ✅ Aktif |
| 852 | Alıcı seviyesi (gold, silver, platinum) olmalı | medium | ✅ Aktif |
| 854 | Alıcı değerlendirme metrikleri satıcıdan farklı | medium | ✅ Aktif |
| 856 | 2 farklı child doctypes gerekli: [Alıcı / Satıcı] | high | ✅ Aktif |
| 950 | Alıcı ve satıcı metrikleri | medium | ✅ Aktif |
| 952 | Alıcı KPI şablonu (default + özelleştirilebilir) | medium | ✅ Aktif |
| 954 | Parametreler belirlenip grafiklerle gösterim | low | ✅ Aktif |
| 956 | Farklı metriklerle puanlama sistemi | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Buyer Management Kategorisine Dahil Edilecek Maddeler

#### Section #31 Alıcı (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Alıcı kategorisi | Select field / Link field |
| 2 | MYK (Mesleki Yeterlilik Kurumu) karşılıkları | Industry classification |
| 3 | Müşteri derecelendirme (A,B,C,D,E,F) | Rating system |
| 4 | Alıcı seviyesi (gold, silver, platinum) | Buyer Level field |

#### Section #32 Alıcı KPI (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | KPI şablonları | KPI Template DocType |
| 6 | Otomatik veri çekme | Scheduled job |
| 7 | KPI parametreleri | Parameter Child Table |
| 8 | Template ataması | Link field |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 9 | Alıcı-Satıcı dual role | User Type management |
| 10 | Alıcı metrikleri (satıcıdan farklı) | Separate metric calculation |
| 11 | Buyer/Seller child doctypes | Child Table separation |
| 12 | Grafik gösterimi | Dashboard charts |
| 13 | Puanlama sistemi | Scoring algorithm |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Premium Alıcı | Strikethrough (Section 17) | - |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Buyer Management kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **13 aktif madde:** Section #31, #32 ve ek notlardan toplam 13 aktif gereksinim.

2. **Alıcı sistemi:** Alıcı yönetimi pazaryerinin temel taşlarından biri.

3. **KPI sistemi:** Alıcı performansı ve segmentasyonu için kritik.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/011-buyer-management.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #31 Alıcı | Buyer Management | 011 |
| Section #32 Alıcı KPI | Buyer Management | 011 |
| Alıcı metrikleri (Ek notlar) | Buyer Management | 011 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Buyer DocType Geliştirmeleri
- [ ] Alıcı kategorisi field'ı ekle
- [ ] MYK meslek sınıflandırması
- [ ] Derecelendirme field'ı (A,B,C,D,E,F)
- [ ] Seviye field'ı (Gold, Silver, Platinum, Bronze)
- [ ] Alıcı-Satıcı dual role desteği

#### Buyer KPI Sistemi
- [ ] Buyer KPI DocType oluştur
- [ ] KPI Template DocType oluştur
- [ ] Default KPI şablonu
- [ ] Özelleştirilebilir şablon desteği
- [ ] Parametre Child Table
- [ ] Template atama mekanizması

#### Metrik Hesaplama
- [ ] Alıcı metrik hesaplama algoritması (satıcıdan farklı)
- [ ] Otomatik veri çekme scheduled job
- [ ] Puanlama sistemi
- [ ] Metrik grafik dashboard'u

#### Segmentasyon
- [ ] Alıcı segmentasyon kuralları
- [ ] Otomatik seviye güncelleme
- [ ] Segment bazlı bildirimler

### Kabul Kriterleri

1. Alıcıya kategori ve MYK karşılığı atanabilmeli
2. Alıcı derecesi (A-F) otomatik hesaplanmalı
3. Alıcı seviyesi (Gold, Silver, vb.) tanımlanabilmeli
4. KPI şablonu oluşturulabilmeli ve atanabilmeli
5. KPI metrikleri otomatik hesaplanmalı
6. Bir kullanıcı hem alıcı hem satıcı olabilmeli
7. KPI verileri grafik olarak görüntülenebilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
