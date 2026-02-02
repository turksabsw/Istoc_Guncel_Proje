# Kategori Eşleştirmesi: Payments & Finance (Kategori 12)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 12 |
| **Kategori Adı** | Payments & Finance |
| **Öncelik** | medium |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Ödeme koşulları
- Emanet hesabı
- Faturalama
- Abonelik

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 16 | ~~Ödeme Yöntemleri~~ | ❌ Filtrelendi | Tamamlanmış |
| 33 | **Emanet Hesabı** | ✅ Aktif | Platform ücreti bağlantısı |
| 52 | **Pazaryeri Faturalama** | ✅ Aktif | Abonelikler, borç takibi, ödeme hatırlatma, askıya alma |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 960 | Ödeme koşulları ayrı DocType | high | ✅ Aktif |
| 962 | Satıcıya özel ödeme belirleme | medium | ✅ Aktif |
| 964 | Abonelik takibi, askıya alma | medium | ✅ Aktif |
| 966 | Ülke bazlı KDV oranları | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Payments & Finance Kategorisine Dahil Edilecek Maddeler

#### Section #33 Emanet Hesabı (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Emanet Hesabı DocType | Custom DocType |
| 2 | Platform ücreti bağlantısı | Link to Platform Fee |
| 3 | Satıcı ödemesi hesaplama | Commission calculation |
| 4 | Emanet bakiye takibi | Balance tracking |

#### Section #52 Pazaryeri Faturalama (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 5 | Abonelik yönetimi | Subscription DocType |
| 6 | Borç takibi | Outstanding tracking |
| 7 | Ödeme hatırlatma | Scheduled notification |
| 8 | Hesap askıya alma | Status workflow |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 9 | Ödeme koşulları DocType | Payment Terms Template |
| 10 | Satıcı bazlı ödeme koşulları | Seller-specific terms |
| 11 | Abonelik periyot yönetimi | Subscription Period |
| 12 | Ülke bazlı KDV | Tax Template by country |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| ~~Ödeme Yöntemleri~~ (Section 16) | Strikethrough - Tamamlanmış | - |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Payments & Finance kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **12 aktif madde:** Section #33, #52 ve ek notlardan toplam 12 aktif gereksinim.

2. **Finansal altyapı:** Emanet hesabı ve faturalama pazaryerinin gelir modeli için kritik.

3. **Abonelik sistemi:** Satıcı abonelik yönetimi platform sürdürülebilirliği için gerekli.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/012-payments-finance.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #33 Emanet Hesabı | Payments & Finance | 012 |
| Section #52 Pazaryeri Faturalama | Payments & Finance | 012 |
| Ödeme koşulları (Ek notlar) | Payments & Finance | 012 |
| ~~Section #16~~ | - | - (Filtrelendi) |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Emanet Hesabı
- [ ] Escrow Account DocType oluştur
- [ ] Platform Fee Link field
- [ ] Satıcı Link field
- [ ] Bakiye field'ları (toplam, bloke, kullanılabilir)
- [ ] Komisyon hesaplama logic
- [ ] Payout (ödeme) işlemi

#### Pazaryeri Faturalama
- [ ] Marketplace Subscription DocType
- [ ] Abonelik planları (Basic, Pro, Enterprise)
- [ ] Abonelik periyodu (monthly, yearly)
- [ ] Borç takip mekanizması
- [ ] Otomatik ödeme hatırlatma (scheduled email)
- [ ] Hesap askıya alma workflow

#### Ödeme Koşulları
- [ ] Seller Payment Terms DocType
- [ ] Satıcı bazlı ödeme vadeleri
- [ ] Default ödeme koşulları şablonu
- [ ] Vade hesaplama

#### Vergi Yönetimi
- [ ] Ülke bazlı KDV oranları tablosu
- [ ] Tax Template yapılandırması
- [ ] Otomatik vergi hesaplama

### Kabul Kriterleri

1. Emanet hesabı oluşturulabilmeli ve takip edilebilmeli
2. Platform komisyonu otomatik hesaplanmalı
3. Satıcıya ödeme (payout) yapılabilmeli
4. Abonelik planları tanımlanabilmeli
5. Abonelik durumu (aktif, askıya alınmış, iptal) yönetilebilmeli
6. Borç hatırlatma bildirimi gönderilmeli
7. Satıcı bazlı ödeme koşulları tanımlanabilmeli
8. Ülke bazlı KDV doğru uygulanmalı

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
