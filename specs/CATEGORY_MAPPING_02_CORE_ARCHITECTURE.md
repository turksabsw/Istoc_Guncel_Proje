# Kategori Eşleştirmesi: Core Architecture (Kategori 2)

## Kategori Bilgileri

| Alan | Değer |
|------|-------|
| **Kategori No** | 2 |
| **Kategori Adı** | Core Architecture |
| **Öncelik** | high |
| **Beklenen Task Sayısı** | 1-2 |

## Kaynak Analizi

### Spec'te Tanımlanan Kapsam
- Tenant-Seller-Organization ilişkileri
- RBAC/ABAC (Role-Based / Attribute-Based Access Control)
- Multi-tenancy yönetimi
- Rol yönetimi

### BIG TRADE HUB.md Analizi

#### Ana Bölümler (1-53)

| Bölüm No | Başlık | Durum | Core Architecture İlişkisi |
|----------|--------|-------|----------------------------|
| 11 | ~~Organizasyon~~ | ❌ Filtrelendi | Organizasyon yapısı tamamlanmış |
| 21 | ~~Kiracı – Satıcı~~ | ❌ Filtrelendi | Temel ilişki tamamlanmış |

**Sonuç:** Ana bölümlerde Core Architecture ile ilgili bölümler **tamamlanmış** durumda, ancak Ek Notlarda aktif gereksinimler var.

#### Ek Notlar (Satır 667-999) - AKTİF MADDELER

##### 1. Kiracı-Satıcı-Organizasyon İlişkileri

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 810 | Kiracı Ten-0002 yerine isim olarak gelmeli | high | ✅ Aktif |
| 812 | Kiracının farklı satıcıları olabilir, kiracı satıcıdan daha üstte | high | ✅ Aktif |
| 812 | Satıcı seçildiğinde kiracı otomatik olarak read-only gelsin | high | ✅ Aktif |
| 814 | Satıcı ile organizasyon aynı bağlı | high | ✅ Aktif |
| 840 | Her satıcının bir kiracısı olmalı | critical | ✅ Aktif |
| 966 | Satıcı girilince kiracı default olarak dolmalı | high | ✅ Aktif |
| 868 | Seçenekli-birbiri ile bağlantılı fieldlar otomatik gelmeli, read-only olmalı | medium | ✅ Aktif |
| 928 | Select dropdown seçildiğinde bağlı olan fieldlar otomatik dolmalı | medium | ✅ Aktif |

##### 2. RBAC/ABAC (Rol ve Yetki Yönetimi)

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 675 | Roller, yetkiler netleşsin | critical | ✅ Aktif |
| 677 | Marka sahibi rolü tanımlanmalı | high | ✅ Aktif |
| 679 | Alıcı rolleri (admin, editör) tanımlanmalı | high | ✅ Aktif |
| 681 | Satıcı rolleri tanımlanmalı | high | ✅ Aktif |
| 683 | Birbirinin siparişine müdahale engellenmeli | critical | ✅ Aktif |
| 874 | RBAC ve ABAC dikkatli şekilde belirlenip atanmalı | critical | ✅ Aktif |
| 860 | Rol bazlı read-only kısımları (admin dışı kullanıcılar dokunamamalı) | high | ✅ Aktif |
| 1013 | istoç için ayrı RBAC/ABAC paketi olsun (PIM benzeri) | medium | ✅ Aktif |

##### 3. Multi-tenancy ve Bağlantılar

| Satır | Madde | Öncelik | Durum |
|-------|-------|---------|-------|
| 5 | İlişkili alanlar farklı seçilebiliyor - düzeltilmeli | high | ✅ Aktif |
| 926 | Bütün connections konulmalı | medium | ✅ Aktif |
| 830 | Birbiri ile ilişkili alanlar filtre ile listelenmeli | medium | ✅ Aktif |

---

## Kategori Eşleştirme Kararı

### ✅ Core Architecture Kategorisine Dahil Edilecek Maddeler

#### Grup A: Tenant-Seller-Organization İlişkileri (Yüksek Öncelik)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Kiracı ID yerine isim görünmeli | Link Field display, `title_field` |
| 2 | Kiracı-satıcı hiyerarşisi (kiracı üstte) | DocType hierarchy, parent-child |
| 3 | Satıcı seçildiğinde kiracı otomatik read-only | `set_value` + `read_only: 1` |
| 4 | Satıcı ile organizasyon bağlı | Link Field, `depends_on` |
| 5 | Her satıcının bir kiracısı olmalı (mandatory) | `reqd: 1` constraint |
| 6 | Bağlantılı fieldlar otomatik dolmalı | `fetch_from`, `set_query` |

#### Grup B: RBAC/ABAC (Kritik Öncelik)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | Rol yapısı netleştirilmeli | Role definition, permissions |
| 2 | Marka sahibi rolü | Custom Role |
| 3 | Alıcı rolleri (admin, editör) | Role hierarchy |
| 4 | Satıcı rolleri | Role permissions |
| 5 | Sipariş müdahale engeli | Row-level permissions, `owner` field |
| 6 | Rol bazlı read-only | `permlevel`, `if_owner` |
| 7 | RBAC/ABAC paket yapısı | Permission rules, User Permission |

