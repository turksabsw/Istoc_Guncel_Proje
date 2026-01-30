# BIG TRADE HUB - Strikethrough Filtreleme Raporu

## Filtreleme Özeti

| Durum | Madde Aralığı | Toplam | Açıklama |
|-------|---------------|--------|----------|
| **FİLTRELENDİ** | 1-30 | 30 | Tamamlanmış (~~strikethrough~~) |
| **AKTİF** | 31-53 | 23 | Task'lara dönüştürülecek |
| **EK NOTLAR** | Satır 667-999 | 80+ | Bullet point gereksinimler |

---

## FİLTRELENEN MADDELER (1-30)

Aşağıdaki maddeler `~~strikethrough~~` formatında olup **tamamlanmış** kabul edilir ve task üretiminden **hariç tutulmuştur**:

| No | Bölüm | Satır | Durum |
|----|-------|-------|-------|
| 1 | ~~Genel~~ | 3 | ❌ Filtrelendi |
| 2 | ~~Hatalar~~ | 94 | ❌ Filtrelendi |
| 3 | ~~Menü~~ | 108 | ❌ Filtrelendi |
| 4 | ~~Yapay Zeka~~ | 132 | ❌ Filtrelendi |
| 5 | ~~Mobil Uygulama~~ | 148 | ❌ Filtrelendi |
| 6 | ~~Mesajlaşma ve helpdesk~~ | 152 | ❌ Filtrelendi |
| 7 | ~~Google Analistik Entegrasyonu~~ | 162 | ❌ Filtrelendi |
| 8 | ~~Review~~ | 174 | ❌ Filtrelendi |
| 9 | ~~Moderation Case~~ | 198 | ❌ Filtrelendi |
| 10 | ~~İmport Job~~ | 204 | ❌ Filtrelendi |
| 11 | ~~Organizasyon~~ | 212 | ❌ Filtrelendi |
| 12 | ~~Dashboard ve Analizler~~ | 225 | ❌ Filtrelendi |
| 13 | ~~Liste ve favori~~ | 235 | ❌ Filtrelendi |
| 14 | ~~Reklam yönetimi~~ | 251 | ❌ Filtrelendi |
| 15 | ~~Kampanya Yönetimi~~ | 269 | ❌ Filtrelendi |
| 16 | ~~Ödeme Yöntemleri~~ | 275 | ❌ Filtrelendi |
| 17 | ~~Premium Alıcı ve Satıcı~~ | 291 | ❌ Filtrelendi |
| 18 | ~~Denetleme ve Veri Doğrulama Merkezi~~ | 297 | ❌ Filtrelendi |
| 19 | ~~Risk Yönetimi~~ | 309 | ❌ Filtrelendi |
| 20 | ~~Satıcı – Müşteri ilişkileri~~ | 321 | ❌ Filtrelendi |
| 21 | ~~Market Place Shipment~~ | 329 | ❌ Filtrelendi |
| 22 | ~~Shipping Rule~~ | 343 | ❌ Filtrelendi |
| 23 | ~~Sepet~~ | 351 | ❌ Filtrelendi |
| 24 | ~~Market Place Orders~~ | 371 | ❌ Filtrelendi |
| 25 | ~~Sub Order~~ | 377 | ❌ Filtrelendi |
| 26 | ~~Sevk Belgesi~~ | 381 | ❌ Filtrelendi |
| 27 | ~~Cron BI ya da API Entegrasyonu~~ | 387 | ❌ Filtrelendi |
| 28 | ~~Seller Başvurusu~~ | 407 | ❌ Filtrelendi |
| 29 | ~~Seller Profile~~ | 419 | ❌ Filtrelendi |
| 30 | ~~Seller Level~~ | 433 | ❌ Filtrelendi |

**Toplam Filtrelenen:** 30 madde

---

## AKTİF MADDELER (31-53)

Aşağıdaki maddeler **aktif** olup task dosyalarına dönüştürülecektir:

### Alıcı Yönetimi (2 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 31 | **Alıcı** | 439 | Alıcı kategorisi, MYK karşılıkları, müşteri derecelendirme (A,B,C,D,E,F) | ✅ Aktif |
| 32 | **Alıcı KPI** | 449 | KPI şablonları, otomatik veri çekme, parametreler, template ataması | ✅ Aktif |

**Detaylar:**
- Alıcı aynı zamanda satıcı olabilir
- Alıcı seviyesi (gold, silver, platinum) olmalı
- Alıcı değerlendirme metrikleri satıcıdan farklı
- 2 farklı child doctypes gerekli: [Alıcı | Satıcı]

