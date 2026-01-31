# Task: Temel Mimari - Tenant-Seller-Organization ve RBAC/ABAC Yetki Sistemi

## Özet

TR TradeHub pazaryeri platformunun temel mimari bileşenlerini oluşturan Kiracı-Satıcı-Organizasyon ilişki yapısı, rol tabanlı (RBAC) ve özellik tabanlı (ABAC) erişim kontrolü sisteminin tasarlanması ve implementasyonu. Bu task, tüm diğer modüllerin bağımlı olduğu çekirdek yapıyı oluşturur.

## Bağlam

- **Modül:** Core / Architecture
- **Öncelik:** high
- **Tahmini Karmaşıklık:** complex
- **Bağımlılıklar:** Yok (temel mimari - diğer tüm task'lar buna bağımlı)

## Kapsam

### Yapılacaklar

#### A. Tenant-Seller-Organization İlişkileri

- [ ] Tenant (Kiracı) DocType'ta `title_field` ayarla - ID (Ten-0002) yerine isim gösterimi
- [ ] Seller DocType'ta `tenant` field'ını mandatory yap (`reqd: 1`)
- [ ] Seller seçildiğinde Tenant otomatik doldurma hook'u ekle (`fetch_from`)
- [ ] Tenant-Seller-Organization hiyerarşik ilişki şeması oluştur (kiracı > satıcı)
- [ ] Bağlantılı field'lar için `fetch_from` konfigürasyonları uygula
- [ ] Read-only davranışları için `set_value` ve `read_only` logic implementasyonu
- [ ] Satıcı ile Organizasyon arasındaki bağlantıyı (`depends_on`) kur
- [ ] İlişkili alanların farklı seçilememesi için validation kuralları

#### B. RBAC/ABAC Yetki Sistemi

- [ ] Rol yapısını netleştir ve dokümante et
- [ ] Marka Sahibi rolü tanımla ve oluştur (Custom Role)
- [ ] Alıcı rolleri tanımla: Alıcı Admin, Alıcı Editör (Role hierarchy)
- [ ] Satıcı rolleri tanımla ve permission'ları ata
- [ ] Her rol için DocType permission matrisi oluştur
- [ ] Sipariş müdahale engeli için row-level permission uygula (`if_owner`, `owner` field)
- [ ] Admin-only alanlar için `permlevel` ayarları yap
- [ ] RBAC/ABAC paket yapısı oluştur (PIM benzeri modüler yapı)
- [ ] Rol bazlı read-only kısımları belirle (admin dışı kullanıcılar dokunamamalı)

#### C. Multi-tenancy Altyapısı

- [ ] User Permission ile tenant bazlı veri izolasyonu kur
- [ ] `set_query` ile ilişkili alan filtrelemesi uygula
- [ ] Connections (Links) section konfigürasyonlarını tamamla
- [ ] Birbiri ile ilişkili alanlar için filtreli listeleme uygula
- [ ] Select dropdown seçildiğinde bağlı alanların otomatik dolmasını sağla

### Kapsam Dışı

- Media library erişim kontrolü (007-catalog-media-assets.md task'ında)
- Marka DocType oluşturma ve marka sahipliği (017-buybox-brand.md task'ında)
- Spesifik modül bazlı (Orders, RFQ, vb.) permission ince ayarları
- Frontend rol gösterimi ve UI kısıtlamaları (020-frontend-ux.md task'ında)

## Teknik Detaylar

### Etkilenen DocType'lar

- `Tenant` (Kiracı)
- `Seller` (Satıcı)
- `Organization` (Organizasyon)
- `User` (Kullanıcı)
- `Role` (Rol)
- `Role Profile` (Rol Profili)
- `User Permission` (Kullanıcı İzni)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── tenant/
│   │   │   ├── tenant.json          # title_field, permissions
│   │   │   └── tenant.py            # validation hooks
│   │   ├── seller/
│   │   │   ├── seller.json          # tenant mandatory, fetch_from
│   │   │   └── seller.py            # auto-fill hooks
│   │   └── organization/
│   │       ├── organization.json    # seller link
│   │       └── organization.py      # validation
│   ├── setup/
│   │   └── install.py               # rol tanımları
│   └── permissions/
│       └── custom_permissions.py     # RBAC/ABAC logic
└── fixtures/
    ├── role.json                     # rol export
    └── role_profile.json             # rol profil export
```

### Kabul Kriterleri

1. Satıcı seçildiğinde Kiracı otomatik dolmalı ve read-only olmalı
2. Her satıcının mutlaka bir kiracısı olmalı (save sırasında validation hatası)
3. Kiracı listelerinde ID (Ten-0002) yerine isim görünmeli
4. Tüm roller tanımlı ve DocType'lara permission'lar atanmış olmalı
5. Kullanıcı sadece kendi tenant/seller verilerini görmeli (User Permission aktif)
6. Bir satıcı başka satıcının siparişine ve verilerine erişememeli
7. Admin rolü tüm verilere erişebilmeli, diğer roller kısıtlı olmalı
8. Bağlantılı alanlar (tenant-seller-organization) tutarsız seçilememelicd (validation)
9. `set_query` filtreleri aktif ve doğru çalışıyor olmalı

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `title_field` | DocType'ta listelemede gösterilecek alan |
| `reqd: 1` | Zorunlu alan (mandatory) |
| `fetch_from` | Başka DocType'tan otomatik değer çekme |
| `set_query` | Link field için filtreleme query'si |
| `permlevel` | Alan bazlı izin seviyesi (0-9) |
| `if_owner` | Sadece kayıt sahibine izin |
| `User Permission` | Kullanıcı bazlı veri filtreleme |

### Kritik Bağımlılıklar

Bu task tamamlanmadan aşağıdaki task'lar **başlamamalıdır**:

- 009-seller-management.md (Satıcı Yönetimi)
- 010-seller-panel.md (Satıcı Paneli)
- 011-buyer-management.md (Alıcı Yönetimi)
- 008-orders-cart.md (Siparişler - tenant izolasyonu gerektirir)

### Önerilen Uygulama Sırası

1. **Faz 1:** DocType ilişkileri (tenant → seller → organization)
2. **Faz 2:** Rol tanımlamaları ve temel permission'lar
3. **Faz 3:** Row-level security ve User Permission
4. **Faz 4:** Validation hook'ları ve `set_query` filtreleri

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md ek not maddelerini kapsar:

- Satır 810, 812, 814, 840, 966: Kiracı-Satıcı ilişkileri
- Satır 675, 677, 679, 681, 683, 874, 860, 1013: RBAC/ABAC gereksinimleri
- Satır 5, 926, 830, 868, 928: Multi-tenancy ve bağlantılı alan kontrolleri

---

*Task ID: 002*
*Kategori: Core Architecture*
*Oluşturulma Tarihi: 2026-01-30*
