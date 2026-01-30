# Kategori Eşleştirmesi: BuyBox & Brand (Kategori 17)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 17 |
| **Kategori Adı** | BuyBox & Brand |
| **Öncelik** | low |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- BuyBox mantığı
- Marka sahipliği
- Authorized seller

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 41 | **Pazaryeri ve Marka Sahibi Ürünleri (Buy Box)** | ✅ Aktif | BuyBox mantığı |
| 42 | **Marka Sahipliği** | ✅ Aktif | Authorized seller, satıcı engelleme/izin verme |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 890 | BuyBox mantığı oluşturulmalı | high | ✅ Aktif |
| 892 | Marka sahibi satıcı kontrolü | high | ✅ Aktif |
| 894 | Varyant talep sistemi | medium | ✅ Aktif |
| 896 | Marka DocType olmalı, sahiplenmeli | high | ✅ Aktif |
| 898 | Marka tescili süper admin onayı | high | ✅ Aktif |
| 900 | Marka sahibi ürünlerinin kimin satacağına karar vermeli | high | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ BuyBox & Brand Kategorisine Dahil Edilecek Maddeler

#### Section #41 BuyBox (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | BuyBox mantığı | BuyBox Algorithm |
| 2 | BuyBox kazanan satıcı | Winner selection |
| 3 | BuyBox kriterleri (fiyat, stok, puan) | Scoring factors |
| 4 | BuyBox rotation | Fair distribution |

#### Section #42 Marka Sahipliği (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | Authorized Seller listesi | Whitelist |
| 6 | Satıcı engelleme | Blacklist |
| 7 | Satıcı izin verme | Permission grant |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 8 | Marka DocType | Brand DocType |
| 9 | Marka sahipliği (ownership) | Brand Owner Link |
| 10 | Marka tescili onay workflow | Admin approval |
| 11 | Satış yetkisi kontrolü | Authorization check |
| 12 | Varyant talep sistemi | Variant Request |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Varyant oluşturma | Attributes & Variants kategorisinde | 006 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

BuyBox & Brand kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **12 aktif madde:** Section #41, #42 ve ek notlardan toplam 12 aktif gereksinim.

2. **Rekabet dengesi:** BuyBox mantığı satıcılar arası rekabeti düzenler.

3. **Marka koruması:** Marka sahipliği ve yetkilendirme marka koruma sağlar.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/017-buybox-brand.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #41 BuyBox | BuyBox & Brand | 017 |
| Section #42 Marka Sahipliği | BuyBox & Brand | 017 |
| Marka DocType (Ek notlar) | BuyBox & Brand | 017 |
| BuyBox kriterleri (Ek notlar) | BuyBox & Brand | 017 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Brand DocType
- [ ] Brand DocType oluştur
- [ ] Brand Owner Link field (marka sahibi satıcı/şirket)
- [ ] Brand registration status (pending, approved, rejected)
- [ ] Marka tescili onay workflow
- [ ] Admin onay mekanizması
- [ ] Marka logosu ve açıklaması

#### Authorized Seller Sistemi
- [ ] Brand Authorized Seller Child Table
- [ ] Whitelist/Blacklist mekanizması
- [ ] Satıcı yetkilendirme tarihleri (başlangıç/bitiş)
- [ ] Yetki iptal etme
- [ ] Satıcı başvuru süreci

#### BuyBox Algoritması
- [ ] BuyBox mantığı oluştur
- [ ] Skor kriterleri:
  - Fiyat (ağırlık: X%)
  - Stok durumu (ağırlık: X%)
  - Satıcı puanı (ağırlık: X%)
  - Teslimat süresi (ağırlık: X%)
- [ ] BuyBox kazanan seçimi
- [ ] BuyBox rotation (eşit skorlarda)
- [ ] BuyBox görünümü (ürün sayfası)

#### Kontroller
- [ ] Satış yetkisi kontrolü (ürün eklerken)
- [ ] Yetkisiz satıcı uyarısı
- [ ] Marka sahibi bildirim sistemi

### Kabul Kriterleri

1. Marka DocType oluşturulabilmeli ve sahip atanabilmeli
2. Marka tescili admin onayından geçmeli
3. Marka sahibi yetkili satıcı ekleyebilmeli/çıkarabilmeli
4. Yetkisiz satıcı o markayı satamamalı
5. BuyBox skoru hesaplanabilmeli
6. BuyBox kazananı görüntülenebilmeli
7. BuyBox kriterleri yapılandırılabilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
