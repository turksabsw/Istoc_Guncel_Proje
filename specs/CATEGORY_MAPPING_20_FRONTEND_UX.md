# Kategori Eşleştirmesi: Frontend & UX (Kategori 20)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 20 |
| **Kategori Adı** | Frontend & UX |
| **Öncelik** | low |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- JSON→UI çevirme
- DocType form iyileştirmeleri
- SEO

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 46 | **Filtre ayarları** | ✅ Aktif | Filter generator engine, sıra, gösterim şekli, facets, admin yönetimi |
| 48 | **Hedef Segment** | ✅ Aktif | Demografik, sektör, etiket, takipçiler, target segment |

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 980 | SEO, JSON-LD, schema | medium | ✅ Aktif |
| 982 | Headless frontend PWA uyumlu manifest | medium | ✅ Aktif |
| 984 | Resimler sol tarafta başlık altında | low | ✅ Aktif |
| 986 | Farklı listeleme biçimleri | medium | ✅ Aktif |
| 988 | Filtre paneli açılıp kapanabilmeli | low | ✅ Aktif |
| 706 | Manuel JSON'lar düzenlenecek | medium | ✅ Aktif |
| 690 | Form özelleştirme sayfası gerekli | medium | ✅ Aktif |
| 694 | Her DocType için rehber | low | ✅ Aktif |
| 696 | Her field için rehber (? ve ! detaylı placeholder) | low | ✅ Aktif |
| 698 | JSON alanlar için generator mini app | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Frontend & UX Kategorisine Dahil Edilecek Maddeler

#### Section #46 Filtre Ayarları (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Filter Generator Engine | Custom filter builder |
| 2 | Filtre sıralama | Sort order config |
| 3 | Gösterim şekli (checkbox, slider, dropdown) | Display type |
| 4 | Facets yapısı | Faceted search |
| 5 | Admin yönetimi | Filter admin panel |

#### Section #48 Hedef Segment (Ana Bölüm)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 6 | Demografik segmentasyon | Demographic fields |
| 7 | Sektör segmentasyonu | Industry targeting |
| 8 | Etiket bazlı hedefleme | Tag-based targeting |
| 9 | Takipçi sistemi | Follower/Following |
| 10 | Target Segment DocType | Custom DocType |

#### Ek Notlardan

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 11 | SEO ve JSON-LD | Meta tags, structured data |
| 12 | PWA manifest | Web app manifest |
| 13 | Layout düzenlemeleri | Form layout |
| 14 | Farklı liste görünümleri | List view templates |
| 15 | Filtre paneli UX | Collapsible panel |
| 16 | JSON editor arayüzü | Code Editor widget |
| 17 | Form özelleştirme | Customize Form enhancements |
| 18 | DocType rehberleri | Help documentation |
| 19 | Field placeholder'ları | Detailed placeholders |
| 20 | JSON generator mini app | Helper tool |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| Kategori görselleri | Catalog Categories'de | 004 |
| Media görünümü | Media Assets'te | 007 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Frontend & UX kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **20 aktif madde:** Section #46, #48 ve ek notlardan toplam 20 aktif gereksinim.

2. **Kullanıcı deneyimi:** Filtre, SEO ve form iyileştirmeleri kullanıcı deneyimini doğrudan etkiler.

3. **Yönetici araçları:** Filter generator ve JSON editor gibi araçlar admin verimliliğini artırır.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/020-frontend-ux.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Section #46 Filtre Ayarları | Frontend & UX | 020 |
| Section #48 Hedef Segment | Frontend & UX | 020 |
| SEO/JSON-LD (Ek notlar) | Frontend & UX | 020 |
| Form özelleştirme (Ek notlar) | Frontend & UX | 020 |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Filter System
- [ ] Filter Configuration DocType
- [ ] Filter Generator Engine
- [ ] Filtre tipi seçimi (checkbox, slider, dropdown, range)
- [ ] Filtre sıralama yapılandırması
- [ ] Faceted search implementasyonu
- [ ] Admin filter yönetim paneli
- [ ] Filtre paneli açılır/kapanır yapısı

#### Target Segment
- [ ] Target Segment DocType
- [ ] Demografik alanlar (yaş, cinsiyet, konum)
- [ ] Sektör alanları
- [ ] Etiket sistemi
- [ ] Takipçi/Takip edilen sistemi

#### SEO ve PWA
- [ ] Meta tag yönetimi
- [ ] JSON-LD yapısal veri
- [ ] Schema.org uyumu
- [ ] PWA manifest dosyası
- [ ] Service worker (offline support)

#### Form ve UX
- [ ] Form özelleştirme geliştirmeleri
- [ ] DocType bazlı rehber sistemi
- [ ] Field placeholder'ları (? help, ! required)
- [ ] JSON field editor widget
- [ ] JSON generator mini uygulaması
- [ ] Farklı liste görünüm şablonları

### Kabul Kriterleri

1. Filtre yapılandırması admin panelinden yapılabilmeli
2. Farklı filtre tipleri desteklenmeli
3. SEO meta taglar otomatik oluşturulmalı
4. JSON-LD yapısal veri ürün sayfalarında olmalı
5. PWA olarak yüklenebilmeli
6. DocType'lar için rehber görüntülenebilmeli
7. JSON alanları görsel editör ile düzenlenebilmeli
8. Hedef segment tanımlanabilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
