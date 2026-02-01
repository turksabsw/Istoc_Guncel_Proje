# 015 - Contracts & Compliance (Sözleşmeler ve Uyumluluk)

## Özet

Bu modül TR-TradeHub platformu için sözleşme yönetimi, KYC/KYB doğrulama, risk skorlaması, sertifika yönetimi ve KVKK uyumlu kullanıcı onay sistemlerini tanımlar. Güvenilir bir B2B/B4B/C2C pazaryeri için kritik öneme sahip olan uyumluluk bileşenlerini kapsar.

**Modül Önceliği:** Düşük (Low)
**Karmaşıklık:** Karmaşık (Complex)
**Tahmini DocType Sayısı:** 14

## Bağlam ve Bağımlılıklar

### Bağımlılıklar (Dependencies)

| Bağımlılık | Dosya | Açıklama |
|------------|-------|----------|
| User | Frappe Core | Kullanıcı kimlik doğrulama |
| Seller | 009-seller-management.md | Satıcı profili ve onay durumu |
| Buyer | 011-buyer-management.md | Alıcı profili |
| Company | ERPNext | Şirket bilgileri |
| Item | 005-catalog-listing-sku.md | Ürün sertifikasyonu |
| Subscription Plan | 012-payments-finance.md | Paket bazlı özellik limitleri |

### İlişkili Modüller

- **009-seller-management.md**: Satıcı onboarding sürecinde KYC entegrasyonu
- **011-buyer-management.md**: Kurumsal alıcı doğrulama
- **012-payments-finance.md**: Ödeme riski değerlendirmesi
- **016-rfq-b2b.md**: Teklif süreçlerinde sözleşme kontrolü

## Kapsam

### Bu Modül Kapsar

- [x] Sertifika yönetimi (CE, ISO, TSE, Halal, vb.)
- [x] Sertifika türü tanımları
- [x] Sertifika atama (Item, Company, User)
- [x] KYC/KYB doğrulama süreci
- [x] Kimlik doğrulama (VKN/TCKN)
- [x] Platform sözleşmeleri
- [x] Sözleşme kuralları ve koşulları
- [x] KVKK uyumlu onay yönetimi
- [x] Risk skorlama sistemi
- [x] Otomatik doğrulama tetikleyicileri
- [x] Uyumluluk raporları
- [x] Admin onay iş akışları

### Kapsam Dışı

- Ödeme işlemleri (012-payments-finance.md)
- E-Fatura entegrasyonu (012-payments-finance.md)
- Sipariş yönetimi (010-order-management.md)

---

## Teknik Detaylar

### 1. DocType Tanımları

#### A. Certificate Type (Sertifika Türü) DocType

Sistemde kullanılacak sertifika türlerinin tanımı.

- [ ] `Certificate Type` DocType oluştur
- [ ] `type_code` Data field ekle (ISO, CE, TSE, HALAL, ORGANIC, GMP, vb.)
- [ ] `type_name` Data field ekle (Sertifika türü adı)
- [ ] `type_name_en` Data field ekle (İngilizce isim)
- [ ] `description` Text field ekle (Açıklama)
- [ ] `issuing_authority` Data field ekle (Veren kurum - opsiyonel)
- [ ] `validity_period_months` Int field ekle (Varsayılan geçerlilik süresi - ay)
- [ ] `requires_renewal_alert` Checkbox field ekle (Yenileme hatırlatması gerekli mi)
- [ ] `renewal_alert_days` Int field ekle (Kaç gün önce hatırlat - varsayılan 30)
- [ ] `applicable_to` Select field ekle (Item, Company, User, All)
- [ ] `is_mandatory` Checkbox field ekle (Zorunlu sertifika mı)
- [ ] `category_restrictions` Table MultiSelect field ekle (Kategori kısıtlamaları)
- [ ] `document_required` Checkbox field ekle (Belge yüklemesi zorunlu mu)
- [ ] `verification_type` Select field ekle (Manual, Automatic, Third-Party API)
- [ ] `enabled` Checkbox field ekle (Aktif/Pasif - varsayılan: aktif)

```python
# Örnek Certificate Type kayıtları (fixtures)
certificate_types = [
    {"type_code": "ISO_9001", "type_name": "ISO 9001 Kalite Yönetimi", "validity_period_months": 36},
    {"type_code": "ISO_14001", "type_name": "ISO 14001 Çevre Yönetimi", "validity_period_months": 36},
    {"type_code": "CE", "type_name": "CE Belgesi", "validity_period_months": 60},
    {"type_code": "TSE", "type_name": "TSE Belgesi", "validity_period_months": 24},
    {"type_code": "HALAL", "type_name": "Helal Sertifikası", "validity_period_months": 12},
    {"type_code": "ORGANIC", "type_name": "Organik Sertifikası", "validity_period_months": 12},
    {"type_code": "GMP", "type_name": "İyi Üretim Uygulamaları", "validity_period_months": 24},
    {"type_code": "HACCP", "type_name": "HACCP Gıda Güvenliği", "validity_period_months": 12}
]
```

#### B. Certificate (Sertifika) DocType

Sertifika ana kayıt DocType'ı.

