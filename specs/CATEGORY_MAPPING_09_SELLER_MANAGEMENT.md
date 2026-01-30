# Kategori Eşleştirmesi: Seller Management (Kategori 9)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 9 |
| **Kategori Adı** | Seller Management |
| **Öncelik** | medium |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Başvuru süreci
- Profil yönetimi
- Komisyonlar

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 28 | ~~Seller Başvurusu~~ | ❌ Filtrelendi | Tamamlanmış |
| 29 | ~~Seller Profile~~ | ❌ Filtrelendi | Tamamlanmış |
| 30 | ~~Seller Level~~ | ❌ Filtrelendi | Tamamlanmış |
| 39 | **Seller Metrics** | ✅ Aktif | Otomatik veri çekme, istatistik hesaplama |
| 40 | **Seller Tag Rule** | ✅ Aktif | Kural JSON yapısı, alıcı için de kullanım |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 681 | Satıcı rolleri tanımlanmalı | high | ✅ Aktif (Core Architecture'da) |

---

## Kategori Eşleştirme Kararı

### ✅ Seller Management Kategorisine Dahil Edilecek Maddeler

#### Section #39 Seller Metrics (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Seller Metrics DocType | Custom DocType |
| 2 | Otomatik veri çekme | Scheduled job, hooks |
| 3 | İstatistik hesaplama | Server script, computed fields |
| 4 | Performans puanı | Scoring algorithm |

#### Section #40 Seller Tag Rule (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | Tag Rule DocType | Custom DocType |
| 6 | Kural JSON yapısı | JSON field |
| 7 | Alıcı için de kullanım (reusable) | Polymorphic design |
| 8 | Otomatik tag atama | Conditional logic |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| ~~Seller Başvurusu~~ (Section 28) | Strikethrough - Tamamlanmış | - |
| ~~Seller Profile~~ (Section 29) | Strikethrough - Tamamlanmış | - |
| ~~Seller Level~~ (Section 30) | Strikethrough - Tamamlanmış | - |
| Satıcı rolleri | Core Architecture'da ele alınacak | 002 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Seller Management kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **8 aktif madde:** Section #39, #40'tan toplam 8 aktif gereksinim.

2. **Metrik sistemi:** Seller Metrics satıcı performansını ölçmek için kritik.

3. **Tag sistemi:** Tag Rule hem satıcı hem alıcı için kullanılacak esnek yapı.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/009-seller-management.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #39 Seller Metrics | Seller Management | 009 |
| Section #40 Seller Tag Rule | Seller Management | 009 |
| ~~Section #28-30~~ | - | - (Filtrelendi) |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Seller Metrics DocType
- [ ] Seller Metrics DocType oluştur
- [ ] Seller Link field
- [ ] Metrik field'ları (toplam satış, sipariş sayısı, ortalama puan)
- [ ] Hesaplama periyodu (daily, weekly, monthly)
- [ ] Otomatik veri çekme scheduled job
- [ ] Performans skoru hesaplama algoritması

#### Seller Tag Rule DocType
- [ ] Tag Rule DocType oluştur
- [ ] Kural tanımı JSON field
- [ ] Koşullar (conditions) Child Table
- [ ] Hedef tag (atanacak tag)
- [ ] Geçerlilik durumu (active/inactive)
- [ ] Alıcı için de kullanılabilir flag

#### Otomasyon
- [ ] Metrik güncelleme scheduler
- [ ] Tag rule evaluation logic
- [ ] Otomatik tag atama hook'u
- [ ] Performans değişikliği bildirimi

### Kabul Kriterleri

1. Seller Metrics otomatik hesaplanmalı
2. Satıcı performans puanı görüntülenebilmeli
3. Tag kuralları JSON olarak tanımlanabilmeli
4. Kurallar otomatik değerlendirilip tag atanabilmeli
5. Aynı tag rule yapısı alıcı için de çalışmalı
6. Metrikler periyodik olarak güncellenebilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
