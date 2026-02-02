# Task: Adres ve Lokasyon Yönetimi - Türkiye Hiyerarşik Adres Sistemi

## Özet

TR TradeHub pazaryeri platformu için Türkiye'ye özel adres hiyerarşisi (Ülke → İl → İlçe → Mahalle), çoklu adres/lokasyon desteği ve coğrafi filtreleme altyapısının oluşturulması. Bu task, satıcı/alıcı adres bilgilerinin yönetimi ve kargo/teslimat işlemleri için temel veri yapısını sağlar.

## Bağlam

- **Modül:** Core / Master Data
- **Öncelik:** high
- **Tahmini Karmaşıklık:** standard
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri için)

## Kapsam

### Yapılacaklar

#### A. Türkiye Adres Hiyerarşisi DocType'ları

- [ ] `Country` DocType doğrulama (mevcut Frappe Country kullanılabilir)
- [ ] `City` (İl) DocType oluştur - 81 il verisi ile
- [ ] `District` (İlçe) DocType oluştur - City'ye Link Field ile bağlı
- [ ] `Neighborhood` (Mahalle) DocType oluştur - District'e Link Field ile bağlı
- [ ] Mahalle alanında hem seçim hem de manuel yazım desteği (Link + Data fallback)
- [ ] İl-İlçe-Mahalle master data import scripti hazırla

#### B. Çoklu Adres ve Lokasyon Yönetimi

- [ ] `Address Item` Child Table oluştur (birden fazla adres desteği)
- [ ] Adres tipi alanı ekle: Fatura, Teslimat, Depo, Mağaza
- [ ] `Location Item` Child Table oluştur (depo/dükkan/şube yönetimi)
- [ ] Lokasyon tipi alanı ekle: Merkez, Depo, Showroom, Mağaza
- [ ] Varsayılan adres/lokasyon işaretleme özelliği
- [ ] Seller ve Buyer DocType'larına Child Table entegrasyonu

#### C. Cascading Dropdown ve Filtreleme

- [ ] İl seçildiğinde sadece ilgili ilçeleri getiren `set_query` filtresi
- [ ] İlçe seçildiğinde sadece ilgili mahalleleri getiren `set_query` filtresi
- [ ] Bağımlı alan temizleme: İl değiştiğinde ilçe ve mahalle sıfırlansın
- [ ] Coğrafi filtreleme: "İstanbul" filtresi uygulandığında sadece İstanbul verileri
- [ ] Filtreleme için `get_query` ve `validate` hook'ları

#### D. Telefon Kodları ve Ticari Bölgeler

- [ ] `Phone Code` DocType oluştur - ülke ve şehir kodları için
- [ ] Türkiye 81 il için telefon alan kodları verisi
- [ ] `Commercial Region` DocType oluştur - plaka kodu bazlı bölgeler
- [ ] Ticari bölge tanımları: Marmara, Ege, İç Anadolu, vb.
- [ ] GitHub repo'dan telefon/bölge verisi import mekanizması

### Kapsam Dışı

- OpenStreetMap harita entegrasyonu (020-frontend-ux.md task'ında)
- GPS koordinat bazlı mesafe hesaplamaları
- Kargo firması API entegrasyonları (012-logistics-shipping.md task'ında)
- Uluslararası adres formatları (sadece Türkiye odaklı)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Country` (Ülke - mevcut Frappe)
- `City` (İl - yeni)
- `District` (İlçe - yeni)
- `Neighborhood` (Mahalle - yeni)
- `Address Item` (Adres Child Table - yeni)
- `Location Item` (Lokasyon Child Table - yeni)
- `Phone Code` (Telefon Kodu - yeni)
- `Commercial Region` (Ticari Bölge - yeni)
- `Seller` (Satıcı - mevcut, child table eklenecek)
- `Buyer` (Alıcı - mevcut, child table eklenecek)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── city/
│   │   │   ├── city.json              # İl DocType tanımı
│   │   │   └── city.py                # validation
│   │   ├── district/
│   │   │   ├── district.json          # İlçe DocType, city Link
│   │   │   └── district.py            # set_query logic
│   │   ├── neighborhood/
│   │   │   ├── neighborhood.json      # Mahalle DocType
│   │   │   └── neighborhood.py        # cascade logic
│   │   ├── address_item/
│   │   │   └── address_item.json      # Child Table
│   │   ├── location_item/
│   │   │   └── location_item.json     # Child Table
│   │   ├── phone_code/
│   │   │   └── phone_code.json        # Telefon kodları
│   │   └── commercial_region/
│   │       └── commercial_region.json # Ticari bölgeler
│   └── setup/
│       └── setup_turkey_data.py       # Master data import
└── fixtures/
    ├── city.json                       # 81 il verisi
    ├── district.json                   # İlçe verileri
    └── phone_code.json                 # Telefon kodları
```

### Kabul Kriterleri

1. Kullanıcı Ülke → İl → İlçe → Mahalle sırasıyla seçebilmeli (cascading dropdown)
2. İl seçildiğinde sadece o ile ait ilçeler dropdown'da görünmeli
3. İlçe seçildiğinde sadece o ilçeye ait mahalleler görünmeli
4. İl değiştirildiğinde ilçe ve mahalle alanları otomatik sıfırlanmalı
5. Bir satıcıya birden fazla adres (fatura, teslimat, vb.) eklenebilmeli
6. Bir satıcının birden fazla lokasyonu (depo, mağaza) olabilmeli
7. Varsayılan adres/lokasyon işaretlenebilmeli
8. Telefon alan kodları il bazlı doğru görünmeli (0212, 0216, 0312, vb.)
9. 81 il, ilgili ilçeler ve temel mahalle verileri yüklenmiş olmalı
10. Coğrafi filtreleme (örn: İstanbul satıcıları) çalışıyor olmalı

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans |
| `Child Table` | DocType içinde tablo yapısı |
| `set_query` | Link field dropdown filtreleme |
| `get_query` | Server-side filtreleme fonksiyonu |
| `fetch_from` | Bağlı DocType'tan alan çekme |
| `depends_on` | Alan görünürlük koşulu |
| `fixtures` | Varsayılan veri dosyaları |

### Master Data Kaynakları

- **Türkiye İl/İlçe Verileri:** Nüfus ve Vatandaşlık İşleri kaynaklı
- **Telefon Kodları:** GitHub açık kaynak repoları
- **Plaka Kodları:** Resmi plaka kodu listesi (01-81)

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 009-seller-management.md (Satıcı adres yönetimi)
- 011-buyer-management.md (Alıcı adres yönetimi)
- 012-logistics-shipping.md (Teslimat adresleri)

### Önerilen Uygulama Sırası

1. **Faz 1:** Temel DocType'ları oluştur (City, District, Neighborhood)
2. **Faz 2:** Master data import scriptini çalıştır
3. **Faz 3:** Child Table'ları oluştur ve Seller/Buyer'a ekle
4. **Faz 4:** Cascading dropdown ve `set_query` filtrelerini uygula
5. **Faz 5:** Telefon kodları ve ticari bölge verilerini ekle

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md ek not maddelerini kapsar:

- Satır 820: Mahalleye kadar seçebilmeli, yazabilmeli
- Satır 822: Birden fazla adres eklenebilmeli
- Satır 824: Birden fazla lokasyon/depo/dükkan (child table)
- Satır 826: İstanbul filtresi koyunca sadece orası gelmeli
- Satır 934: Telefon kodu ve ticari bölgeler (GitHub repo)

---

*Task ID: 003*
*Kategori: Address & Location*
*Oluşturulma Tarihi: 2026-01-30*