#### Grup C: Multi-tenancy (Orta Öncelik)

| No | Madde | Frappe Terminolojisi |
|----|-------|---------------------|
| 1 | İlişkili alan kontrolleri | Validation hooks |
| 2 | Connections yapısı | Links section, related documents |
| 3 | Filtreli ilişkili alanlar | `set_query` with filters |

### ❌ Hariç Tutulan Maddeler

| Madde | Sebep | Hedef Kategori |
|-------|-------|----------------|
| ~~Organizasyon~~ (Section 11) | Strikethrough - Tamamlanmış | - |
| ~~Kiracı – Satıcı~~ (Section 21) | Strikethrough - Tamamlanmış | - |
| Media library erişim kontrolü | Media Assets kategorisinde | 007 |
| Marka DocType ve sahiplik | BuyBox & Brand kategorisinde | 017 |

---

## Sonuç ve Öneri

### Kategori Durumu: **AKTİF**

Core Architecture kategorisi için task dosyası **OLUŞTURULACAKTIR**. Sebepleri:

1. **20+ aktif madde:** Ek notlardan (satır 667-999) toplam 20'den fazla aktif gereksinim tespit edildi.

2. **Kritik öncelik:** RBAC/ABAC ve tenant-seller ilişkileri sistem güvenliği ve veri bütünlüğü için kritik.

3. **Çapraz bağımlılık:** Diğer tüm kategoriler (Seller, Buyer, Orders, vb.) Core Architecture'a bağımlı.

4. **Frappe best practices:** DocType ilişkileri, rol yönetimi ve permission yapısı Frappe mimarisinin temelidir.

### Task Dosyası Kararı

| Dosya | Durum |
|-------|-------|
| `specs/002-core-architecture.md` | ✅ OLUŞTURULACAK |

### Task İçeriği Özeti

Task dosyası şu ana bölümleri içerecek:

1. **Tenant-Seller-Organization DocType İlişkileri**
   - Link Field konfigürasyonları
   - Otomatik doldurma (fetch_from)
   - Read-only davranışları
   - Hiyerarşik yapı

2. **RBAC/ABAC Yetki Sistemi**
   - Rol tanımlamaları (Marka Sahibi, Alıcı Admin, Satıcı, vb.)
   - Permission kuralları
   - Row-level security
   - Sipariş/veri izolasyonu

3. **Multi-tenancy Altyapısı**
   - Tenant bazlı veri filtreleme
   - User Permission yapısı
   - Connections ve related documents

---

## Eşleştirme Tablosu

| Kaynak | Hedef Kategori | Task Numarası |
|--------|----------------|---------------|
| Kiracı-Satıcı ilişkileri (Ek notlar) | Core Architecture | 002 |
| RBAC/ABAC gereksinimleri (Ek notlar) | Core Architecture | 002 |
| Multi-tenancy kontrolleri (Ek notlar) | Core Architecture | 002 |
| ~~Section #11 Organizasyon~~ | - | - (Filtrelendi) |
| ~~Section #21 Kiracı – Satıcı~~ | - | - (Filtrelendi) |

---

## Detaylı Madde Listesi (Task Dosyası İçin Kaynak)

### Yapılacaklar Listesi

- [ ] Tenant (Kiracı) DocType'ta `title_field` ayarla - ID yerine isim gösterimi
- [ ] Seller DocType'ta `tenant` field'ını mandatory yap
- [ ] Seller seçildiğinde Tenant otomatik doldurma hook'u ekle
- [ ] Tenant-Seller-Organization hiyerarşik ilişki şeması oluştur
- [ ] Bağlantılı field'lar için `fetch_from` konfigürasyonları
- [ ] Read-only davranışları için `set_value` ve `read_only` logic

- [ ] Rol tanımları oluştur: Marka Sahibi, Alıcı Admin, Alıcı Editör, Satıcı
- [ ] Her rol için DocType permission matrisi
- [ ] Row-level permission: Kullanıcı sadece kendi verilerini görsün
- [ ] Sipariş müdahale engeli için `if_owner` ve `owner` field kullanımı
- [ ] Admin-only alanlar için `permlevel` ayarları

- [ ] User Permission ile tenant bazlı veri izolasyonu
- [ ] `set_query` ile ilişkili alan filtrelemesi
- [ ] Connections (Links) section konfigürasyonları

### Kabul Kriterleri

1. Satıcı seçildiğinde Kiracı otomatik dolmalı ve read-only olmalı
2. Her satıcının mutlaka bir kiracısı olmalı (validation)
3. Roller tanımlı ve permission'lar atanmış olmalı
4. Kullanıcı sadece kendi tenant/seller verilerini görmeli
5. Bir satıcı başka satıcının siparişine erişememeli

---

*Analiz Tarihi: 2026-01-30*
*Durum: Kategori eşleştirmesi tamamlandı - AKTİF kategori*