---

### Finans (1 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 33 | **Emanet Hesabı** | 469 | Platform ücreti bağlantısı | ✅ Aktif |

---

### Katalog Yönetimi (5 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 34 | **Kategoriler** | 473 | Görünüm şablonları (grid/line), ikon (SVG), ağaç modu, sanal kategori, template engine, ilgili kategoriler | ✅ Aktif |
| 35 | **Listeleme** | 499 | İlan türü, kondisyon (yeni/demo/ikinci el), ilişkili ürünler, miktara bağlı JSON | ✅ Aktif |
| 36 | **SKU** | 511 | Veri kalitesi, depo DocType, fiyat listesi, birimler (koli/kutu/adet), minimum satış, miktar adımı, ürün özelleştirme, SKU generator | ✅ Aktif |
| 37 | **Attribute Set** | 533 | Miras alma mekanizması, çoklu set desteği, attribute grup | ✅ Aktif |
| 38 | **Media Asset** | 541 | Varlık sahipliği (kiracı mı/satıcı mı?) | ✅ Aktif |

---

### Satıcı Yönetimi (3 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 39 | **Seller Metrics** | 545 | Otomatik veri çekme, istatistik hesaplama | ✅ Aktif |
| 40 | **Seller Tag Rule** | 549 | Kural JSON yapısı, alıcı için de kullanım | ✅ Aktif |
| 51 | **Satıcı Paneli** | 617 | Yetkilendirme, sayfa tasarlama, menüler, müşteriler, istatistikler, siparişler, iadeler, ödeme koşulları, sevkiyat, sözleşmeler, finans | ✅ Aktif |

---

### BuyBox ve Marka (2 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 41 | **Pazaryeri ve Marka Sahibi Ürünleri (Buy Box)** | 555 | BuyBox mantığı | ✅ Aktif |
| 42 | **Marka Sahipliği** | 557 | Authorized seller, satıcı engelleme/izin verme | ✅ Aktif |

---

### B2B ve RFQ (4 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 43 | **Satınalma Platformu** | 561 | Teklif mektubu, teklif şekli (açık indirim/kapalı mektup) | ✅ Aktif |
| 44 | **RFQ** | 569 | Görüntüleme sınırlaması (paket bazlı), hata düzeltme | ✅ Aktif |
| 45 | **RFQ Quote** | 575 | Ürün satırları, teklif fiyatı, paket bazlı teklif görme | ✅ Aktif |
| 53 | **Toptan Satınalma** | 653 | Toptan mal satmak isteyen için teklif gönderme DocType | ✅ Aktif |

---

### Diğer Sistemler (6 madde)

| No | Bölüm | Satır | Alt Maddeler | Durum |
|----|-------|-------|--------------|-------|
| 46 | **Filtre Ayarları** | 583 | Filter generator engine, sıra, gösterim şekli, facets, admin yönetimi | ✅ Aktif |
| 47 | **Sertifikalar** | 597 | Ürün ve yönetim sertifikaları, DocType | ✅ Aktif |
| 48 | **Hedef Segment** | 601 | Demografik, sektör, etiket, takipçiler, target segment | ✅ Aktif |
| 49 | **Alıcı Satıcı İstihbaratı** | 605 | KYC, moderasyon | ✅ Aktif |
| 50 | **Sözleşme Merkezi** | 609 | Contract rules, sözleşme onayı, uygulama koşulları | ✅ Aktif |
| 52 | **Pazaryeri Faturalama** | 641 | Abonelikler, borç takibi, ödeme hatırlatma, askıya alma | ✅ Aktif |

**Toplam Aktif Madde:** 23 madde

---

## EK NOTLAR (Satır 667-999)

Bu bölümden elde edilen ek gereksinimler **aktif** olarak işaretlenmiştir:

### Rol ve Yetki Gereksinimleri
- ✅ RBAC ve ABAC dikkatli şekilde belirlenip atanmalı
- ✅ Marka sahibi rolü tanımlanmalı
- ✅ Alıcı rolleri (admin, editör) tanımlanmalı
- ✅ Satıcı rolleri tanımlanmalı
- ✅ Birbirinin siparişine müdahale engellenmeli

### Form ve DocType Gereksinimleri
- ✅ Form özelleştirme sayfası gerekli
- ✅ Child table hesaplamaları düzeltilmeli
- ✅ Her DocType için rehber
- ✅ Her field için rehber (? ve ! detaylı placeholder)
- ✅ JSON alanlar için generator mini app

