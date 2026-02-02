# Kategori Eşleştirmesi: Orders & Cart (Kategori 8)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 8 |
| **Kategori Adı** | Orders & Cart |
| **Öncelik** | medium |
| **Beklenen Task Sayısı** | 1 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Çoklu satıcı sepet
- Marketplace Orders
- Sub Order
- Abandoned cart

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Detaylar |
|----------|--------|-------|----------|
| 23 | ~~Sepet~~ | ❌ Filtrelendi | Tamamlanmış |
| 24 | ~~Market Place Orders~~ | ❌ Filtrelendi | Tamamlanmış |
| 25 | ~~Sub Order~~ | ❌ Filtrelendi | Tamamlanmış |
| 26 | ~~Sevk Belgesi~~ | ❌ Filtrelendi | Tamamlanmış |

**Sonuç:** Ana bölümlerde Orders & Cart ile ilgili bölümler **tamamlanmış** durumda, ancak Ek Notlarda aktif gereksinimler mevcuttur.

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 910 | Ürünler satıcı bazlı görüntülenmeli | high | ✅ Aktif |
| 912 | Satıcı sepet sepet ödeme | high | ✅ Aktif |
| 914 | Sepeti koruma (zamansal) | medium | ✅ Aktif |
| 916 | Create butonu (Sales Order → Sales Invoice mantığı) | medium | ✅ Aktif |
| 918 | Bakiye siparişi / kalan sipariş takibi | medium | ✅ Aktif |
| 920 | Yarım sevkiyat irsaliyesi | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Orders & Cart Kategorisine Dahil Edilecek Maddeler

#### Ek Notlardan (Aktif Gereksinimler)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Satıcı bazlı ürün gruplama | Group by seller logic |
| 2 | Satıcı bazlı ödeme (split payment) | Payment splitting |
| 3 | Sepet rezervasyonu (cart TTL) | Scheduled job, expiry |
| 4 | Create butonu (Order → Invoice) | Document creation flow |
| 5 | Bakiye sipariş takibi (partial delivery) | Order status tracking |
| 6 | Yarım sevkiyat irsaliyesi | Partial delivery note |
| 7 | Abandoned cart analizi | Cart tracking, notifications |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| ~~Sepet~~ (Section 23) | Strikethrough - Tamamlanmış | - |
| ~~Market Place Orders~~ (Section 24) | Strikethrough - Tamamlanmış | - |
| ~~Sub Order~~ (Section 25) | Strikethrough - Tamamlanmış | - |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Orders & Cart kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **7 aktif madde:** Ek notlardan toplam 7 aktif gereksinim tespit edildi.

2. **Ek özellikler:** Temel yapı tamamlanmış olsa da ek özellikler (sepet koruma, bakiye sipariş) gerekiyor.

3. **İş akışı:** Satıcı bazlı ödeme ve sipariş akışı kritik iş mantığı.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/008-orders-cart.md` | ✅ OLUŞTURULACAK |

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Satıcı bazlı sepet (Ek notlar) | Orders & Cart | 008 |
| Sepet koruma (Ek notlar) | Orders & Cart | 008 |
| Bakiye sipariş (Ek notlar) | Orders & Cart | 008 |
| ~~Section #23-26~~ | - | - (Filtrelendi) |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

#### Sepet Geliştirmeleri
- [ ] Satıcı bazlı ürün gruplandırma (Cart'ta seller grouping)
- [ ] Sepet koruma mekanizması (TTL, scheduled job)
- [ ] Abandoned cart tespiti ve bildirimi
- [ ] Sepet expiry uyarısı

#### Sipariş Geliştirmeleri
- [ ] Satıcı bazlı ödeme bölme (payment splitting)
- [ ] Order → Invoice create butonu
- [ ] Bakiye sipariş durumu (pending delivery)
- [ ] Kısmi teslimat takibi

#### Sevkiyat
- [ ] Yarım sevkiyat irsaliyesi desteği
- [ ] Kalan miktar hesaplama
- [ ] Teslimat durumu güncelleme

### Kabul Kriterleri

1. Sepetteki ürünler satıcı bazlı gruplandırılmalı
2. Her satıcı için ayrı ödeme yapılabilmeli
3. Sepet belirli süre sonra otomatik temizlenmeli (configurable)
4. Siparişten tek tıkla fatura oluşturulabilmeli
5. Kısmi teslimat yapılabilmeli ve kalan takip edilebilmeli
6. Abandoned cart için bildirim gönderilmeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
