# Task: Sözleşmeler ve Uyumluluk - Sözleşme Merkezi, KYC ve Sertifika Yönetimi

## Özet

TR TradeHub pazaryeri platformu için sözleşme ve uyumluluk altyapısının oluşturulması. Bu task, sözleşme merkezi (contract center), sözleşme kuralları (contract rules), KYC (Know Your Customer) doğrulama süreci, VKN/TC kimlik kontrolü, sertifika yönetimi, kullanıcı onay merkezi (consent center) ve otomatik sözleşme tetikleme sistemini kapsar.

## Bağlam

- **Modül:** Contracts & Compliance
- **Öncelik:** low
- **Tahmini Karmaşıklık:** complex
- **Bağımlılıklar:** 002-core-architecture.md (tenant-seller ilişkileri), 009-seller-management.md (satıcı profili), 011-buyer-management.md (alıcı profili)

## Kapsam

### Yapılacaklar

#### A. Certificate (Sertifika) DocType

- [ ] `Certificate` DocType oluştur
- [ ] `certificate_name` Data field ekle (sertifika adı)
- [ ] `certificate_type` Select field ekle (ISO, CE, TSE, HALAL, KOSHER, ORGANIC, GMP, vb.)
- [ ] `certificate_number` Data field ekle (sertifika numarası)
- [ ] `issuing_authority` Data field ekle (veren kurum)
- [ ] `issue_date` Date field ekle (verilme tarihi)
- [ ] `expiry_date` Date field ekle (geçerlilik bitiş tarihi)
- [ ] `certificate_file` Attach field ekle (sertifika dosyası PDF/JPG)
- [ ] `verification_status` Select field ekle (pending, verified, rejected, expired)
- [ ] `verified_by` Link field ekle (User DocType'a - onaylayan admin)
- [ ] `verified_date` Datetime field ekle
- [ ] `rejection_reason` Text field ekle
- [ ] `notes` Text field ekle

#### B. Certificate Assignment (Sertifika Atama) Sistemi

- [ ] `Certificate Item` Child Table DocType oluştur (ürüne sertifika bağlama)
  - `certificate` Link field (Certificate DocType'a)
  - `item` Link field (Item/SKU DocType'a)
  - `is_primary` Checkbox field (ana sertifika mı)
- [ ] `Certificate Company` Child Table DocType oluştur (şirkete sertifika bağlama)
  - `certificate` Link field (Certificate DocType'a)
  - `company` Link field (Company DocType'a)
  - `department` Data field (ilgili departman)
- [ ] `Certificate User` Child Table DocType oluştur (kullanıcıya sertifika bağlama)
  - `certificate` Link field (Certificate DocType'a)
  - `user` Link field (User DocType'a)
  - `certificate_role` Select field (personal, professional)
- [ ] Sertifika geçerlilik kontrolü scheduled job
- [ ] Süresi dolacak sertifika bildirimi (30 gün önce)

#### C. Certificate Type (Sertifika Türü) DocType

- [ ] `Certificate Type` DocType oluştur
- [ ] `type_name` Data field ekle
- [ ] `type_code` Data field ekle (ISO_9001, CE_MARKING, vb.)
- [ ] `description` Text field ekle
- [ ] `category` Select field ekle (quality, safety, environmental, religious, industry)
- [ ] `applicable_to` Multi Select field ekle (product, company, user)
- [ ] `required_for_categories` Link field ekle (Marketplace Category'ye - hangi kategorilerde zorunlu)
- [ ] `is_active` Checkbox field ekle
- [ ] Varsayılan sertifika türleri fixture (ISO 9001, CE, TSE, HALAL, KOSHER, vb.)

#### D. KYC (Know Your Customer) DocType

- [ ] `KYC` DocType oluştur
- [ ] `party_type` Select field ekle (seller, buyer, company)
- [ ] `party` Dynamic Link field ekle (Seller/Buyer/Company)
- [ ] `kyc_status` Select field ekle (not_started, in_progress, pending_review, approved, rejected, expired)
- [ ] `kyc_level` Select field ekle (basic, standard, enhanced)
- [ ] `submission_date` Date field ekle
- [ ] `review_date` Date field ekle
- [ ] `reviewed_by` Link field ekle (User DocType'a)
- [ ] `expiry_date` Date field ekle (KYC geçerlilik süresi)
- [ ] `risk_score` Int field ekle (0-100 arası)
- [ ] `risk_level` Select field ekle (low, medium, high)
- [ ] `notes` Text field ekle
- [ ] `rejection_reason` Text field ekle

#### E. KYC Document (KYC Belgesi) Child Table

- [ ] `KYC Document` Child Table DocType oluştur
- [ ] `document_type` Select field ekle (national_id, passport, tax_certificate, trade_registry, signature_circular, bank_statement, utility_bill)
- [ ] `document_file` Attach field ekle
- [ ] `document_number` Data field ekle
- [ ] `issue_date` Date field ekle
- [ ] `expiry_date` Date field ekle
- [ ] `verification_status` Select field ekle (pending, verified, rejected)
- [ ] `verified_by` Link field ekle
- [ ] `verified_date` Datetime field ekle
- [ ] `rejection_reason` Text field ekle

#### F. VKN/TC Kimlik Doğrulama

- [ ] `Identity Verification` DocType oluştur
- [ ] `verification_type` Select field ekle (tc_kimlik, vkn, mersis)
- [ ] `id_number` Data field ekle (TC veya VKN numarası)
- [ ] `name_on_document` Data field ekle (belgedeki isim)
- [ ] `verification_status` Select field ekle (pending, verified, failed, manual_review)
- [ ] `verification_date` Datetime field ekle
- [ ] `verification_source` Select field ekle (api, manual)
- [ ] `api_response` JSON field ekle (API yanıtı kayıt)
- [ ] `manual_reviewer` Link field ekle (User DocType'a)
- [ ] `notes` Text field ekle
- [ ] TC Kimlik doğrulama API entegrasyonu (MERNİS placeholder)
- [ ] VKN doğrulama API entegrasyonu (GİB placeholder)
- [ ] Admin manuel onay workflow'u

#### G. Contract (Sözleşme) DocType

- [ ] `Contract` DocType oluştur
- [ ] `contract_name` Data field ekle
- [ ] `contract_type` Select field ekle (seller_agreement, buyer_terms, privacy_policy, kvkk, commercial_communication, marketplace_rules)
- [ ] `version` Data field ekle (1.0, 1.1, 2.0 formatı)
- [ ] `effective_date` Date field ekle (yürürlük tarihi)
- [ ] `expiry_date` Date field ekle (bitiş tarihi - opsiyonel)
- [ ] `content` Text Editor field ekle (sözleşme içeriği HTML)
- [ ] `content_plain` Long Text field ekle (düz metin versiyonu)
- [ ] `summary` Text field ekle (kısa özet)
- [ ] `status` Select field ekle (draft, active, superseded, archived)
- [ ] `supersedes` Link field ekle (önceki versiyon)
- [ ] `language` Link field ekle (Language DocType'a)
- [ ] `is_mandatory` Checkbox field ekle (kabul zorunlu mu)
- [ ] `applicable_to` Multi Select field ekle (seller, buyer, all_users)
- [ ] `created_by` Link field ekle (User)
- [ ] `approved_by` Link field ekle (User)
- [ ] `approval_date` Datetime field ekle

#### H. Contract Rule (Sözleşme Kuralı) DocType

- [ ] `Contract Rule` DocType oluştur
- [ ] `rule_name` Data field ekle
- [ ] `contract` Link field ekle (Contract DocType'a)
- [ ] `rule_type` Select field ekle (show_on_registration, show_on_order, show_on_listing, periodic_renewal, category_specific)
- [ ] `target_party_type` Select field ekle (seller, buyer, all)
- [ ] `target_user_segment` Link field ekle (User Segment'e - opsiyonel)
- [ ] `target_seller_tier` Link field ekle (Seller Level'a - opsiyonel)
- [ ] `target_category` Link field ekle (Marketplace Category'ye - opsiyonel)
- [ ] `trigger_event` Select field ekle (registration, first_listing, first_order, annually, on_category_change)
- [ ] `is_blocking` Checkbox field ekle (işlem engelleyici mi)
- [ ] `priority` Int field ekle (çakışma durumunda öncelik)
- [ ] `is_active` Checkbox field ekle
- [ ] `valid_from` Date field ekle
- [ ] `valid_until` Date field ekle

#### I. User Consent (Kullanıcı Onayı) DocType

- [ ] `User Consent` DocType oluştur
- [ ] `user` Link field ekle (User DocType'a)
- [ ] `contract` Link field ekle (Contract DocType'a)
- [ ] `contract_version` Data field ekle (onaylanan versiyon)
- [ ] `consent_status` Select field ekle (pending, accepted, rejected, withdrawn)
- [ ] `consent_date` Datetime field ekle
- [ ] `consent_ip_address` Data field ekle
- [ ] `consent_user_agent` Data field ekle (tarayıcı bilgisi)
- [ ] `withdrawal_date` Datetime field ekle (geri çekme tarihi)
- [ ] `withdrawal_reason` Text field ekle
- [ ] `is_current` Checkbox field ekle (geçerli onay mı)
- [ ] Onay geçmişi takibi (versiyon bazlı)
- [ ] Toplu onay güncelleme (sözleşme yenilendiğinde)

#### J. Consent Center (Onay Merkezi)

- [ ] `Consent Category` DocType oluştur
  - `category_name` Data field (KVKK, Ticari İletişim, Çerez Politikası, vb.)
  - `category_code` Data field (kvkk, commercial, cookies)
  - `description` Text field
  - `is_mandatory` Checkbox field (zorunlu mu)
  - `can_withdraw` Checkbox field (geri çekilebilir mi)
- [ ] Kullanıcı tercih yönetimi sayfası
- [ ] Onay durumu özet görünümü
- [ ] Toplu onay yönetimi (admin için)
- [ ] Consent audit trail (tüm değişiklikler loglanır)

#### K. Otomatik Sözleşme Tetikleme

- [ ] Hook-based sözleşme gösterimi:
  - Kayıt sırasında (on_user_registration)
  - İlk ilan eklemede (on_first_listing)
  - İlk siparişte (on_first_order)
  - Yıllık yenileme (annual_renewal scheduled job)
  - Kategori değişikliğinde (on_category_change)
- [ ] Sözleşme modalı/sayfası frontend bileşeni
- [ ] İşlem engelleme (sözleşme kabul edilmeden devam edilemez)
- [ ] Sözleşme kabul durumu kontrolü API
- [ ] Bekleyen sözleşmeler bildirimi

#### L. KYC Risk Değerlendirmesi

- [ ] Risk skoru hesaplama algoritması:
  - Belge eksikliği: +20 puan
  - Doğrulama başarısızlığı: +30 puan
  - Geçmiş sorunlar: +25 puan
  - Yüksek işlem hacmi: +15 puan (inceleme gerektirir)
  - Uzun süreli müşteri: -20 puan
- [ ] `KYC Risk Factor` DocType oluştur
  - `factor_name` Data field
  - `factor_code` Data field
  - `weight` Int field (ağırlık)
  - `description` Text field
- [ ] Otomatik risk seviyesi atama:
  - 0-30: Low
  - 31-60: Medium
  - 61-100: High
- [ ] Yüksek riskli kullanıcı bildirimi (admin'e)
- [ ] Risk bazlı işlem limitleri

#### M. Admin Onay Workflow'u

- [ ] KYC onay workflow'u:
  - Submitted → Under Review → Approved/Rejected
- [ ] Sertifika onay workflow'u:
  - Submitted → Verification → Approved/Rejected
- [ ] Identity verification onay workflow'u:
  - Pending → Manual Review (API başarısız olursa) → Verified/Failed
- [ ] Bulk approval özelliği (toplu onay)
- [ ] Onay notları ve geçmişi
- [ ] Onay SLA takibi (24 saat içinde inceleme)

#### N. Dashboard ve Raporlama

- [ ] Compliance Dashboard widget'ları:
  - Bekleyen KYC başvuruları
  - Süresi dolacak sertifikalar
  - Bekleyen sözleşme onayları
  - KYC risk dağılımı
  - Günlük/haftalık onay istatistikleri
- [ ] KYC Status Report
- [ ] Certificate Expiry Report
- [ ] Contract Acceptance Report
- [ ] Consent Analytics Report
- [ ] Risk Assessment Report

#### O. Bildirimler

- [ ] KYC başvurusu alındı bildirimi
- [ ] KYC onaylandı/reddedildi bildirimi
- [ ] Sertifika süresi dolacak uyarısı (30/15/7 gün)
- [ ] Sertifika süresi doldu bildirimi
- [ ] Yeni sözleşme versiyonu bildirimi
- [ ] Sözleşme kabul bekliyor hatırlatması
- [ ] Yüksek risk skoru uyarısı (admin'e)
- [ ] KYC yenileme hatırlatması

### Kapsam Dışı

- E-imza entegrasyonu (ayrı entegrasyon task'ı)
- MERNİS/GİB API gerçek entegrasyonu (placeholder oluşturulacak)
- Uluslararası KYC standartları (AML/CFT) - ilk fazda Türkiye odaklı
- Blockchain bazlı sözleşme doğrulama
- GDPR compliance (KVKK odaklı)
- Avukat/hukuk iş akışı yönetimi

## Teknik Detaylar

### Etkilenen DocType'lar

- `Certificate` (Sertifika - yeni)
- `Certificate Type` (Sertifika Türü - yeni)
- `Certificate Item` (Ürün Sertifikası - yeni, child table)
- `Certificate Company` (Şirket Sertifikası - yeni, child table)
- `Certificate User` (Kullanıcı Sertifikası - yeni, child table)
- `KYC` (Know Your Customer - yeni)
- `KYC Document` (KYC Belgesi - yeni, child table)
- `KYC Risk Factor` (Risk Faktörü - yeni)
- `Identity Verification` (Kimlik Doğrulama - yeni)
- `Contract` (Sözleşme - yeni)
- `Contract Rule` (Sözleşme Kuralı - yeni)
- `User Consent` (Kullanıcı Onayı - yeni)
- `Consent Category` (Onay Kategorisi - yeni)
- `Seller` (Satıcı - mevcut, güncelleme: kyc_status, certificates linkler)
- `Buyer` (Alıcı - mevcut, güncelleme: kyc_status link)

### Etkilenen Dosyalar (Tahmini)

```
tr_trade_hub/
├── tr_trade_hub/
│   ├── doctype/
│   │   ├── certificate/
│   │   │   ├── certificate.json              # DocType tanımı
│   │   │   └── certificate.py                # doğrulama logic
│   │   ├── certificate_type/
│   │   │   ├── certificate_type.json         # DocType tanımı
│   │   │   └── certificate_type.py           # tip yönetimi
│   │   ├── certificate_item/
│   │   │   └── certificate_item.json         # Child table
│   │   ├── certificate_company/
│   │   │   └── certificate_company.json      # Child table
│   │   ├── certificate_user/
│   │   │   └── certificate_user.json         # Child table
│   │   ├── kyc/
│   │   │   ├── kyc.json                      # DocType tanımı
│   │   │   └── kyc.py                        # KYC süreci, risk hesaplama
│   │   ├── kyc_document/
│   │   │   └── kyc_document.json             # Child table
│   │   ├── kyc_risk_factor/
│   │   │   ├── kyc_risk_factor.json          # DocType tanımı
│   │   │   └── kyc_risk_factor.py            # risk ağırlık hesaplama
│   │   ├── identity_verification/
│   │   │   ├── identity_verification.json    # DocType tanımı
│   │   │   └── identity_verification.py      # TC/VKN doğrulama logic
│   │   ├── contract/
│   │   │   ├── contract.json                 # DocType tanımı
│   │   │   └── contract.py                   # versiyon yönetimi
│   │   ├── contract_rule/
│   │   │   ├── contract_rule.json            # DocType tanımı
│   │   │   └── contract_rule.py              # kural değerlendirme
│   │   ├── user_consent/
│   │   │   ├── user_consent.json             # DocType tanımı
│   │   │   └── user_consent.py               # onay takibi
│   │   ├── consent_category/
│   │   │   ├── consent_category.json         # DocType tanımı
│   │   │   └── consent_category.py           # kategori yönetimi
│   │   ├── seller/
│   │   │   └── seller.json                   # kyc_status, certificates link
│   │   └── buyer/
│   │       └── buyer.json                    # kyc_status link
│   ├── scheduled_jobs/
│   │   ├── check_certificate_expiry.py       # sertifika süresi kontrolü
│   │   ├── check_kyc_expiry.py               # KYC süresi kontrolü
│   │   ├── annual_contract_renewal.py        # yıllık sözleşme yenileme
│   │   └── send_compliance_reminders.py      # uyumluluk hatırlatmaları
│   ├── api/
│   │   ├── kyc_api.py                        # KYC API'leri
│   │   ├── certificate_api.py                # Sertifika API'leri
│   │   ├── contract_api.py                   # Sözleşme API'leri
│   │   ├── consent_api.py                    # Onay API'leri
│   │   └── identity_verification_api.py      # Kimlik doğrulama API'leri
│   ├── services/
│   │   ├── tc_kimlik_service.py              # TC Kimlik doğrulama (placeholder)
│   │   ├── vkn_service.py                    # VKN doğrulama (placeholder)
│   │   ├── risk_scoring_service.py           # Risk skoru hesaplama
│   │   └── contract_trigger_service.py       # Sözleşme tetikleme
│   ├── report/
│   │   ├── kyc_status_report/
│   │   │   ├── kyc_status_report.json
│   │   │   └── kyc_status_report.py
│   │   ├── certificate_expiry_report/
│   │   │   ├── certificate_expiry_report.json
│   │   │   └── certificate_expiry_report.py
│   │   ├── contract_acceptance_report/
│   │   │   └── contract_acceptance_report.json
│   │   ├── consent_analytics_report/
│   │   │   └── consent_analytics_report.json
│   │   └── risk_assessment_report/
│   │       └── risk_assessment_report.json
│   └── hooks.py                              # scheduler entries, doc_events
└── fixtures/
    ├── certificate_type.json                 # varsayılan sertifika türleri
    ├── kyc_risk_factor.json                  # varsayılan risk faktörleri
    ├── consent_category.json                 # varsayılan onay kategorileri
    └── contract_template.json                # örnek sözleşme şablonları
```

### Kabul Kriterleri

1. Sertifika DocType oluşturulabilmeli ve ürüne/şirkete/kullanıcıya atanabilmeli
2. KYC süreci başlatılıp tamamlanabilmeli
3. VKN ve TC Kimlik doğrulaması yapılabilmeli (placeholder API ile)
4. KYC risk skoru otomatik hesaplanabilmeli
5. Sözleşme oluşturulabilmeli ve versiyonlanabilmeli
6. Sözleşme kuralları tanımlanabilmeli (kullanıcı segmentine göre)
7. Otomatik sözleşme tetiklemesi çalışmalı (kayıt, sipariş vb.)
8. Kullanıcı onayları takip edilebilmeli (consent audit trail)
9. Admin KYC ve sertifika onay workflow'u çalışmalı
10. Süresi dolacak sertifikalar için bildirim gönderilmeli
11. Compliance dashboard doğru metrikleri göstermeli
12. Tüm KYC ve onay işlemleri loglanmalı

## Notlar

### Frappe Terminolojisi Referansları

| Terim | Açıklama |
|-------|----------|
| `Link Field` | Başka DocType'a referans (certificate, contract) |
| `Dynamic Link` | Polymorphic referans (party_type + party) |
| `Child Table` | Ana DocType içinde alt tablo (KYC Document, Certificate Item) |
| `Workflow` | Durum geçişleri (KYC status, verification status) |
| `Scheduled Job` | Zamanlanmış görev (certificate expiry check) |
| `Fixture` | Varsayılan veri yükleme (certificate types, risk factors) |

### KYC Süreci Akışı

```
┌─────────────────────────────────────────────────────────────────────┐
│                        KYC Process Flow                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. Başvuru Başlatma                                                │
│     ┌──────────┐                                                    │
│     │ Kullanıcı│ ──► KYC DocType oluşturma ──► Status: not_started  │
│     └──────────┘                                                    │
│                                                                     │
│  2. Belge Yükleme                                                   │
│     ┌──────────┐                                                    │
│     │ Kullanıcı│ ──► KYC Document ekleme ──► Status: in_progress    │
│     └──────────┘                                                    │
│                                                                     │
│  3. Otomatik Doğrulama                                              │
│     ┌──────────┐                                                    │
│     │  Sistem  │ ──► TC/VKN API kontrolü ──► Identity Verification  │
│     └──────────┘                                                    │
│                                                                     │
│  4. Risk Değerlendirmesi                                            │
│     ┌──────────┐                                                    │
│     │  Sistem  │ ──► Risk skoru hesaplama ──► Risk seviyesi atama   │
│     └──────────┘                                                    │
│                                                                     │
│  5. Admin İncelemesi                                                │
│     ┌──────────┐                                                    │
│     │  Admin   │ ──► Belge kontrolü ──► Status: pending_review      │
│     └──────────┘                                                    │
│                                                                     │
│  6. Sonuç                                                           │
│     ┌──────────┐                                                    │
│     │  Admin   │ ──► Onay/Red kararı ──► Status: approved/rejected  │
│     └──────────┘                                                    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Sözleşme Tetikleme Mantığı

```
┌─────────────────────────────────────────────────────────────────────┐
│                  Contract Trigger Logic                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Trigger Event         │  Contract Type           │  Target         │
│  ─────────────────────┼────────────────────────────┼───────────────  │
│  registration          │  Privacy Policy, KVKK    │  all_users      │
│  seller_registration   │  Seller Agreement        │  seller         │
│  buyer_registration    │  Buyer Terms             │  buyer          │
│  first_listing         │  Marketplace Rules       │  seller         │
│  first_order           │  Purchase Agreement      │  buyer          │
│  category_change       │  Category Specific Terms │  seller         │
│  annual                │  All Active Contracts    │  all_users      │
│                                                                     │
│  İşlem Engelleme:                                                   │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │ is_blocking = True olan sözleşmeler kabul edilmeden         │   │
│  │ ilgili işlem (kayıt, ilan, sipariş) tamamlanamaz            │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Risk Skoru Hesaplama

```python
def calculate_kyc_risk_score(kyc_doc):
    """
    KYC risk skoru hesaplama.
    Returns: (risk_score, risk_level)
    """
    score = 0

    # Belge eksikliği kontrolü
    required_docs = get_required_documents(kyc_doc.kyc_level)
    submitted_docs = [d.document_type for d in kyc_doc.kyc_documents]
    missing_docs = set(required_docs) - set(submitted_docs)
    if missing_docs:
        score += 20 * len(missing_docs)

    # Doğrulama başarısızlığı
    failed_verifications = frappe.get_all(
        "Identity Verification",
        filters={"party": kyc_doc.party, "verification_status": "failed"},
        limit=5
    )
    score += 30 * len(failed_verifications)

    # Geçmiş sorunlar
    past_issues = frappe.get_all(
        "Moderation Case",
        filters={"party": kyc_doc.party, "status": "resolved_against"},
        limit=3
    )
    score += 25 * len(past_issues)

    # Yüksek işlem hacmi (inceleme gerektirir)
    if get_transaction_volume(kyc_doc.party) > HIGH_VOLUME_THRESHOLD:
        score += 15

    # Uzun süreli müşteri bonusu
    account_age = get_account_age_months(kyc_doc.party)
    if account_age > 12:
        score -= 20
    elif account_age > 6:
        score -= 10

    # Skor normalizasyonu (0-100)
    score = max(0, min(100, score))

    # Risk seviyesi belirleme
    if score <= 30:
        risk_level = "low"
    elif score <= 60:
        risk_level = "medium"
    else:
        risk_level = "high"

    return score, risk_level
```

### Sertifika Türleri (Varsayılan Fixture)

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Default Certificate Types                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Kalite Sertifikaları (quality):                                    │
│  ├── ISO 9001 - Kalite Yönetim Sistemi                              │
│  ├── ISO 14001 - Çevre Yönetim Sistemi                              │
│  ├── ISO 22000 - Gıda Güvenliği Yönetimi                            │
│  ├── ISO 27001 - Bilgi Güvenliği Yönetimi                           │
│  └── ISO 45001 - İş Sağlığı ve Güvenliği                            │
│                                                                     │
│  Güvenlik Sertifikaları (safety):                                   │
│  ├── CE Marking - Avrupa Uygunluk İşareti                           │
│  ├── TSE - Türk Standartları Enstitüsü                              │
│  ├── UL - Underwriters Laboratories                                 │
│  └── GMP - İyi Üretim Uygulamaları                                  │
│                                                                     │
│  Dini Sertifikalar (religious):                                     │
│  ├── HALAL - Helal Sertifikası                                      │
│  └── KOSHER - Koşer Sertifikası                                     │
│                                                                     │
│  Organik/Çevre (environmental):                                     │
│  ├── ORGANIC - Organik Ürün Sertifikası                             │
│  ├── FSC - Orman Yönetim Konseyi                                    │
│  └── OEKO-TEX - Tekstil Güvenliği                                   │
│                                                                     │
│  Sektörel (industry):                                               │
│  ├── HACCP - Tehlike Analizi ve Kritik Kontrol Noktaları            │
│  ├── IFS - Uluslararası Gıda Standardı                              │
│  └── BRC - İngiliz Perakende Konsorsiyumu                           │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Onay Kategorileri (Consent Categories)

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Consent Categories                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Zorunlu Onaylar (is_mandatory = True):                             │
│  ├── KVKK Aydınlatma Metni                                          │
│  ├── Kullanıcı Sözleşmesi                                           │
│  └── Gizlilik Politikası                                            │
│                                                                     │
│  İsteğe Bağlı Onaylar (is_mandatory = False):                       │
│  ├── Ticari Elektronik İleti (SMS/E-posta)                          │
│  ├── Kişiselleştirilmiş Reklam                                      │
│  ├── Çerez Tercihleri (Analitik, Pazarlama)                         │
│  ├── Üçüncü Taraf Veri Paylaşımı                                    │
│  └── Anket ve Araştırma Katılımı                                    │
│                                                                     │
│  Geri Çekilebilirlik:                                               │
│  ├── can_withdraw = True: İsteğe bağlı tüm onaylar                  │
│  └── can_withdraw = False: Hizmet için zorunlu onaylar              │
│      (geri çekilirse hesap kapatılır)                               │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Scheduled Job Konfigürasyonu

```python
# hooks.py

scheduler_events = {
    "daily": [
        "tr_trade_hub.scheduled_jobs.check_certificate_expiry.send_expiry_warnings",
        "tr_trade_hub.scheduled_jobs.check_kyc_expiry.check_kyc_renewals",
        "tr_trade_hub.scheduled_jobs.send_compliance_reminders.send_pending_reminders"
    ],
    "weekly": [
        "tr_trade_hub.scheduled_jobs.annual_contract_renewal.check_annual_renewals"
    ],
    "monthly": [
        "tr_trade_hub.scheduled_jobs.check_certificate_expiry.expire_certificates"
    ]
}

doc_events = {
    "User": {
        "after_insert": "tr_trade_hub.services.contract_trigger_service.on_user_registration"
    },
    "Listing": {
        "after_insert": "tr_trade_hub.services.contract_trigger_service.on_first_listing"
    },
    "Sales Order": {
        "after_insert": "tr_trade_hub.services.contract_trigger_service.on_first_order"
    }
}
```

### Bağımlı Task'lar

Bu task tamamlandıktan sonra aşağıdaki task'lar kolaylaşır:

- 009-seller-management.md (Satıcı KYC durumu)
- 011-buyer-management.md (Alıcı KYC durumu)
- 010-seller-panel.md (Satıcı sertifika yönetimi)
- 012-payments-finance.md (KYC onaylı satıcılara payout)

### Önerilen Uygulama Sırası

1. **Faz 1:** Certificate Type DocType ve fixture oluşturma
2. **Faz 2:** Certificate DocType oluşturma
3. **Faz 3:** Certificate assignment child table'ları
4. **Faz 4:** KYC DocType ve KYC Document child table
5. **Faz 5:** Identity Verification DocType
6. **Faz 6:** KYC Risk Factor ve risk hesaplama
7. **Faz 7:** Contract DocType ve versiyon yönetimi
8. **Faz 8:** Contract Rule DocType
9. **Faz 9:** User Consent DocType ve Consent Category
10. **Faz 10:** Otomatik sözleşme tetikleme hooks
11. **Faz 11:** Admin onay workflow'ları
12. **Faz 12:** Scheduled jobs (expiry check, reminders)
13. **Faz 13:** Dashboard ve raporlama
14. **Faz 14:** Bildirimler

### Kaynak Backlog Referansları

Bu task aşağıdaki BIG TRADE HUB.md maddelerini kapsar:

- Section #47 Sertifikalar:
  - Certificate DocType
  - Ürün ve yönetim sertifikaları
  - Sertifika doğrulama

- Section #49 Alıcı Satıcı İstihbaratı:
  - KYC DocType
  - Kullanıcı doğrulama
  - Risk değerlendirmesi

- Section #50 Sözleşme Merkezi:
  - Contract DocType
  - Contract Rule DocType
  - Sözleşme onay mekanizması
  - Versiyon kontrolü

- Ek Notlar:
  - Otomatik sözleşme tetikleme
  - Kullanıcı bazlı sözleşme kuralları
  - Consent center
  - VKN/TC doğrulama
  - Admin onay workflow'u

### Güvenlik Notları

- KYC belgeleri encrypted at rest saklanmalı
- TC/VKN numaraları maskelenmeli (sadece son 4 hane görünür)
- Sözleşme kabul IP ve timestamp mutlaka loglanmalı
- Admin onay işlemleri audit trail'e kaydedilmeli
- KYC belgelere sadece yetkili admin erişebilmeli
- Risk skoru hesaplama logları tutulmalı
- Consent withdrawal işlemleri geri alınamaz şekilde loglanmalı
- API rate limiting for verification endpoints

---

*Task ID: 015*
*Kategori: Contracts & Compliance*
*Oluşturulma Tarihi: 2026-01-30*
