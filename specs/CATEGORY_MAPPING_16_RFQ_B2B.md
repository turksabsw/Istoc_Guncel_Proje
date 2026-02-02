# Kategori Eşleştirmesi: RFQ & B2B (Kategori 16)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 16 |
| **Kategori Adı** | RFQ & B2B |
| **Öncelik** | low |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- RFQ sistemi
- RFQ Quote
- Toptan satınalma platformu

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 43 | **Satınalma Platformu** | ✅ Aktif | Teklif mektubu, teklif şekli (açık indirim/kapalı mektup) |
| 44 | **RFQ** | ✅ Aktif | Görüntüleme sınırlaması (paket bazlı), hata düzeltme |
| 45 | **RFQ Quote** | ✅ Aktif | Ürün satırları, teklif fiyatı, paket bazlı teklif görme |
| 53 | **Toptan Satınalma** | ✅ Aktif | Toptan mal satmak isteyen için teklif gönderme DocType |

---

## Kategori Eşleştirme Kararı

### ✅ RFQ & B2B Kategorisine Dahil Edilecek Maddeler

#### Section #43 Satınalma Platformu (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Satınalma Platformu | B2B Purchase Module |
| 2 | Teklif mektubu | Quotation document |
| 3 | Teklif şekli - Açık indirim | Open bidding |
| 4 | Teklif şekli - Kapalı mektup | Sealed bid |

#### Section #44 RFQ (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | RFQ DocType geliştirmeleri | Request for Quotation |
| 6 | Görüntüleme sınırlaması (paket bazlı) | View limit based on subscription |
| 7 | RFQ hata düzeltmeleri | Bug fixes |
| 8 | Teklif süresi yönetimi | Deadline management |

#### Section #45 RFQ Quote (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 9 | RFQ Quote DocType | Supplier Quotation |
| 10 | Ürün satırları (items) | Quote Items Child Table |
| 11 | Teklif fiyatı | Quote pricing |
| 12 | Paket bazlı teklif görme | Subscription-gated access |
| 13 | Teklif karşılaştırma | Quote comparison |

#### Section #53 Toptan Satınalma (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 14 | Toptan Satınalma DocType | Wholesale Purchase Request |
| 15 | Toptan mal teklifi gönderme | Bulk offer submission |
| 16 | Satıcıdan teklif alma | Reverse auction style |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

RFQ & B2B kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **16 aktif madde:** Section #43, #44, #45, #53'ten toplam 16 aktif gereksinim.

2. **B2B odak:** RFQ sistemi B2B pazaryerinin temel özelliği.

3. **Gelir modeli:** Paket bazlı teklif görüntüleme abonelik geliri sağlar.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/016-rfq-b2b.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #43 Satınalma Platformu | RFQ & B2B | 016 |
| Section #44 RFQ | RFQ & B2B | 016 |
| Section #45 RFQ Quote | RFQ & B2B | 016 |
| Section #53 Toptan Satınalma | RFQ & B2B | 016 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Satınalma Platformu
- [ ] B2B Purchase Request DocType
- [ ] Teklif türü Select field (Açık/Kapalı)
- [ ] Açık teklif: Tüm teklifler görünür
- [ ] Kapalı mektup: Teklifler gizli, deadline sonrası açılır
- [ ] Teklif mektubu template'i

#### RFQ Geliştirmeleri
- [ ] Marketplace RFQ DocType geliştir
- [ ] Görüntüleme limiti (subscription pakete göre)
- [ ] Non-subscriber için blurred/teaser view
- [ ] RFQ deadline yönetimi
- [ ] RFQ durumu workflow (draft, active, closed, awarded)
- [ ] Mevcut bug'ları düzelt

#### RFQ Quote
- [ ] RFQ Quote DocType geliştir
- [ ] Quote Items Child Table
- [ ] Birim fiyat ve toplam fiyat hesaplama
- [ ] Paket kontrolü (teklif görüntüleme yetkisi)
- [ ] Teklif karşılaştırma raporu
- [ ] En iyi teklif seçimi

#### Toptan Satınalma
- [ ] Wholesale Purchase Request DocType
- [ ] Satıcıdan toptan teklif alma
- [ ] Bulk quantity pricing
- [ ] Toptan sipariş oluşturma akışı

### Kabul Kriterleri

1. RFQ oluşturulabilmeli (açık veya kapalı teklif)
2. RFQ'ya teklif verilebilmeli (RFQ Quote)
3. Paket bazlı görüntüleme sınırlaması çalışmalı
4. Teklifler karşılaştırılabilmeli
5. En iyi teklif seçilebilmeli (award)
6. Toptan satınalma talebi oluşturulabilmeli
7. Satıcılar toptan teklif gönderebilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
