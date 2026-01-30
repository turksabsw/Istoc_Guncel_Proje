# Kategori Eşleştirmesi: Contracts & Compliance (Kategori 15)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 15 |
| **Kategori Adı** | Contracts & Compliance |
| **Öncelik** | low |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Sözleşme merkezi
- Contract rules
- KYC/verification

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 47 | **Sertifikalar** | ✅ Aktif | Ürün ve yönetim sertifikaları, DocType |
| 49 | **Alıcı Satıcı İstihbaratı** | ✅ Aktif | KYC, moderasyon |
| 50 | **Sözleşme Merkezi** | ✅ Aktif | Contract rules, sözleşme onayı, uygulama koşulları |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 970 | Sözleşmeler gerekli yerlere otomatik çağırılmalı | high | ✅ Aktif |
| 972 | Sözleşme kuralları (herkese farklı) | medium | ✅ Aktif |
| 974 | Contract ve Consent center geliştirilmeli | medium | ✅ Aktif |
| 976 | Sertifika DocType (ürüne ve kullanıcılara entegre) | medium | ✅ Aktif |
| 978 | VKN/TC kontrolü admin onayı | high | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Contracts & Compliance Kategorisine Dahil Edilecek Maddeler

#### Section #47 Sertifikalar (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Sertifikalar DocType | Custom DocType |
| 2 | Ürün sertifikaları (ISO, CE, vb.) | Product Certificate Link |
| 3 | Yönetim sertifikaları | Company Certificate |
| 4 | Sertifika doğrulama | Verification workflow |

#### Section #49 Alıcı Satıcı İstihbaratı (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | KYC (Know Your Customer) | KYC DocType |
| 6 | Kullanıcı doğrulama | Identity verification |
| 7 | Risk değerlendirmesi | Risk scoring |

#### Section #50 Sözleşme Merkezi (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 8 | Contract Rules DocType | Custom DocType |
| 9 | Sözleşme onay mekanizması | Approval workflow |
| 10 | Uygulama koşulları | Terms & conditions |
| 11 | Sözleşme versiyonlama | Version control |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 12 | Otomatik sözleşme çağırma | Hook-based trigger |
| 13 | Kullanıcı bazlı sözleşme kuralları | Rule engine |
| 14 | Consent center | User consent tracking |
| 15 | VKN/TC doğrulama | Tax ID / National ID validation |
| 16 | Admin onay workflow'u | Multi-level approval |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Moderasyon (#49 içinde) | Reviews & Moderation ile overlap ancak o kategori boş | Bu kategoride kalabilir |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Contracts & Compliance kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **16 aktif madde:** Section #47, #49, #50 ve ek notlardan toplam 16 aktif gereksinim.

2. **Yasal gereklilik:** KYC, sözleşme ve sertifika yönetimi yasal uyumluluk için kritik.

3. **Güven altyapısı:** B2B pazaryerinde sözleşme ve doğrulama güven oluşturur.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/015-contracts-compliance.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #47 Sertifikalar | Contracts & Compliance | 015 |
| Section #49 Alıcı Satıcı İstihbaratı | Contracts & Compliance | 015 |
| Section #50 Sözleşme Merkezi | Contracts & Compliance | 015 |
| Sözleşme kuralları (Ek notlar) | Contracts & Compliance | 015 |
| VKN/TC kontrolü (Ek notlar) | Contracts & Compliance | 015 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Sertifikalar
- [ ] Certificate DocType oluştur
- [ ] Certificate Type (ISO, CE, TSE, vb.) Select field
- [ ] Ürün sertifikası bağlantısı (Link to Item/SKU)
- [ ] Kullanıcı/Şirket sertifikası bağlantısı
- [ ] Sertifika geçerlilik süresi
- [ ] Sertifika doğrulama durumu

#### KYC ve Doğrulama
- [ ] KYC DocType oluştur
- [ ] VKN (Vergi Kimlik No) validation
- [ ] TC Kimlik No validation
- [ ] Belge yükleme (kimlik, vergi levhası)
- [ ] Admin onay workflow'u
- [ ] Risk skoru hesaplama

#### Sözleşme Merkezi
- [ ] Contract DocType oluştur
- [ ] Contract Rule DocType oluştur
- [ ] Sözleşme şablonları
- [ ] Versiyon kontrolü (amendment tracking)
- [ ] Otomatik sözleşme tetikleme (kayıt, satış, vb.)
- [ ] Kullanıcı bazlı kural ataması

#### Consent Center
- [ ] User Consent DocType
- [ ] Consent kategorileri (KVKK, Ticari iletişim, vb.)
- [ ] Onay geçmişi takibi
- [ ] Toplu onay yönetimi

### Kabul Kriterleri

1. Sertifika DocType oluşturulabilmeli ve ürüne/kullanıcıya atanabilmeli
2. KYC süreci başlatılıp tamamlanabilmeli
3. VKN ve TC Kimlik doğrulaması yapılabilmeli
4. Sözleşme oluşturulabilmeli ve onaylanabilmeli
5. Sözleşme kuralları tanımlanabilmeli
6. Otomatik sözleşme tetiklemesi çalışmalı
7. Kullanıcı consent'leri takip edilebilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