### Kiracı-Satıcı İlişkileri
- ✅ Kiracı ID yerine isim görünmeli
- ✅ Kiracı-satıcı hiyerarşisi (kiracı üstte)
- ✅ Satıcı seçildiğinde kiracı otomatik read-only
- ✅ Her satıcının bir kiracısı olmalı
- ✅ Satıcı ile organizasyon bağlı

### Media ve Asset Yönetimi
- ✅ Media library: Her kullanıcı sadece kendi medyalarını görmeli
- ✅ Varlığın sahibi satıcı olmalı

### Adres ve Konum
- ✅ Mahalleye kadar seçebilmeli, yazabilmeli
- ✅ Birden fazla adres eklenebilmeli
- ✅ Birden fazla lokasyon/depo/dükkan (child table)
- ✅ İstanbul filtresi koyunca sadece orası gelmeli

### Kategori ve Filtre
- ✅ Kompleks kategori ağacı yapısı
- ✅ Satıcı kendi kırılımlarını oluşturabilmeli
- ✅ Kategorilere icon (SVG) koyulabilmeli
- ✅ Kategoriler ana yerden açılmamalı
- ✅ Filtre paneli açılıp kapanabilmeli

### Marka Yönetimi
- ✅ Marka DocType olmalı, sahiplenmeli
- ✅ Marka tescili süper admin onayı
- ✅ Marka sahibi ürünlerinin kimin satacağına karar vermeli
- ✅ Eksik varyant talebi gönderme

### Sepet ve Sipariş
- ✅ Ürünler satıcı bazlı görüntülenmeli
- ✅ Satıcı sepet sepet ödeme
- ✅ Sepeti koruma (zamansal)
- ✅ Create butonu (Sales Order → Sales Invoice mantığı)
- ✅ Bakiye siparişi / kalan sipariş takibi
- ✅ Yarım sevkiyat irsaliyesi

### KPI ve Metrikler
- ✅ Alıcı ve satıcı metrikleri
- ✅ Alıcı KPI şablonu (default + özelleştirilebilir)
- ✅ Parametreler belirlenip grafiklerle gösterim
- ✅ Farklı metriklerle puanlama sistemi

### Sözleşme ve Sertifika
- ✅ Sözleşmeler gerekli yerlere otomatik çağırılmalı
- ✅ Sözleşme kuralları (herkese farklı)
- ✅ Contract ve Consent center geliştirilmeli
- ✅ Sertifika DocType (ürüne ve kullanıcılara entegre)

### Ödeme ve Faturalama
- ✅ Ödeme koşulları ayrı DocType
- ✅ Satıcıya özel ödeme belirleme
- ✅ Abonelik takibi, askıya alma
- ✅ Ülke bazlı KDV oranları

### Frontend ve UX
- ✅ SEO, JSON-LD, schema
- ✅ Headless frontend PWA uyumlu manifest
- ✅ Resimler sol tarafta başlık altında
- ✅ Farklı listeleme biçimleri

### BUYBOX Gereksinimleri
- ✅ BuyBox mantığı oluşturulmalı
- ✅ Marka sahibi satıcı kontrolü
- ✅ Varyant talep sistemi

### Diğer
- ✅ Çoklu dil desteği
- ✅ Telefon kodu ve ticari bölgeler (GitHub repo)
- ✅ VKN/TC kontrolü admin onayı
- ✅ Bütün connections konulmalı
- ✅ İlişkili alanlar filtrelenebilmeli
- ✅ Manuel JSON'lar düzenlenecek

**Toplam Ek Not:** 80+ madde

---

## FİLTRELEME SONUCU

### Hariç Tutulan (30 madde)
```
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30
```

### Dahil Edilen - Ana Bölümler (23 madde)
```
31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43,
44, 45, 46, 47, 48, 49, 50, 51, 52, 53
```

### Dahil Edilen - Ek Notlar (80+ madde)
- Satır 667-999 arasındaki tüm bullet point gereksinimler

---

## SONUÇ

✅ **Filtreleme Tamamlandı**

| Metrik | Değer |
|--------|-------|
| Filtrelenen (Strikethrough) | 30 madde |
| Aktif Ana Bölüm | 23 madde |
| Aktif Ek Not | 80+ madde |
| **Toplam Aktif İçerik** | 100+ madde |

Bu doküman, sonraki fazlarda (Phase 3: Category Mapping) kullanılmak üzere filtreleme sonuçlarını içermektedir.

---

*Oluşturulma Tarihi: 2026-01-30*
*Kaynak: BIG TRADE HUB.md*