- [ ] `Certificate` DocType oluştur
- [ ] `certificate_code` Data field ekle (Otomatik - CERT-XXXXX formatı)
- [ ] `certificate_type` Link field ekle (Certificate Type'a)
- [ ] `certificate_number` Data field ekle (Resmi sertifika numarası)
- [ ] `certificate_name` Data field ekle (Sertifika adı)
- [ ] `issuing_authority` Data field ekle (Veren kurum)
- [ ] `issue_date` Date field ekle (Veriliş tarihi)
- [ ] `expiry_date` Date field ekle (Son geçerlilik tarihi)
- [ ] `status` Select field ekle (Draft, Pending Verification, Active, Expired, Revoked, Rejected)
- [ ] `certificate_file` Attach field ekle (Sertifika dosyası - PDF/Image)
- [ ] `verification_status` Select field ekle (Unverified, Pending, Verified, Failed)
- [ ] `verified_by` Link field ekle (User'a - doğrulayan admin)
- [ ] `verified_date` Datetime field ekle (Doğrulama tarihi)
- [ ] `verification_notes` Text field ekle (Doğrulama notları)
- [ ] `owner_type` Select field ekle (Item, Company, User)
- [ ] `owner_reference` Dynamic Link field ekle (owner_type'a göre)
- [ ] `renewal_reminder_sent` Checkbox field ekle (Hatırlatma gönderildi mi)
- [ ] `items` Table field ekle (Certificate Item child table)
- [ ] `companies` Table field ekle (Certificate Company child table)
- [ ] `users` Table field ekle (Certificate User child table)

```python
# Certificate Controller örneği
class Certificate(Document):
    def before_insert(self):
        self.certificate_code = f"CERT-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_expiry_date()
        self.check_duplicate_certificate()

    def validate_expiry_date(self):
        if self.expiry_date and getdate(self.expiry_date) < getdate():
            frappe.throw(_("Son geçerlilik tarihi bugünden önce olamaz"))

    def on_update(self):
        if self.status == "Active":
            self.update_related_entities()

    def check_renewal_required(self):
        """Yenileme gerekip gerekmediğini kontrol et"""
        if not self.expiry_date:
            return False

        cert_type = frappe.get_doc("Certificate Type", self.certificate_type)
        alert_days = cert_type.renewal_alert_days or 30

        days_until_expiry = date_diff(self.expiry_date, today())
        return days_until_expiry <= alert_days and days_until_expiry > 0
```

#### C. Certificate Item (Sertifika-Ürün) Child Table

- [ ] `Certificate Item` Child Table oluştur
- [ ] `item` Link field ekle (Item'a)
- [ ] `item_name` Data field ekle (Read Only - fetch)
- [ ] `assigned_date` Date field ekle (Atama tarihi)
- [ ] `notes` Small Text field ekle (Notlar)

#### D. Certificate Company (Sertifika-Şirket) Child Table

- [ ] `Certificate Company` Child Table oluştur
- [ ] `company` Link field ekle (Company'ye)
- [ ] `company_name` Data field ekle (Read Only - fetch)
- [ ] `assigned_date` Date field ekle (Atama tarihi)
- [ ] `notes` Small Text field ekle (Notlar)

#### E. Certificate User (Sertifika-Kullanıcı) Child Table

- [ ] `Certificate User` Child Table oluştur
- [ ] `user` Link field ekle (User'a)
- [ ] `full_name` Data field ekle (Read Only - fetch)
- [ ] `assigned_date` Date field ekle (Atama tarihi)
- [ ] `notes` Small Text field ekle (Notlar)

---

#### F. KYC (Know Your Customer) DocType

Müşteri/satıcı kimlik doğrulama ana kaydı.

- [ ] `KYC` DocType oluştur
- [ ] `kyc_code` Data field ekle (Otomatik - KYC-XXXXX formatı)
- [ ] `party_type` Select field ekle (Seller, Buyer, User, Company)
- [ ] `party` Dynamic Link field ekle (party_type'a göre)
- [ ] `party_name` Data field ekle (Read Only - fetch)
- [ ] `kyc_type` Select field ekle (Individual, Business)
- [ ] `status` Select field ekle (Draft, Documents Submitted, Under Review, Approved, Rejected, Expired, Suspended)
- [ ] `submission_date` Datetime field ekle (Başvuru tarihi)
- [ ] `review_date` Datetime field ekle (İnceleme tarihi)
- [ ] `approval_date` Datetime field ekle (Onay tarihi)
- [ ] `expiry_date` Date field ekle (Geçerlilik bitiş tarihi)
- [ ] `reviewed_by` Link field ekle (User'a - inceleyen)
- [ ] `approved_by` Link field ekle (User'a - onaylayan)
- [ ] `rejection_reason` Text field ekle (Red gerekçesi)
- [ ] `risk_score` Float field ekle (0-100 arası risk skoru)
- [ ] `risk_level` Select field ekle (Low, Medium, High, Critical)
- [ ] `verification_method` Select field ekle (Manual, Automated, Third-Party)
- [ ] `documents` Table field ekle (KYC Document child table)
- [ ] `identity_verification` Link field ekle (Identity Verification'a)
- [ ] `notes` Text field ekle (Notlar)
- [ ] `resubmission_count` Int field ekle (Yeniden başvuru sayısı)
- [ ] `last_updated` Datetime field ekle (Son güncelleme)

```python
# KYC Status Workflow
"""
Draft → Documents Submitted → Under Review → Approved/Rejected
                                    ↓
                                Suspended
                                    ↓
                                Under Review (yeniden)
"""

class KYC(Document):
    def before_insert(self):
        self.kyc_code = f"KYC-{frappe.generate_hash(length=8).upper()}"
        self.submission_date = now()

    def validate(self):
        self.validate_documents()
        self.calculate_risk_score()

    def validate_documents(self):
        """Zorunlu belgelerin yüklenip yüklenmediğini kontrol et"""
        required_docs = self.get_required_documents()
        uploaded_docs = [d.document_type for d in self.documents]

        missing = set(required_docs) - set(uploaded_docs)
        if missing and self.status == "Documents Submitted":
            frappe.throw(_("Eksik belgeler: {0}").format(", ".join(missing)))

    def calculate_risk_score(self):
        """Risk skorunu hesapla"""
        score = 0
        factors = frappe.get_all("KYC Risk Factor", filters={"enabled": 1})

        for factor in factors:
            factor_doc = frappe.get_doc("KYC Risk Factor", factor.name)
            if self.check_risk_condition(factor_doc):
                score += factor_doc.weight

        self.risk_score = min(score, 100)
        self.risk_level = self.get_risk_level(self.risk_score)

    def get_risk_level(self, score):
        if score <= 25:
            return "Low"
        elif score <= 50:
            return "Medium"
        elif score <= 75:
            return "High"
        else:
            return "Critical"

    def on_update(self):
        if self.has_value_changed("status"):
            self.send_status_notification()
            if self.status == "Approved":
                self.update_party_verification_status()
```

#### G. KYC Document (KYC Belgesi) Child Table

- [ ] `KYC Document` Child Table oluştur
- [ ] `document_type` Select field ekle (ID Card, Passport, Tax Certificate, Company Registration, Address Proof, Bank Statement, Authorization Letter, Other)
- [ ] `document_name` Data field ekle (Belge adı)
- [ ] `document_number` Data field ekle (Belge numarası - opsiyonel)
- [ ] `issue_date` Date field ekle (Veriliş tarihi)
- [ ] `expiry_date` Date field ekle (Son geçerlilik tarihi)
- [ ] `file` Attach field ekle (Belge dosyası)
- [ ] `verification_status` Select field ekle (Pending, Verified, Rejected)
- [ ] `verification_notes` Small Text field ekle (Doğrulama notları)
- [ ] `verified_by` Link field ekle (User'a)
- [ ] `verified_date` Datetime field ekle (Doğrulama tarihi)

---

#### H. Identity Verification (Kimlik Doğrulama) DocType

VKN/TCKN ve diğer kimlik doğrulama işlemleri.

- [ ] `Identity Verification` DocType oluştur
- [ ] `verification_code` Data field ekle (Otomatik - IDV-XXXXX formatı)
- [ ] `party_type` Select field ekle (Seller, Buyer, User, Company)
- [ ] `party` Dynamic Link field ekle (party_type'a göre)
- [ ] `verification_type` Select field ekle (TCKN, VKN, MERSIS, Trade Registry)
- [ ] `identity_number` Data field ekle (Kimlik/vergi numarası)
- [ ] `full_name` Data field ekle (Tam ad/Ünvan)
- [ ] `birth_date` Date field ekle (Doğum tarihi - bireysel için)
- [ ] `registration_date` Date field ekle (Kuruluş tarihi - kurumsal için)
- [ ] `address` Text field ekle (Adres bilgisi)
- [ ] `status` Select field ekle (Pending, Verified, Failed, Expired)
- [ ] `verification_source` Select field ekle (Manual, GIB API, MERSIS API, E-Devlet)
- [ ] `verification_date` Datetime field ekle (Doğrulama tarihi)
- [ ] `verification_response` JSON field ekle (API yanıtı - ham veri)
- [ ] `error_message` Text field ekle (Hata mesajı)
- [ ] `retry_count` Int field ekle (Deneme sayısı)
- [ ] `last_retry_date` Datetime field ekle (Son deneme tarihi)
- [ ] `linked_kyc` Link field ekle (KYC'ye)

```python
class IdentityVerification(Document):
    def before_insert(self):
        self.verification_code = f"IDV-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_identity_number()

    def validate_identity_number(self):
        """Kimlik numarası format kontrolü"""
        if self.verification_type == "TCKN":
            if not self.is_valid_tckn(self.identity_number):
                frappe.throw(_("Geçersiz TC Kimlik Numarası"))
        elif self.verification_type == "VKN":
            if not self.is_valid_vkn(self.identity_number):
                frappe.throw(_("Geçersiz Vergi Kimlik Numarası"))

    @staticmethod
    def is_valid_tckn(tckn):
        """TCKN algoritma doğrulaması"""
        if not tckn or len(tckn) != 11 or not tckn.isdigit():
            return False
        if tckn[0] == '0':
            return False

        digits = [int(d) for d in tckn]

        # 10. hane kontrolü
        odd_sum = sum(digits[0:9:2])
        even_sum = sum(digits[1:8:2])
        tenth = (odd_sum * 7 - even_sum) % 10
        if tenth != digits[9]:
            return False

        # 11. hane kontrolü
        eleventh = sum(digits[0:10]) % 10
        if eleventh != digits[10]:
            return False

        return True

    @staticmethod
    def is_valid_vkn(vkn):
        """VKN algoritma doğrulaması"""
        if not vkn or len(vkn) != 10 or not vkn.isdigit():
            return False

        digits = [int(d) for d in vkn]
        total = 0

        for i in range(9):
            tmp = (digits[i] + (9 - i)) % 10
            total += (tmp * (2 ** (9 - i))) % 9
            if tmp != 0 and (tmp * (2 ** (9 - i))) % 9 == 0:
                total += 9

        return (10 - (total % 10)) % 10 == digits[9]

    def verify_via_api(self):
        """Harici API ile doğrulama"""
        if self.verification_type == "VKN":
            return self.verify_vkn_gib()
        elif self.verification_type == "MERSIS":
            return self.verify_mersis()
        return False

    def verify_vkn_gib(self):
        """GİB API ile VKN doğrulama"""
        try:
            # GİB SOAP servisi entegrasyonu
            response = self.call_gib_service()
            self.verification_response = json.dumps(response)

            if response.get("verified"):
                self.status = "Verified"
                self.full_name = response.get("unvan")
                return True
            else:
                self.status = "Failed"
                self.error_message = response.get("error", "Doğrulama başarısız")
                return False
        except Exception as e:
            self.status = "Failed"
            self.error_message = str(e)
            self.retry_count = (self.retry_count or 0) + 1
            return False
```

---

#### I. Contract (Sözleşme) DocType

Platform sözleşmeleri yönetimi.

- [ ] `Contract` DocType oluştur
- [ ] `contract_code` Data field ekle (Otomatik - CTR-XXXXX formatı)
- [ ] `contract_name` Data field ekle (Sözleşme adı)
- [ ] `contract_type` Select field ekle (Platform Agreement, Seller Agreement, Commission Agreement, Privacy Policy, Terms of Service, SLA, NDA, Custom)
- [ ] `version` Data field ekle (Versiyon numarası - 1.0, 2.0, vb.)
- [ ] `status` Select field ekle (Draft, Active, Superseded, Expired, Archived)
- [ ] `effective_date` Date field ekle (Yürürlük tarihi)
- [ ] `expiry_date` Date field ekle (Bitiş tarihi - opsiyonel)
- [ ] `content` Text Editor field ekle (Sözleşme içeriği - HTML)
- [ ] `content_plain` Long Text field ekle (Düz metin versiyonu)
- [ ] `summary` Text field ekle (Özet)
- [ ] `language` Select field ekle (tr, en)
- [ ] `applies_to` MultiSelect field ekle (Seller, Buyer, All Users)
- [ ] `category_restrictions` Table MultiSelect field ekle (Kategori kısıtlamaları)
- [ ] `requires_signature` Checkbox field ekle (İmza gerekli mi)
- [ ] `signature_type` Select field ekle (Click-wrap, E-signature, Physical)
- [ ] `previous_version` Link field ekle (Contract'a - önceki versiyon)
- [ ] `contract_file` Attach field ekle (PDF versiyonu)
- [ ] `rules` Table field ekle (Contract Rule child table)
- [ ] `created_by` Link field ekle (User'a)
- [ ] `approved_by` Link field ekle (User'a - onaylayan)
- [ ] `approval_date` Datetime field ekle (Onay tarihi)

```python
class Contract(Document):
    def before_insert(self):
        self.contract_code = f"CTR-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_version()
        self.generate_plain_text()

    def validate_version(self):
        """Aynı tip için versiyon kontrolü"""
        if self.status == "Active":
            existing = frappe.db.exists("Contract", {
                "contract_type": self.contract_type,
                "status": "Active",
                "name": ("!=", self.name)
            })
            if existing:
                frappe.throw(_("Bu tip için zaten aktif bir sözleşme var. Önce mevcut sözleşmeyi arşivleyin."))

    def generate_plain_text(self):
        """HTML içerikten düz metin oluştur"""
        from frappe.utils import strip_html
        if self.content:
            self.content_plain = strip_html(self.content)

    def on_update(self):
        if self.status == "Active" and self.has_value_changed("status"):
            self.supersede_previous_versions()

    def supersede_previous_versions(self):
        """Önceki versiyonları geçersiz kıl"""
        frappe.db.sql("""
            UPDATE `tabContract`
            SET status = 'Superseded'
            WHERE contract_type = %s
            AND status = 'Active'
            AND name != %s
        """, (self.contract_type, self.name))
```

#### J. Contract Rule (Sözleşme Kuralı) Child Table

- [ ] `Contract Rule` Child Table oluştur
- [ ] `rule_code` Data field ekle (Kural kodu)
- [ ] `rule_name` Data field ekle (Kural adı)
- [ ] `rule_type` Select field ekle (Requirement, Restriction, Permission, Obligation)
- [ ] `description` Text field ekle (Açıklama)
- [ ] `applies_when` Text field ekle (Koşul açıklaması)
- [ ] `consequence` Text field ekle (İhlal sonucu)
- [ ] `severity` Select field ekle (Info, Warning, Critical)
- [ ] `is_mandatory` Checkbox field ekle (Zorunlu mu)
- [ ] `sort_order` Int field ekle (Sıralama)

---

#### K. User Consent (Kullanıcı Onayı) DocType

KVKK uyumlu onay kayıtları.

- [ ] `User Consent` DocType oluştur
- [ ] `consent_code` Data field ekle (Otomatik - CNS-XXXXX formatı)
- [ ] `user` Link field ekle (User'a)
- [ ] `consent_category` Link field ekle (Consent Category'ye)
- [ ] `consent_given` Checkbox field ekle (Onay verildi mi)
- [ ] `consent_date` Datetime field ekle (Onay tarihi)
- [ ] `consent_method` Select field ekle (Web Form, Mobile App, Email, Physical, API)
- [ ] `consent_text` Text field ekle (Onaylanan metin - kayıt anında kopyala)
- [ ] `consent_version` Data field ekle (Onay metni versiyonu)
- [ ] `ip_address` Data field ekle (IP adresi)
- [ ] `user_agent` Data field ekle (Tarayıcı bilgisi)
- [ ] `device_info` JSON field ekle (Cihaz bilgileri)
- [ ] `withdrawal_date` Datetime field ekle (Geri çekme tarihi)
- [ ] `withdrawal_reason` Text field ekle (Geri çekme gerekçesi)
- [ ] `is_active` Checkbox field ekle (Aktif mi - computed)
- [ ] `related_contract` Link field ekle (Contract'a - ilgili sözleşme)
- [ ] `audit_trail` JSON field ekle (Değişiklik geçmişi)

```python
class UserConsent(Document):
    def before_insert(self):
        self.consent_code = f"CNS-{frappe.generate_hash(length=8).upper()}"
        self.capture_consent_context()

    def capture_consent_context(self):
        """Onay anındaki bağlam bilgilerini kaydet"""
        self.ip_address = frappe.local.request_ip
        self.user_agent = frappe.request.headers.get("User-Agent", "")[:500]
        self.consent_date = now()

        # Onay metninin o anki versiyonunu kaydet
        category = frappe.get_doc("Consent Category", self.consent_category)
        self.consent_text = category.consent_text
        self.consent_version = category.version

    def validate(self):
        self.is_active = self.consent_given and not self.withdrawal_date

    def withdraw_consent(self, reason=None):
        """Onayı geri çek"""
        self.withdrawal_date = now()
        self.withdrawal_reason = reason
        self.is_active = 0
        self.save()

        # Audit trail güncelle
        self.add_audit_entry("withdrawal", reason)

    def add_audit_entry(self, action, details=None):
        """Audit trail'e kayıt ekle"""
        trail = json.loads(self.audit_trail or "[]")
        trail.append({
            "action": action,
            "date": now(),
            "user": frappe.session.user,
            "details": details
        })
        self.audit_trail = json.dumps(trail)
```

#### L. Consent Category (Onay Kategorisi) DocType

- [ ] `Consent Category` DocType oluştur
- [ ] `category_code` Data field ekle (Benzersiz kod)
- [ ] `category_name` Data field ekle (Kategori adı)
- [ ] `category_name_en` Data field ekle (İngilizce ad)
- [ ] `consent_type` Select field ekle (Marketing, Analytics, Personalization, Third Party Sharing, Data Processing, Communication, Legal)
- [ ] `consent_text` Text Editor field ekle (Onay metni - HTML)
- [ ] `consent_text_short` Data field ekle (Kısa açıklama - checkbox yanı için)
- [ ] `version` Data field ekle (Versiyon numarası)
- [ ] `is_mandatory` Checkbox field ekle (Zorunlu onay mı)
- [ ] `is_default` Checkbox field ekle (Varsayılan açık mı)
- [ ] `applies_to` MultiSelect field ekle (Seller, Buyer, All Users)
- [ ] `legal_basis` Select field ekle (Consent, Contract, Legal Obligation, Legitimate Interest)
- [ ] `data_categories` MultiSelect field ekle (Personal, Contact, Financial, Behavioral, Location)
- [ ] `retention_period_days` Int field ekle (Saklama süresi - gün)
- [ ] `related_contract` Link field ekle (Contract'a)
- [ ] `enabled` Checkbox field ekle (Aktif/Pasif)
- [ ] `sort_order` Int field ekle (Gösterim sırası)

```python
# Consent Category fixtures örneği
consent_categories = [
    {
        "category_code": "MARKETING_EMAIL",
        "category_name": "E-posta Pazarlama",
        "consent_type": "Marketing",
        "consent_text_short": "Kampanya ve fırsatlardan e-posta ile haberdar olmak istiyorum",
        "is_mandatory": False,
        "legal_basis": "Consent"
    },
    {
        "category_code": "MARKETING_SMS",
        "category_name": "SMS Pazarlama",
        "consent_type": "Marketing",
        "consent_text_short": "Kampanya bildirimlerini SMS olarak almak istiyorum",
        "is_mandatory": False,
        "legal_basis": "Consent"
    },
    {
        "category_code": "DATA_PROCESSING",
        "category_name": "Kişisel Veri İşleme",
        "consent_type": "Data Processing",
        "consent_text_short": "KVKK kapsamında kişisel verilerimin işlenmesini kabul ediyorum",
        "is_mandatory": True,
        "legal_basis": "Consent"
    },
    {
        "category_code": "THIRD_PARTY",
        "category_name": "Üçüncü Taraf Paylaşım",
        "consent_type": "Third Party Sharing",
        "consent_text_short": "Verilerimin iş ortaklarıyla paylaşılmasını kabul ediyorum",
        "is_mandatory": False,
        "legal_basis": "Consent"
    },
    {
        "category_code": "ANALYTICS",
        "category_name": "Analitik Çerezler",
        "consent_type": "Analytics",
        "consent_text_short": "Davranışsal analiz için çerez kullanımını kabul ediyorum",
        "is_mandatory": False,
        "legal_basis": "Consent"
    }
]
```

---

#### M. KYC Risk Factor (KYC Risk Faktörü) DocType

Risk skorlama için kullanılan faktörler.

- [ ] `KYC Risk Factor` DocType oluştur
- [ ] `factor_code` Data field ekle (Benzersiz faktör kodu)
- [ ] `factor_name` Data field ekle (Faktör adı)
- [ ] `factor_name_en` Data field ekle (İngilizce ad)
- [ ] `description` Text field ekle (Açıklama)
- [ ] `factor_type` Select field ekle (Document, Behavioral, Financial, Geographic, Historical, Identity)
- [ ] `condition_type` Select field ekle (Field Value, Expression, Function)
- [ ] `condition_field` Data field ekle (Kontrol edilecek alan)
- [ ] `condition_operator` Select field ekle (equals, not_equals, greater_than, less_than, contains, in_list, is_empty, is_not_empty)
- [ ] `condition_value` Data field ekle (Karşılaştırma değeri)
- [ ] `condition_expression` Code field ekle (Python ifadesi - condition_type=Expression için)
- [ ] `weight` Float field ekle (Risk ağırlığı - 0-100)
- [ ] `applies_to` MultiSelect field ekle (Individual, Business)
- [ ] `category` Select field ekle (High Risk Country, PEP, Document Mismatch, Suspicious Activity, New Account, High Value, Multiple Rejections)
- [ ] `enabled` Checkbox field ekle (Aktif/Pasif)
- [ ] `sort_order` Int field ekle (Değerlendirme sırası)

```python
# Risk Factor fixtures örneği
risk_factors = [
    {
        "factor_code": "NEW_ACCOUNT",
        "factor_name": "Yeni Hesap",
        "factor_type": "Historical",
        "condition_type": "Expression",
        "condition_expression": "date_diff(today(), doc.creation) < 30",
        "weight": 15,
        "category": "New Account"
    },
    {
        "factor_code": "HIGH_VALUE_TX",
        "factor_name": "Yüksek Değerli İşlem",
        "factor_type": "Financial",
        "condition_type": "Field Value",
        "condition_field": "total_transaction_value",
        "condition_operator": "greater_than",
        "condition_value": "100000",
        "weight": 20,
        "category": "High Value"
    },
    {
        "factor_code": "MULTIPLE_REJECTIONS",
        "factor_name": "Çoklu Red",
        "factor_type": "Historical",
        "condition_type": "Field Value",
        "condition_field": "resubmission_count",
        "condition_operator": "greater_than",
        "condition_value": "2",
        "weight": 25,
        "category": "Multiple Rejections"
    },
    {
        "factor_code": "DOCUMENT_MISMATCH",
        "factor_name": "Belge Uyuşmazlığı",
        "factor_type": "Document",
        "condition_type": "Function",
        "weight": 30,
        "category": "Document Mismatch"
    },
    {
        "factor_code": "PEP_MATCH",
        "factor_name": "PEP Eşleşmesi",
        "factor_type": "Identity",
        "condition_type": "Function",
        "weight": 40,
        "category": "PEP"
    }
]
```

#### N. Risk Score Log (Risk Skoru Logu) DocType

Risk skoru hesaplama geçmişi.

- [ ] `Risk Score Log` DocType oluştur
- [ ] `log_code` Data field ekle (Otomatik - RSL-XXXXX formatı)
- [ ] `reference_doctype` Link field ekle (DocType'a)
- [ ] `reference_name` Dynamic Link field ekle (İlgili kayıt)
- [ ] `party_type` Select field ekle (Seller, Buyer, User, Company)
- [ ] `party` Dynamic Link field ekle (party_type'a göre)
- [ ] `calculation_date` Datetime field ekle (Hesaplama tarihi)
- [ ] `previous_score` Float field ekle (Önceki skor)
- [ ] `new_score` Float field ekle (Yeni skor)
- [ ] `score_change` Float field ekle (Değişim miktarı)
- [ ] `previous_level` Select field ekle (Low, Medium, High, Critical)
- [ ] `new_level` Select field ekle (Low, Medium, High, Critical)
- [ ] `triggered_factors` JSON field ekle (Tetiklenen faktörler listesi)
- [ ] `calculation_details` JSON field ekle (Hesaplama detayları)
- [ ] `triggered_by` Select field ekle (Manual, Scheduled, Event, API)
- [ ] `action_taken` Select field ekle (None, Flagged, Suspended, Escalated)
- [ ] `notes` Text field ekle (Notlar)

---

### 2. Risk Skorlama Algoritması

Risk skoru hesaplama için kullanılan algoritma:

```python
# tr_tradehub/compliance/risk_scoring.py
import frappe
from frappe import _
from frappe.utils import cint, flt, getdate, today, date_diff, now
import json

class RiskScoringEngine:
    """
    KYC/İşlem risk skorlama motoru.

    Risk skoru 0-100 arasında hesaplanır:
    - 0-25: Düşük Risk (Low)
    - 26-50: Orta Risk (Medium)
    - 51-75: Yüksek Risk (High)
    - 76-100: Kritik Risk (Critical)
    """

    def __init__(self, party_type, party_name):
        self.party_type = party_type
        self.party_name = party_name
        self.party_doc = frappe.get_doc(party_type, party_name)
        self.factors = []
        self.triggered_factors = []
        self.calculation_details = {}

    def calculate_score(self):
        """
        Ana risk skoru hesaplama fonksiyonu.
        Returns: (score: float, level: str, factors: list)
        """
        # Aktif risk faktörlerini al
        self.factors = frappe.get_all(
            "KYC Risk Factor",
            filters={"enabled": 1},
            fields=["*"],
            order_by="sort_order"
        )

        total_score = 0

        for factor in self.factors:
            is_triggered, details = self.evaluate_factor(factor)

            if is_triggered:
                self.triggered_factors.append({
                    "factor_code": factor.factor_code,
                    "factor_name": factor.factor_name,
                    "weight": factor.weight,
                    "details": details
                })
                total_score += flt(factor.weight)

        # Skoru 100 ile sınırla
        final_score = min(total_score, 100)
        risk_level = self.get_risk_level(final_score)

        self.calculation_details = {
            "total_factors_evaluated": len(self.factors),
            "factors_triggered": len(self.triggered_factors),
            "raw_score": total_score,
            "final_score": final_score,
            "risk_level": risk_level
        }

        return final_score, risk_level, self.triggered_factors

    def evaluate_factor(self, factor):
        """
        Tek bir risk faktörünü değerlendir.
        Returns: (is_triggered: bool, details: dict)
        """
        try:
            if factor.condition_type == "Field Value":
                return self.evaluate_field_condition(factor)
            elif factor.condition_type == "Expression":
                return self.evaluate_expression(factor)
            elif factor.condition_type == "Function":
                return self.evaluate_function(factor)
        except Exception as e:
            frappe.log_error(
                f"Risk factor evaluation error: {factor.factor_code}\n{str(e)}",
                "Risk Scoring Error"
            )
            return False, {"error": str(e)}

        return False, {}

    def evaluate_field_condition(self, factor):
        """Alan değeri bazlı koşul kontrolü"""
        field_value = self.get_field_value(factor.condition_field)
        condition_value = factor.condition_value
        operator = factor.condition_operator

        result = False

        if operator == "equals":
            result = str(field_value) == str(condition_value)
        elif operator == "not_equals":
            result = str(field_value) != str(condition_value)
        elif operator == "greater_than":
            result = flt(field_value) > flt(condition_value)
        elif operator == "less_than":
            result = flt(field_value) < flt(condition_value)
        elif operator == "contains":
            result = str(condition_value).lower() in str(field_value).lower()
        elif operator == "in_list":
            values = [v.strip() for v in condition_value.split(",")]
            result = str(field_value) in values
        elif operator == "is_empty":
            result = not field_value
        elif operator == "is_not_empty":
            result = bool(field_value)

        return result, {
            "field": factor.condition_field,
            "operator": operator,
            "expected": condition_value,
            "actual": field_value
        }

    def evaluate_expression(self, factor):
        """Python ifadesi bazlı değerlendirme"""
        # Güvenli eval için sınırlı context
        context = {
            "doc": self.party_doc,
            "today": today,
            "getdate": getdate,
            "date_diff": date_diff,
            "flt": flt,
            "cint": cint,
            "frappe": frappe
        }

        try:
            result = frappe.safe_eval(factor.condition_expression, context)
            return bool(result), {"expression": factor.condition_expression, "result": result}
        except Exception as e:
            return False, {"expression": factor.condition_expression, "error": str(e)}

    def evaluate_function(self, factor):
        """Özel fonksiyon bazlı değerlendirme"""
        func_map = {
            "DOCUMENT_MISMATCH": self.check_document_mismatch,
            "PEP_MATCH": self.check_pep_match,
            "SUSPICIOUS_ACTIVITY": self.check_suspicious_activity,
            "HIGH_RISK_COUNTRY": self.check_high_risk_country
        }

        func = func_map.get(factor.factor_code)
        if func:
            return func()
        return False, {"error": "Function not implemented"}

    def check_document_mismatch(self):
        """Belge bilgileri uyuşmazlık kontrolü"""
        # KYC belgelerindeki isim/adres uyuşmazlığı kontrolü
        kyc = frappe.get_all("KYC", filters={
            "party_type": self.party_type,
            "party": self.party_name,
            "status": ["in", ["Approved", "Under Review"]]
        }, limit=1)

        if not kyc:
            return False, {"reason": "No KYC found"}

        kyc_doc = frappe.get_doc("KYC", kyc[0].name)
        mismatches = []

        # İsim kontrolü
        if hasattr(self.party_doc, 'company_name'):
            kyc_name = kyc_doc.party_name
            party_name = self.party_doc.company_name
            if kyc_name and party_name and kyc_name.lower() != party_name.lower():
                mismatches.append("company_name")

        return len(mismatches) > 0, {"mismatches": mismatches}

    def check_pep_match(self):
        """PEP (Siyasi Açıdan Etkin Kişi) kontrolü"""
        # Bu normalde harici API ile kontrol edilir
        # Placeholder implementasyon
        return False, {"checked": True, "match": False}

    def check_suspicious_activity(self):
        """Şüpheli aktivite kontrolü"""
        # Son 30 günde anormal işlem sayısı
        suspicious_count = frappe.db.count("Risk Score Log", {
            "party_type": self.party_type,
            "party": self.party_name,
            "new_level": ["in", ["High", "Critical"]],
            "calculation_date": [">=", frappe.utils.add_days(today(), -30)]
        })

        return suspicious_count >= 3, {"suspicious_events": suspicious_count}

    def check_high_risk_country(self):
        """Yüksek riskli ülke kontrolü"""
        high_risk_countries = ["AF", "IR", "KP", "SY", "YE"]  # FATF listesi

        country = getattr(self.party_doc, 'country', None)
        if country and country in high_risk_countries:
            return True, {"country": country, "in_high_risk_list": True}

        return False, {"country": country, "in_high_risk_list": False}

    def get_field_value(self, field_path):
        """Nested field değerini al (örn: 'address.country')"""
        parts = field_path.split(".")
        value = self.party_doc

        for part in parts:
            if hasattr(value, part):
                value = getattr(value, part)
            elif isinstance(value, dict):
                value = value.get(part)
            else:
                return None

        return value

    @staticmethod
    def get_risk_level(score):
        """Skor bazlı risk seviyesi belirleme"""
        if score <= 25:
            return "Low"
        elif score <= 50:
            return "Medium"
        elif score <= 75:
            return "High"
        else:
            return "Critical"

    def log_calculation(self, previous_score=0, previous_level="Low"):
        """Risk skoru hesaplamasını logla"""
        score, level, factors = self.calculate_score()

        log = frappe.get_doc({
            "doctype": "Risk Score Log",
            "reference_doctype": self.party_type,
            "reference_name": self.party_name,
            "party_type": self.party_type,
            "party": self.party_name,
            "calculation_date": now(),
            "previous_score": previous_score,
            "new_score": score,
            "score_change": score - previous_score,
            "previous_level": previous_level,
            "new_level": level,
            "triggered_factors": json.dumps(factors),
            "calculation_details": json.dumps(self.calculation_details),
            "triggered_by": "Manual"
        })
        log.insert(ignore_permissions=True)

        return log


# API endpoint
@frappe.whitelist()
def calculate_risk_score(party_type, party_name):
    """
    Risk skoru hesapla API.

    Args:
        party_type: Seller, Buyer, User, Company
        party_name: İlgili kayıt adı

    Returns:
        dict: {score, level, factors, log_name}
    """
    engine = RiskScoringEngine(party_type, party_name)
    score, level, factors = engine.calculate_score()

    # Önceki skoru al
    previous = frappe.db.get_value("Risk Score Log",
        filters={"party_type": party_type, "party": party_name},
        fieldname=["new_score", "new_level"],
        order_by="calculation_date desc"
    )

    previous_score = previous[0] if previous else 0
    previous_level = previous[1] if previous else "Low"

    log = engine.log_calculation(previous_score, previous_level)

    return {
        "score": score,
        "level": level,
        "factors": factors,
        "log_name": log.name,
        "score_change": score - previous_score
    }
```

---

### 3. KYC Workflow Diyagramı

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           KYC DOĞRULAMA İŞ AKIŞI                                 │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  1. BAŞVURU                                                                     │
│     ┌──────────────┐                                                           │
│     │   Kullanıcı  │ ──► Satıcı/Alıcı başvurusu ──► Status: Draft              │
│     └──────────────┘                                                           │
│            │                                                                    │
│            ▼                                                                    │
│  2. BELGE YÜKLEME                                                              │
│     ┌──────────────┐                                                           │
│     │   Kullanıcı  │ ──► Kimlik + VKN + Ticaret Sicil ──► Status: Submitted    │
│     └──────────────┘                                                           │
│            │                                                                    │
│            ▼                                                                    │
│  3. OTOMATİK DOĞRULAMA                                                         │
│     ┌──────────────┐     ┌────────────────────────────────────────────┐        │
│     │    Sistem    │ ──► │ • TCKN/VKN algoritma kontrolü              │        │
│     └──────────────┘     │ • GİB API sorgusu                           │        │
│            │             │ • MERSIS sorgusu                            │        │
│            │             │ • Risk skoru hesaplama                      │        │
│            │             └────────────────────────────────────────────┘        │
│            │                                                                    │
│            ├──────────────────┬──────────────────┐                             │
│            ▼                  ▼                  ▼                              │
│     ┌──────────────┐   ┌──────────────┐   ┌──────────────┐                     │
│     │  Otomatik    │   │   Manuel     │   │  Otomatik    │                     │
│     │   Onay       │   │  İnceleme    │   │    Red       │                     │
│     │(Risk < 25)   │   │(25 ≤ Risk ≤ 75)│ │(Risk > 75)   │                     │
│     └──────────────┘   └──────────────┘   └──────────────┘                     │
│            │                  │                  │                              │
│            │                  ▼                  │                              │
│            │   4. MANUEL İNCELEME                │                              │
│            │      ┌──────────────┐               │                              │
│            │      │    Admin     │               │                              │
│            │      └──────────────┘               │                              │
│            │             │                       │                              │
│            │      ┌──────┴──────┐                │                              │
│            │      ▼             ▼                │                              │
│            │   Onay          Red                 │                              │
│            │      │             │                │                              │
│            ▼      ▼             ▼                ▼                              │
│  5. SONUÇ                                                                       │
│     ┌─────────────────────────────────────────────────────────────────┐        │
│     │  APPROVED           │  REJECTED              │  SUSPENDED        │        │
│     │  ─────────          │  ─────────             │  ──────────       │        │
│     │  • Hesap aktif      │  • Red gerekçesi       │  • İnceleme       │        │
│     │  • E-posta bildirimi│  • Yeniden başvuru     │  • Belge talebi   │        │
│     │  • Rozetler atanır  │  • 3 deneme limiti     │  • Süre limiti    │        │
│     └─────────────────────────────────────────────────────────────────┘        │
│                                                                                 │
│  6. PERİYODİK KONTROL                                                          │
│     ┌──────────────┐                                                           │
│     │   Scheduler  │ ──► Risk skoru yeniden hesaplama (her 30 günde)           │
│     └──────────────┘     Belge geçerlilik kontrolü (günlük)                    │
│                          Status değişikliği bildirimi                          │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

### 4. Sözleşme Tetikleme Mantığı

```python
# tr_tradehub/compliance/contract_triggers.py
import frappe
from frappe import _
from frappe.utils import now, getdate, today

class ContractTriggerEngine:
    """
    Sözleşme tetikleme ve kontrol motoru.

    Kullanım alanları:
    - Yeni satıcı kayıt sözleşmesi
    - Komisyon anlaşması güncelleme
    - KVKK onay yenileme
    - SLA ihlal bildirimi
    """

    @staticmethod
    def check_required_contracts(party_type, party_name):
        """
        Taraf için gerekli sözleşmeleri kontrol et.
        Returns: list of missing contracts
        """
        required_contracts = []

        if party_type == "Seller":
            required_contracts = [
                "Platform Agreement",
                "Seller Agreement",
                "Commission Agreement"
            ]
        elif party_type == "Buyer":
            required_contracts = [
                "Platform Agreement",
                "Terms of Service"
            ]

        # Onaylanmış sözleşmeleri al
        accepted = frappe.get_all("User Consent", filters={
            "user": frappe.db.get_value(party_type, party_name, "user"),
            "is_active": 1,
            "related_contract": ["is", "set"]
        }, pluck="related_contract")

        # Aktif sözleşmelerin tiplerini al
        accepted_types = []
        for contract_name in accepted:
            contract_type = frappe.db.get_value("Contract", contract_name, "contract_type")
            if contract_type:
                accepted_types.append(contract_type)

        missing = [c for c in required_contracts if c not in accepted_types]
        return missing

    @staticmethod
    def check_contract_updates(user):
        """
        Kullanıcı için güncellenen sözleşmeleri kontrol et.
        Returns: list of contracts requiring re-acceptance
        """
        updates_required = []

        # Kullanıcının onayladığı sözleşmeleri al
        consents = frappe.get_all("User Consent", filters={
            "user": user,
            "is_active": 1,
            "related_contract": ["is", "set"]
        }, fields=["name", "related_contract", "consent_version"])

        for consent in consents:
            # Sözleşmenin güncel versiyonunu kontrol et
            current_version = frappe.db.get_value("Contract",
                consent.related_contract, "version")

            if current_version and current_version != consent.consent_version:
                updates_required.append({
                    "contract": consent.related_contract,
                    "old_version": consent.consent_version,
                    "new_version": current_version,
                    "consent_id": consent.name
                })

        return updates_required

    @staticmethod
    def trigger_contract_acceptance(user, contract_name):
        """
        Sözleşme kabul sürecini başlat.
        """
        contract = frappe.get_doc("Contract", contract_name)

        # Onay kategorisi oluştur veya güncelle
        category_name = f"contract_{contract.contract_type.lower().replace(' ', '_')}"

        if not frappe.db.exists("Consent Category", {"category_code": category_name}):
            category = frappe.get_doc({
                "doctype": "Consent Category",
                "category_code": category_name,
                "category_name": contract.contract_name,
                "consent_type": "Legal",
                "consent_text": contract.content,
                "version": contract.version,
                "is_mandatory": True,
                "legal_basis": "Contract",
                "related_contract": contract.name
            })
            category.insert(ignore_permissions=True)

        # Bildirim gönder
        frappe.sendmail(
            recipients=[user],
            subject=_("Sözleşme Onayı Gerekli: {0}").format(contract.contract_name),
            template="contract_acceptance_required",
            args={
                "contract_name": contract.contract_name,
                "contract_summary": contract.summary,
                "acceptance_url": f"/contracts/accept/{contract.name}"
            }
        )

        return True

    @staticmethod
    def on_seller_activation(seller_name):
        """
        Satıcı aktivasyonunda sözleşme kontrolü.
        Hook: Seller.on_update
        """
        seller = frappe.get_doc("Seller", seller_name)

        if seller.status == "Active":
            missing = ContractTriggerEngine.check_required_contracts("Seller", seller_name)

            if missing:
                # Satıcıyı pending durumuna al
                frappe.db.set_value("Seller", seller_name, "status", "Pending Contracts")

                # Her eksik sözleşme için onay isteği gönder
                for contract_type in missing:
                    active_contract = frappe.db.get_value("Contract", {
                        "contract_type": contract_type,
                        "status": "Active"
                    }, "name")

                    if active_contract:
                        ContractTriggerEngine.trigger_contract_acceptance(
                            seller.user, active_contract
                        )

                frappe.msgprint(
                    _("Aktivasyon için {0} sözleşmenin onaylanması gerekiyor").format(len(missing)),
                    alert=True
                )
                return False

        return True


# Hooks entegrasyonu
def on_seller_update(doc, method):
    """Seller DocType güncelleme hook'u"""
    if doc.has_value_changed("status") and doc.status == "Active":
        ContractTriggerEngine.on_seller_activation(doc.name)


def daily_contract_check():
    """
    Günlük sözleşme kontrol job'ı.
    Scheduled Job: daily_contract_check
    """
    # Süresi dolan sözleşmeleri kontrol et
    expiring_contracts = frappe.get_all("Contract", filters={
        "status": "Active",
        "expiry_date": ["between", [today(), frappe.utils.add_days(today(), 30)]]
    }, fields=["name", "contract_name", "expiry_date"])

    for contract in expiring_contracts:
        # Admin'lere bildirim gönder
        frappe.sendmail(
            recipients=frappe.get_all("User", filters={"role": "Compliance Manager"}, pluck="email"),
            subject=_("Sözleşme Süresi Dolmak Üzere: {0}").format(contract.contract_name),
            message=_("{0} sözleşmesinin süresi {1} tarihinde dolacak.").format(
                contract.contract_name, contract.expiry_date
            )
        )

    # Güncellenen sözleşmeler için onay bekleyen kullanıcıları kontrol et
    active_users = frappe.get_all("User", filters={"enabled": 1}, pluck="name")

    for user in active_users:
        updates = ContractTriggerEngine.check_contract_updates(user)
        if updates:
            frappe.sendmail(
                recipients=[user],
                subject=_("Sözleşme Güncellemeleri Onayınızı Bekliyor"),
                template="contract_updates_pending",
                args={"updates": updates}
            )
```

---

### 5. Scheduled Jobs (Zamanlanmış Görevler)

```python
# tr_tradehub/hooks.py (excerpt)

scheduler_events = {
    "daily": [
        # Sertifika yenileme hatırlatmaları
        "tr_tradehub.compliance.certificates.send_renewal_reminders",

        # Süresi dolan sertifikaları kontrol et ve durumunu güncelle
        "tr_tradehub.compliance.certificates.check_expired_certificates",

        # KYC belge geçerlilik kontrolü
        "tr_tradehub.compliance.kyc.check_document_expiry",

        # Sözleşme süre dolumu kontrolü
        "tr_tradehub.compliance.contracts.daily_contract_check"
    ],
    "weekly": [
        # Risk skoru yeniden hesaplama (aktif satıcılar için)
        "tr_tradehub.compliance.risk_scoring.recalculate_active_seller_risks",

        # Uyumluluk özet raporu
        "tr_tradehub.compliance.reports.generate_weekly_compliance_report"
    ],
    "monthly": [
        # KYC durumu özet raporu
        "tr_tradehub.compliance.kyc.generate_kyc_status_report",

        # Onay istatistikleri raporu
        "tr_tradehub.compliance.consent.generate_consent_statistics"
    ],
    "cron": {
        # Her 4 saatte bir - yüksek riskli hesapları kontrol et
        "0 */4 * * *": [
            "tr_tradehub.compliance.risk_scoring.check_high_risk_accounts"
        ],

        # Her gece 02:00 - otomatik KYC doğrulama kuyruğu
        "0 2 * * *": [
            "tr_tradehub.compliance.kyc.process_pending_verifications"
        ]
    }
}


# Scheduled job implementations
# tr_tradehub/compliance/certificates.py

def send_renewal_reminders():
    """
    Yenileme hatırlatması gönderilmesi gereken sertifikaları bul ve bildirim gönder.
    """
    from frappe.utils import today, add_days

    certificates = frappe.db.sql("""
        SELECT c.name, c.certificate_name, c.expiry_date, c.owner_type, c.owner_reference,
               ct.renewal_alert_days
        FROM `tabCertificate` c
        JOIN `tabCertificate Type` ct ON c.certificate_type = ct.name
        WHERE c.status = 'Active'
        AND c.renewal_reminder_sent = 0
        AND ct.requires_renewal_alert = 1
        AND c.expiry_date IS NOT NULL
        AND c.expiry_date <= %(alert_date)s
        AND c.expiry_date > %(today)s
    """, {
        "alert_date": add_days(today(), 30),
        "today": today()
    }, as_dict=True)

    for cert in certificates:
        # Sertifika sahibine bildirim gönder
        send_certificate_renewal_notification(cert)

        # Hatırlatma gönderildi olarak işaretle
        frappe.db.set_value("Certificate", cert.name, "renewal_reminder_sent", 1)

    frappe.db.commit()

    return f"Sent {len(certificates)} renewal reminders"


def check_expired_certificates():
    """
    Süresi dolan sertifikaları Expired durumuna geçir.
    """
    from frappe.utils import today

    expired_count = frappe.db.sql("""
        UPDATE `tabCertificate`
        SET status = 'Expired'
        WHERE status = 'Active'
        AND expiry_date < %(today)s
    """, {"today": today()})

    frappe.db.commit()

    return f"Expired {expired_count} certificates"


# tr_tradehub/compliance/risk_scoring.py

def recalculate_active_seller_risks():
    """
    Tüm aktif satıcıların risk skorunu yeniden hesapla.
    """
    from tr_tradehub.compliance.risk_scoring import RiskScoringEngine

    active_sellers = frappe.get_all("Seller", filters={"status": "Active"}, pluck="name")

    updated_count = 0
    high_risk_count = 0

    for seller_name in active_sellers:
        try:
            engine = RiskScoringEngine("Seller", seller_name)

            # Önceki skoru al
            previous = frappe.db.get_value("KYC",
                {"party_type": "Seller", "party": seller_name},
                ["risk_score", "risk_level"]
            )

            previous_score = previous[0] if previous else 0
            previous_level = previous[1] if previous else "Low"

            # Yeni skoru hesapla ve logla
            log = engine.log_calculation(previous_score, previous_level)
            log.triggered_by = "Scheduled"
            log.save()

            # KYC kaydını güncelle
            kyc = frappe.get_all("KYC", filters={
                "party_type": "Seller",
                "party": seller_name,
                "status": "Approved"
            }, limit=1)

            if kyc:
                frappe.db.set_value("KYC", kyc[0].name, {
                    "risk_score": log.new_score,
                    "risk_level": log.new_level,
                    "last_updated": now()
                })

            updated_count += 1

            if log.new_level in ["High", "Critical"]:
                high_risk_count += 1
                # Yüksek risk bildirimi
                notify_high_risk_seller(seller_name, log)

        except Exception as e:
            frappe.log_error(f"Risk recalculation failed for {seller_name}: {str(e)}")

    return f"Updated {updated_count} sellers, {high_risk_count} high risk"


def check_high_risk_accounts():
    """
    Yüksek riskli hesapları kontrol et ve gerekirse askıya al.
    """
    critical_threshold = 90

    # Kritik risk seviyesindeki KYC kayıtlarını bul
    critical_kycs = frappe.get_all("KYC", filters={
        "status": "Approved",
        "risk_score": [">=", critical_threshold]
    }, fields=["name", "party_type", "party", "risk_score"])

    for kyc in critical_kycs:
        # Son 24 saatte zaten işlem yapılmış mı kontrol et
        recent_action = frappe.db.exists("Risk Score Log", {
            "party_type": kyc.party_type,
            "party": kyc.party,
            "action_taken": ["in", ["Flagged", "Suspended", "Escalated"]],
            "calculation_date": [">=", add_days(now(), -1)]
        })

        if not recent_action:
            # Hesabı askıya al
            if kyc.party_type == "Seller":
                frappe.db.set_value("Seller", kyc.party, "status", "Suspended")

            # KYC durumunu güncelle
            frappe.db.set_value("KYC", kyc.name, "status", "Suspended")

            # Log oluştur
            frappe.get_doc({
                "doctype": "Risk Score Log",
                "reference_doctype": "KYC",
                "reference_name": kyc.name,
                "party_type": kyc.party_type,
                "party": kyc.party,
                "new_score": kyc.risk_score,
                "new_level": "Critical",
                "triggered_by": "Scheduled",
                "action_taken": "Suspended",
                "notes": f"Otomatik askıya alma: Risk skoru {kyc.risk_score}"
            }).insert(ignore_permissions=True)

            # Compliance ekibine bildirim
            notify_compliance_team(kyc, "auto_suspension")

    return f"Checked {len(critical_kycs)} critical accounts"
```

---

### 6. Admin Onay İş Akışları

```python
# tr_tradehub/compliance/workflows.py
"""
Admin onay workflow tanımları.
Bu workflow'lar Frappe Workflow DocType ile oluşturulacak.
"""

KYC_WORKFLOW = {
    "workflow_name": "KYC Approval Workflow",
    "document_type": "KYC",
    "is_active": 1,
    "states": [
        {"state": "Draft", "doc_status": 0, "allow_edit": "KYC Submitter"},
        {"state": "Documents Submitted", "doc_status": 0, "allow_edit": "KYC Submitter"},
        {"state": "Under Review", "doc_status": 0, "allow_edit": "KYC Reviewer"},
        {"state": "Pending Approval", "doc_status": 0, "allow_edit": "KYC Approver"},
        {"state": "Approved", "doc_status": 1, "allow_edit": "Compliance Manager"},
        {"state": "Rejected", "doc_status": 2, "allow_edit": "KYC Reviewer"},
        {"state": "Suspended", "doc_status": 0, "allow_edit": "Compliance Manager"}
    ],
    "transitions": [
        {"state": "Draft", "action": "Submit Documents", "next_state": "Documents Submitted", "allowed": "KYC Submitter"},
        {"state": "Documents Submitted", "action": "Start Review", "next_state": "Under Review", "allowed": "KYC Reviewer"},
        {"state": "Under Review", "action": "Request Approval", "next_state": "Pending Approval", "allowed": "KYC Reviewer", "condition": "doc.risk_level in ['Low', 'Medium']"},
        {"state": "Under Review", "action": "Reject", "next_state": "Rejected", "allowed": "KYC Reviewer"},
        {"state": "Pending Approval", "action": "Approve", "next_state": "Approved", "allowed": "KYC Approver"},
        {"state": "Pending Approval", "action": "Reject", "next_state": "Rejected", "allowed": "KYC Approver"},
        {"state": "Approved", "action": "Suspend", "next_state": "Suspended", "allowed": "Compliance Manager"},
        {"state": "Suspended", "action": "Reactivate", "next_state": "Under Review", "allowed": "Compliance Manager"}
    ]
}

CERTIFICATE_WORKFLOW = {
    "workflow_name": "Certificate Verification Workflow",
    "document_type": "Certificate",
    "is_active": 1,
    "states": [
        {"state": "Draft", "doc_status": 0, "allow_edit": "Certificate Submitter"},
        {"state": "Pending Verification", "doc_status": 0, "allow_edit": "Certificate Verifier"},
        {"state": "Active", "doc_status": 1, "allow_edit": "Compliance Manager"},
        {"state": "Rejected", "doc_status": 2, "allow_edit": "Certificate Verifier"},
        {"state": "Expired", "doc_status": 0, "allow_edit": "System"},
        {"state": "Revoked", "doc_status": 2, "allow_edit": "Compliance Manager"}
    ],
    "transitions": [
        {"state": "Draft", "action": "Submit for Verification", "next_state": "Pending Verification", "allowed": "Certificate Submitter"},
        {"state": "Pending Verification", "action": "Verify", "next_state": "Active", "allowed": "Certificate Verifier"},
        {"state": "Pending Verification", "action": "Reject", "next_state": "Rejected", "allowed": "Certificate Verifier"},
        {"state": "Active", "action": "Revoke", "next_state": "Revoked", "allowed": "Compliance Manager"},
        {"state": "Rejected", "action": "Resubmit", "next_state": "Pending Verification", "allowed": "Certificate Submitter"}
    ]
}

# Workflow State Actions
def on_kyc_approved(doc, method):
    """KYC onaylandığında çalışacak aksiyonlar"""
    # İlgili Seller/Buyer kaydını güncelle
    if doc.party_type == "Seller":
        frappe.db.set_value("Seller", doc.party, {
            "kyc_status": "Verified",
            "kyc_verified_date": now()
        })

        # Verified Seller rozeti ata
        assign_badge(doc.party, "verified_seller")

    elif doc.party_type == "Buyer":
        frappe.db.set_value("Buyer", doc.party, {
            "kyc_status": "Verified",
            "kyc_verified_date": now()
        })

    # Bildirim gönder
    frappe.sendmail(
        recipients=[frappe.db.get_value(doc.party_type, doc.party, "user")],
        subject=_("KYC Doğrulamanız Onaylandı"),
        template="kyc_approved",
        args={
            "party_name": doc.party_name,
            "approval_date": doc.approval_date
        }
    )

def on_kyc_rejected(doc, method):
    """KYC reddedildiğinde çalışacak aksiyonlar"""
    doc.resubmission_count = (doc.resubmission_count or 0) + 1

    # 3 red sonrası kalıcı red
    if doc.resubmission_count >= 3:
        frappe.db.set_value(doc.party_type, doc.party, "status", "Permanently Rejected")

    # Bildirim gönder
    frappe.sendmail(
        recipients=[frappe.db.get_value(doc.party_type, doc.party, "user")],
        subject=_("KYC Doğrulamanız Reddedildi"),
        template="kyc_rejected",
        args={
            "party_name": doc.party_name,
            "rejection_reason": doc.rejection_reason,
            "can_resubmit": doc.resubmission_count < 3,
            "remaining_attempts": max(0, 3 - doc.resubmission_count)
        }
    )
```

---

## Kabul Kriterleri

### Fonksiyonel Gereksinimler

| # | Kriter | Test Yöntemi | Beklenen Sonuç |
|---|--------|--------------|----------------|
| 1 | Certificate Type fixture'ları yüklenebilmeli | `bench migrate` | 8+ sertifika türü oluşturulmalı |
| 2 | Sertifika oluşturma ve doğrulama akışı çalışmalı | Manuel test | Draft → Pending → Active geçişi |
| 3 | Sertifika süre dolumu kontrolü günlük çalışmalı | Scheduler log | Expired sertifikalar güncellenmeli |
| 4 | KYC başvurusu oluşturulabilmeli | API/Form testi | KYC kaydı oluşmalı |
| 5 | KYC belge yükleme ve doğrulama çalışmalı | Manuel test | Belgeler yüklenip doğrulanabilmeli |
| 6 | TCKN/VKN algoritma doğrulaması çalışmalı | Unit test | Geçersiz numaralar reddedilmeli |
| 7 | Risk skoru hesaplama doğru çalışmalı | Unit test | Faktörlere göre skor hesaplanmalı |
| 8 | Risk seviyesi otomatik belirlenebilmeli | Unit test | 0-25: Low, 26-50: Medium, vb. |
| 9 | Sözleşme versiyonlama çalışmalı | Manuel test | Yeni versiyon eskiyi supersede etmeli |
| 10 | User Consent kayıtları oluşturulabilmeli | API testi | Onay kaydı + audit trail oluşmalı |
| 11 | Consent geri çekme çalışmalı | API testi | withdrawal_date set edilmeli |
| 12 | KYC workflow geçişleri doğru çalışmalı | Workflow testi | State transitions doğru olmalı |

### Teknik Gereksinimler

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Tüm 14 DocType oluşturulmalı | `bench --site [site] list-doctypes tr_tradehub` |
| 2 | Workflow'lar aktif olmalı | Admin panel kontrolü |
| 3 | Scheduled job'lar çalışmalı | `bench --site [site] scheduler` |
| 4 | API endpoint'ler erişilebilir olmalı | Postman/curl testi |
| 5 | Role'ler tanımlı olmalı | Role Permission Manager |
| 6 | Email şablonları oluşturulmalı | Email Template listesi |

### Güvenlik Gereksinimleri

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | KYC belgeleri sadece yetkililere görünür olmalı | Permission testi |
| 2 | Risk skoru sadece admin görebilmeli | Role Permission testi |
| 3 | Kimlik numaraları maskelenmeli (son 4 hane hariç) | UI kontrolü |
| 4 | Audit trail değiştirilemez olmalı | Immutable field kontrolü |
| 5 | Consent kayıtları silinememeli | Delete permission kontrolü |

---

## Notlar

### Entegrasyon Notları

1. **GİB Entegrasyonu**: VKN doğrulama için GİB SOAP servisi kullanılacak. Canlı ortam için resmi başvuru gerekli.

2. **MERSIS Entegrasyonu**: Şirket doğrulama için MERSIS API entegrasyonu planlanmalı.

3. **E-Devlet Entegrasyonu**: Bireysel kimlik doğrulama için e-Devlet OAuth entegrasyonu değerlendirilmeli.

### Performans Notları

1. **Risk Skoru Cache**: Sık sorgulanan risk skorları Redis'te cache'lenebilir.

2. **Batch İşlemler**: Toplu risk hesaplamaları background job olarak çalıştırılmalı.

3. **Belge Depolama**: Büyük dosyalar için S3/MinIO entegrasyonu önerilir.

### KVKK Uyumluluk Notları

1. **Veri Saklama**: Onay kayıtları en az 10 yıl saklanmalı.

2. **Silme Hakkı**: Kullanıcı silme talebi geldiğinde, yasal zorunluluklar dışındaki veriler anonimleştirilmeli.

3. **Veri Aktarımı**: Kullanıcı veri taşınabilirlik hakkı için export fonksiyonu gerekli.

4. **Açık Rıza**: Her onay için ayrı checkbox ve açık metin gerekli.

---

## API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/api/method/tr_tradehub.compliance.kyc.submit_kyc` | POST | Yeni KYC başvurusu |
| `/api/method/tr_tradehub.compliance.kyc.upload_document` | POST | KYC belgesi yükle |
| `/api/method/tr_tradehub.compliance.kyc.get_kyc_status` | GET | KYC durumu sorgula |
| `/api/method/tr_tradehub.compliance.risk_scoring.calculate_risk_score` | POST | Risk skoru hesapla |
| `/api/method/tr_tradehub.compliance.certificates.get_certificate_status` | GET | Sertifika durumu |
| `/api/method/tr_tradehub.compliance.consent.record_consent` | POST | Onay kaydet |
| `/api/method/tr_tradehub.compliance.consent.withdraw_consent` | POST | Onay geri çek |
| `/api/method/tr_tradehub.compliance.consent.get_consent_history` | GET | Onay geçmişi |
| `/api/method/tr_tradehub.compliance.contracts.get_pending_contracts` | GET | Bekleyen sözleşmeler |
| `/api/method/tr_tradehub.compliance.contracts.accept_contract` | POST | Sözleşme kabul |
| `/api/method/tr_tradehub.compliance.identity.verify_tckn` | POST | TCKN doğrula |
| `/api/method/tr_tradehub.compliance.identity.verify_vkn` | POST | VKN doğrula |

---

*Döküman Versiyonu: 1.0*
*Son Güncelleme: 2026-02-01*
*Modül: Contracts & Compliance (015)*
