# 017 - BuyBox & Brand (Satın Alma Kutusu ve Marka Yönetimi)

## Özet

Bu modül TR-TradeHub platformu için BuyBox (satın alma kutusu) algoritması, marka kayıt ve yetkilendirme sistemi, yetkili satıcı yönetimi ve dinamik satıcı rotasyon mekanizmasını tanımlar. Aynı ürünü satan birden fazla satıcı arasında adil rekabet ve müşteri deneyimini optimize eden kritik bileşenleri kapsar.

**Modül Önceliği:** Düşük (Low)
**Karmaşıklık:** Karmaşık (Complex)
**Tahmini DocType Sayısı:** 8

## Bağlam ve Bağımlılıklar

### Bağımlılıklar (Dependencies)

| Bağımlılık | Dosya | Açıklama |
|------------|-------|----------|
| User | Frappe Core | Kullanıcı kimlik doğrulama |
| Seller | 009-seller-management.md | Satıcı profili ve performans metrikleri |
| Item | 005-catalog-listing-sku.md | Ürün bilgileri ve listing |
| Category | 004-catalog-categories.md | Ürün kategorileri |
| Listing | 005-catalog-listing-sku.md | Satıcı ürün ilanları |
| Company | ERPNext | Şirket bilgileri |
| Certificate | 015-contracts-compliance.md | Marka sertifikaları |

### İlişkili Modüller

- **005-catalog-listing-sku.md**: Ürün listeleme ve BuyBox entegrasyonu
- **009-seller-management.md**: Satıcı performans metrikleri
- **012-payments-finance.md**: Fiyatlandırma ve komisyon
- **015-contracts-compliance.md**: Marka sertifikasyonu ve uyumluluk
- **020-frontend-ux.md**: BuyBox UI bileşenleri

## Kapsam

### Bu Modül Kapsar

- [x] Marka kayıt ve yönetimi
- [x] Marka sahipliği doğrulama
- [x] Yetkili satıcı tanımlama
- [x] Marka yetkilendirme başvuru süreci
- [x] BuyBox konfigürasyonu
- [x] BuyBox puan hesaplama algoritması
- [x] BuyBox kazanan seçimi
- [x] Satıcı rotasyon mekanizması
- [x] Satış yetkilendirme kontrolleri
- [x] BuyBox performans raporları
- [x] Marka koruma politikaları

### Kapsam Dışı

- Ürün listeleme (005-catalog-listing-sku.md)
- Sipariş yönetimi (010-order-management.md)
- Ödeme işlemleri (012-payments-finance.md)
- Sertifika yönetimi (015-contracts-compliance.md)

---

## Teknik Detaylar

### 1. DocType Tanımları

#### A. Brand (Marka) DocType

Marka ana kayıt DocType'ı.

- [ ] `Brand` DocType oluştur
- [ ] `brand_code` Data field ekle (Otomatik - BRD-XXXXX formatı)
- [ ] `brand_name` Data field ekle (Marka adı)
- [ ] `brand_name_en` Data field ekle (İngilizce marka adı)
- [ ] `slug` Data field ekle (URL-friendly isim)
- [ ] `logo` Attach Image field ekle (Marka logosu)
- [ ] `banner_image` Attach Image field ekle (Marka banner görseli)
- [ ] `description` Text Editor field ekle (Marka açıklaması)
- [ ] `description_short` Data field ekle (Kısa açıklama - max 160 karakter)
- [ ] `status` Select field ekle (Draft, Pending Verification, Active, Suspended, Rejected)
- [ ] `brand_type` Select field ekle (Manufacturer, Distributor, Private Label, Generic)
- [ ] `country_of_origin` Link field ekle (Country'ye)
- [ ] `website` Data field ekle (Resmi web sitesi)
- [ ] `owner_company` Link field ekle (Company'ye - marka sahibi)
- [ ] `owner_user` Link field ekle (User'a - marka yöneticisi)
- [ ] `registration_number` Data field ekle (Marka tescil numarası)
- [ ] `registration_date` Date field ekle (Tescil tarihi)
- [ ] `registration_expiry` Date field ekle (Tescil bitiş tarihi)
- [ ] `registration_document` Attach field ekle (Tescil belgesi)
- [ ] `trademark_class` Data field ekle (Marka sınıfı - Nice sınıflandırması)
- [ ] `is_verified` Checkbox field ekle (Doğrulanmış marka mı)
- [ ] `verified_date` Datetime field ekle (Doğrulama tarihi)
- [ ] `verified_by` Link field ekle (User'a - doğrulayan)
- [ ] `categories` Table field ekle (Brand Category child table)
- [ ] `authorized_sellers` Table field ekle (Brand Authorized Seller child table)
- [ ] `requires_authorization` Checkbox field ekle (Satış için yetki gerekli mi)
- [ ] `authorization_fee` Currency field ekle (Yetkilendirme ücreti)
- [ ] `authorization_validity_months` Int field ekle (Yetki geçerlilik süresi - ay)
- [ ] `min_seller_rating` Float field ekle (Minimum satıcı puanı - 0-5)
- [ ] `buybox_enabled` Checkbox field ekle (BuyBox aktif mi)
- [ ] `buybox_config` Link field ekle (BuyBox Config'e)
- [ ] `total_listings` Int field ekle (Toplam ürün sayısı - computed)
- [ ] `total_sellers` Int field ekle (Toplam satıcı sayısı - computed)
- [ ] `notes` Text field ekle (Notlar)

```python
# Brand Controller örneği
class Brand(Document):
    def before_insert(self):
        self.brand_code = f"BRD-{frappe.generate_hash(length=8).upper()}"
        self.generate_slug()

    def generate_slug(self):
        """URL-friendly slug oluştur"""
        import re
        slug = self.brand_name.lower()
        slug = re.sub(r'[^a-z0-9]+', '-', slug)
        slug = slug.strip('-')
        self.slug = slug

    def validate(self):
        self.validate_registration()
        self.validate_authorization_settings()

    def validate_registration(self):
        """Tescil bilgisi validasyonu"""
        if self.status == "Active" and self.is_verified:
            if not self.registration_number:
                frappe.throw(_("Doğrulanmış markalar için tescil numarası gereklidir"))

    def validate_authorization_settings(self):
        """Yetkilendirme ayarları kontrolü"""
        if self.requires_authorization:
            if not self.authorization_validity_months:
                self.authorization_validity_months = 12  # Varsayılan 1 yıl

    def on_update(self):
        if self.has_value_changed("status"):
            self.handle_status_change()
        self.update_computed_fields()

    def handle_status_change(self):
        """Durum değişikliği işlemleri"""
        if self.status == "Active":
            self.notify_brand_activated()
        elif self.status == "Suspended":
            self.suspend_all_listings()

    def update_computed_fields(self):
        """Hesaplanan alanları güncelle"""
        self.total_sellers = len(self.authorized_sellers or [])

    def add_authorized_seller(self, seller_name, authorization_type="Standard"):
        """Yetkili satıcı ekle"""
        if not any(s.seller == seller_name for s in self.authorized_sellers):
            self.append("authorized_sellers", {
                "seller": seller_name,
                "authorization_type": authorization_type,
                "authorization_date": frappe.utils.now(),
                "status": "Active",
                "expiry_date": frappe.utils.add_months(
                    frappe.utils.today(),
                    self.authorization_validity_months or 12
                )
            })
            self.save()
            return True
        return False

    def remove_authorized_seller(self, seller_name, reason=None):
        """Yetkili satıcıyı kaldır"""
        for seller in self.authorized_sellers:
            if seller.seller == seller_name:
                seller.status = "Revoked"
                seller.revocation_reason = reason
                seller.revocation_date = frappe.utils.now()
                self.save()
                return True
        return False

    def is_seller_authorized(self, seller_name):
        """Satıcının yetkili olup olmadığını kontrol et"""
        if not self.requires_authorization:
            return True

        for seller in self.authorized_sellers:
            if seller.seller == seller_name and seller.status == "Active":
                if seller.expiry_date and getdate(seller.expiry_date) >= getdate():
                    return True
        return False
```

#### B. Brand Category (Marka Kategorisi) Child Table

- [ ] `Brand Category` Child Table oluştur
- [ ] `category` Link field ekle (Category'ye)
- [ ] `category_name` Data field ekle (Read Only - fetch)
- [ ] `is_primary` Checkbox field ekle (Ana kategori mi)
- [ ] `notes` Small Text field ekle (Notlar)

---

#### C. Brand Authorized Seller (Yetkili Satıcı) Child Table

- [ ] `Brand Authorized Seller` Child Table oluştur
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_name` Data field ekle (Read Only - fetch)
- [ ] `company_name` Data field ekle (Read Only - fetch)
- [ ] `authorization_type` Select field ekle (Official Distributor, Authorized Reseller, Standard, Temporary)
- [ ] `authorization_date` Datetime field ekle (Yetkilendirme tarihi)
- [ ] `expiry_date` Date field ekle (Yetki bitiş tarihi)
- [ ] `status` Select field ekle (Pending, Active, Suspended, Revoked, Expired)
- [ ] `authorization_document` Attach field ekle (Yetki belgesi)
- [ ] `territory` Data field ekle (Yetki bölgesi - opsiyonel)
- [ ] `commission_rate` Percent field ekle (Özel komisyon oranı)
- [ ] `can_use_brand_content` Checkbox field ekle (Marka içeriği kullanabilir)
- [ ] `priority_level` Int field ekle (Öncelik seviyesi - BuyBox için)
- [ ] `revocation_reason` Text field ekle (İptal gerekçesi)
- [ ] `revocation_date` Datetime field ekle (İptal tarihi)
- [ ] `notes` Small Text field ekle (Notlar)

---

#### D. Brand Authorization Request (Marka Yetkilendirme Başvurusu) DocType

Satıcıların marka satış yetkisi başvuruları.

- [ ] `Brand Authorization Request` DocType oluştur
- [ ] `request_code` Data field ekle (Otomatik - BAR-XXXXX formatı)
- [ ] `brand` Link field ekle (Brand'e)
- [ ] `brand_name` Data field ekle (Read Only - fetch)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_name` Data field ekle (Read Only - fetch)
- [ ] `seller_company` Link field ekle (Company'ye)
- [ ] `status` Select field ekle (Draft, Submitted, Under Review, Approved, Rejected, Cancelled)
- [ ] `request_type` Select field ekle (New Authorization, Renewal, Upgrade)
- [ ] `authorization_type_requested` Select field ekle (Official Distributor, Authorized Reseller, Standard)
- [ ] `submission_date` Datetime field ekle (Başvuru tarihi)
- [ ] `review_date` Datetime field ekle (İnceleme tarihi)
- [ ] `decision_date` Datetime field ekle (Karar tarihi)
- [ ] `reviewed_by` Link field ekle (User'a)
- [ ] `decided_by` Link field ekle (User'a)
- [ ] `business_justification` Text field ekle (İş gerekçesi)
- [ ] `expected_monthly_sales` Currency field ekle (Tahmini aylık satış)
- [ ] `territory_requested` Data field ekle (Talep edilen bölge)
- [ ] `supporting_documents` Table field ekle (File Attachment child table)
- [ ] `distributor_agreement` Attach field ekle (Distribütörlük sözleşmesi)
- [ ] `purchase_invoices` Attach field ekle (Alım faturaları)
- [ ] `rejection_reason` Text field ekle (Red gerekçesi)
- [ ] `rejection_details` Text field ekle (Detaylı red açıklaması)
- [ ] `approval_notes` Text field ekle (Onay notları)
- [ ] `authorization_validity_months` Int field ekle (Verilen yetki süresi)
- [ ] `special_conditions` Text field ekle (Özel koşullar)
- [ ] `fee_paid` Checkbox field ekle (Ücret ödendi mi)
- [ ] `fee_amount` Currency field ekle (Ödenen ücret)
- [ ] `payment_reference` Data field ekle (Ödeme referansı)

```python
# Brand Authorization Request Controller örneği
class BrandAuthorizationRequest(Document):
    def before_insert(self):
        self.request_code = f"BAR-{frappe.generate_hash(length=8).upper()}"
        self.check_existing_request()

    def check_existing_request(self):
        """Mevcut başvuru kontrolü"""
        existing = frappe.db.exists("Brand Authorization Request", {
            "brand": self.brand,
            "seller": self.seller,
            "status": ["in", ["Draft", "Submitted", "Under Review"]]
        })
        if existing:
            frappe.throw(_("Bu marka için zaten bekleyen bir başvurunuz var"))

    def validate(self):
        self.validate_seller_eligibility()
        self.validate_documents()

    def validate_seller_eligibility(self):
        """Satıcı uygunluk kontrolü"""
        brand = frappe.get_doc("Brand", self.brand)
        seller = frappe.get_doc("Seller", self.seller)

        # Minimum puan kontrolü
        if brand.min_seller_rating and seller.rating < brand.min_seller_rating:
            frappe.throw(_(
                "Satıcı puanınız ({0}) bu marka için gereken minimum puanın ({1}) altında"
            ).format(seller.rating, brand.min_seller_rating))

        # KYC kontrolü
        if seller.kyc_status != "Verified":
            frappe.throw(_("Marka başvurusu için KYC doğrulaması gereklidir"))

    def validate_documents(self):
        """Belge validasyonu"""
        if self.status == "Submitted":
            if self.authorization_type_requested in ["Official Distributor", "Authorized Reseller"]:
                if not self.distributor_agreement:
                    frappe.throw(_("Distribütör/Yetkili satıcı başvurusu için sözleşme belgesi gereklidir"))

    def on_submit(self):
        """Başvuru gönderiminde"""
        self.submission_date = frappe.utils.now()
        self.status = "Submitted"
        self.notify_brand_owner()

    def notify_brand_owner(self):
        """Marka sahibine bildirim"""
        brand = frappe.get_doc("Brand", self.brand)
        if brand.owner_user:
            frappe.sendmail(
                recipients=[brand.owner_user],
                subject=_("Yeni Marka Yetkilendirme Başvurusu - {0}").format(self.request_code),
                template="brand_authorization_request",
                args={
                    "brand_name": brand.brand_name,
                    "seller_name": self.seller_name,
                    "request_type": self.authorization_type_requested
                }
            )

    def approve(self, notes=None, validity_months=None):
        """Başvuruyu onayla"""
        if self.status != "Under Review":
            frappe.throw(_("Sadece incelemede olan başvurular onaylanabilir"))

        brand = frappe.get_doc("Brand", self.brand)

        # Yetkili satıcı olarak ekle
        validity = validity_months or brand.authorization_validity_months or 12
        brand.add_authorized_seller(
            self.seller,
            authorization_type=self.authorization_type_requested
        )

        self.status = "Approved"
        self.decision_date = frappe.utils.now()
        self.decided_by = frappe.session.user
        self.approval_notes = notes
        self.authorization_validity_months = validity
        self.save()

        # Satıcıya bildirim
        self.notify_seller_approved()

    def reject(self, reason, details=None):
        """Başvuruyu reddet"""
        if self.status not in ["Submitted", "Under Review"]:
            frappe.throw(_("Bu başvuru reddedilemez"))

        self.status = "Rejected"
        self.decision_date = frappe.utils.now()
        self.decided_by = frappe.session.user
        self.rejection_reason = reason
        self.rejection_details = details
        self.save()

        # Satıcıya bildirim
        self.notify_seller_rejected()

    def notify_seller_approved(self):
        """Onay bildirimi"""
        seller = frappe.get_doc("Seller", self.seller)
        frappe.sendmail(
            recipients=[seller.user],
            subject=_("Marka Yetkilendirme Onaylandı - {0}").format(self.brand_name),
            template="brand_authorization_approved",
            args={
                "brand_name": self.brand_name,
                "authorization_type": self.authorization_type_requested,
                "validity_months": self.authorization_validity_months
            }
        )

    def notify_seller_rejected(self):
        """Red bildirimi"""
        seller = frappe.get_doc("Seller", self.seller)
        frappe.sendmail(
            recipients=[seller.user],
            subject=_("Marka Yetkilendirme Başvurusu Reddedildi - {0}").format(self.brand_name),
            template="brand_authorization_rejected",
            args={
                "brand_name": self.brand_name,
                "rejection_reason": self.rejection_reason
            }
        )
```

---

#### E. BuyBox Config (BuyBox Konfigürasyonu) DocType

BuyBox algoritma parametreleri.

- [ ] `BuyBox Config` DocType oluştur
- [ ] `config_code` Data field ekle (Otomatik - BBC-XXXXX formatı)
- [ ] `config_name` Data field ekle (Konfigürasyon adı)
- [ ] `is_default` Checkbox field ekle (Varsayılan konfigürasyon mu)
- [ ] `status` Select field ekle (Active, Inactive, Draft)
- [ ] `description` Text field ekle (Açıklama)
- [ ] `applies_to` Select field ekle (All, Category, Brand, Item)
- [ ] `category` Link field ekle (Category'ye - applies_to=Category için)
- [ ] `brand` Link field ekle (Brand'e - applies_to=Brand için)
- [ ] `item` Link field ekle (Item'a - applies_to=Item için)
- [ ] `price_weight` Percent field ekle (Fiyat ağırlığı - varsayılan %35)
- [ ] `shipping_speed_weight` Percent field ekle (Kargo hızı ağırlığı - varsayılan %20)
- [ ] `seller_rating_weight` Percent field ekle (Satıcı puanı ağırlığı - varsayılan %20)
- [ ] `fulfillment_rate_weight` Percent field ekle (Sipariş karşılama ağırlığı - varsayılan %15)
- [ ] `stock_availability_weight` Percent field ekle (Stok ağırlığı - varsayılan %10)
- [ ] `min_price_difference_percent` Percent field ekle (Minimum fiyat farkı eşiği)
- [ ] `max_price_premium_percent` Percent field ekle (Maksimum fiyat primi)
- [ ] `min_seller_rating` Float field ekle (Minimum satıcı puanı - 0-5)
- [ ] `min_fulfillment_rate` Percent field ekle (Minimum karşılama oranı)
- [ ] `min_stock_quantity` Int field ekle (Minimum stok miktarı)
- [ ] `rotation_enabled` Checkbox field ekle (Rotasyon aktif mi)
- [ ] `rotation_type` Select field ekle (Time Based, Order Based, Hybrid)
- [ ] `rotation_interval_hours` Int field ekle (Rotasyon aralığı - saat)
- [ ] `rotation_order_threshold` Int field ekle (Rotasyon için sipariş eşiği)
- [ ] `max_winners_in_rotation` Int field ekle (Rotasyondaki maksimum satıcı)
- [ ] `score_threshold_for_rotation` Float field ekle (Rotasyona dahil olma eşik puanı)
- [ ] `tie_breaker_rules` JSON field ekle (Eşitlik durumu kuralları)
- [ ] `exclude_new_sellers_days` Int field ekle (Yeni satıcıları hariç tut - gün)
- [ ] `boost_verified_sellers` Checkbox field ekle (Doğrulanmış satıcılara bonus)
- [ ] `verified_seller_bonus` Float field ekle (Doğrulama bonusu puanı)
- [ ] `boost_authorized_sellers` Checkbox field ekle (Yetkili satıcılara bonus)
- [ ] `authorized_seller_bonus` Float field ekle (Yetkilendirme bonusu)
- [ ] `penalty_late_shipment` Float field ekle (Geç kargo cezası)
- [ ] `penalty_cancellation` Float field ekle (İptal cezası)
- [ ] `penalty_return_rate` Float field ekle (İade oranı cezası)
- [ ] `recalculation_frequency_minutes` Int field ekle (Yeniden hesaplama sıklığı - dakika)
- [ ] `cache_duration_minutes` Int field ekle (Önbellek süresi - dakika)
- [ ] `created_by` Link field ekle (User'a)
- [ ] `notes` Text field ekle (Notlar)

```python
# BuyBox Config Controller örneği
class BuyBoxConfig(Document):
    def before_insert(self):
        self.config_code = f"BBC-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_weights()
        self.validate_thresholds()

    def validate_weights(self):
        """Ağırlık toplamı 100 olmalı"""
        total = (
            (self.price_weight or 0) +
            (self.shipping_speed_weight or 0) +
            (self.seller_rating_weight or 0) +
            (self.fulfillment_rate_weight or 0) +
            (self.stock_availability_weight or 0)
        )

        if abs(total - 100) > 0.01:
            frappe.throw(_("Ağırlık toplamı 100 olmalıdır. Mevcut toplam: {0}").format(total))

    def validate_thresholds(self):
        """Eşik değerleri kontrolü"""
        if self.min_seller_rating and (self.min_seller_rating < 0 or self.min_seller_rating > 5):
            frappe.throw(_("Minimum satıcı puanı 0-5 arasında olmalıdır"))

        if self.min_fulfillment_rate and (self.min_fulfillment_rate < 0 or self.min_fulfillment_rate > 100):
            frappe.throw(_("Minimum karşılama oranı 0-100 arasında olmalıdır"))

    def on_update(self):
        if self.is_default:
            # Diğer varsayılanları kaldır
            frappe.db.sql("""
                UPDATE `tabBuyBox Config`
                SET is_default = 0
                WHERE name != %s AND is_default = 1
            """, self.name)

    @staticmethod
    def get_config_for_item(item_name):
        """Ürün için uygun konfigürasyonu bul"""
        item = frappe.get_doc("Item", item_name)

        # Öncelik: Item > Brand > Category > Default
        config = None

        # Item bazlı
        config = frappe.db.get_value("BuyBox Config", {
            "applies_to": "Item",
            "item": item_name,
            "status": "Active"
        })

        # Brand bazlı
        if not config and item.brand:
            config = frappe.db.get_value("BuyBox Config", {
                "applies_to": "Brand",
                "brand": item.brand,
                "status": "Active"
            })

        # Category bazlı
        if not config and item.item_group:
            config = frappe.db.get_value("BuyBox Config", {
                "applies_to": "Category",
                "category": item.item_group,
                "status": "Active"
            })

        # Default
        if not config:
            config = frappe.db.get_value("BuyBox Config", {
                "is_default": 1,
                "status": "Active"
            })

        return frappe.get_doc("BuyBox Config", config) if config else None
```

---

#### F. BuyBox Candidate (BuyBox Adayı) DocType

Bir ürün için BuyBox yarışmasına katılan satıcı adayları.

- [ ] `BuyBox Candidate` DocType oluştur
- [ ] `candidate_code` Data field ekle (Otomatik - BXC-XXXXX formatı)
- [ ] `item` Link field ekle (Item'a)
- [ ] `item_name` Data field ekle (Read Only - fetch)
- [ ] `listing` Link field ekle (Listing'e - satıcının ilanı)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_name` Data field ekle (Read Only - fetch)
- [ ] `status` Select field ekle (Active, Inactive, Disqualified, Winner)
- [ ] `is_current_winner` Checkbox field ekle (Şu anki kazanan mı)
- [ ] `price` Currency field ekle (Satış fiyatı)
- [ ] `shipping_price` Currency field ekle (Kargo ücreti)
- [ ] `total_price` Currency field ekle (Toplam fiyat)
- [ ] `currency` Link field ekle (Currency'ye)
- [ ] `stock_quantity` Int field ekle (Stok miktarı)
- [ ] `shipping_days` Int field ekle (Tahmini kargo süresi - gün)
- [ ] `seller_rating` Float field ekle (Satıcı puanı snapshot)
- [ ] `fulfillment_rate` Percent field ekle (Karşılama oranı snapshot)
- [ ] `return_rate` Percent field ekle (İade oranı snapshot)
- [ ] `is_authorized` Checkbox field ekle (Yetkili satıcı mı)
- [ ] `is_verified` Checkbox field ekle (Doğrulanmış satıcı mı)
- [ ] `buybox_score` Float field ekle (BuyBox puanı - 0-100)
- [ ] `score_breakdown` JSON field ekle (Puan detayları)
- [ ] `ranking` Int field ekle (Sıralama)
- [ ] `last_calculated` Datetime field ekle (Son hesaplama tarihi)
- [ ] `wins_count` Int field ekle (Kazanma sayısı)
- [ ] `last_win_date` Datetime field ekle (Son kazanma tarihi)
- [ ] `rotation_eligible` Checkbox field ekle (Rotasyona uygun mu)
- [ ] `disqualification_reason` Text field ekle (Diskalifiye gerekçesi)
- [ ] `notes` Text field ekle (Notlar)

```python
class BuyBoxCandidate(Document):
    def before_insert(self):
        self.candidate_code = f"BXC-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.calculate_total_price()
        self.update_seller_metrics()

    def calculate_total_price(self):
        """Toplam fiyat hesapla"""
        self.total_price = (self.price or 0) + (self.shipping_price or 0)

    def update_seller_metrics(self):
        """Satıcı metriklerini güncelle"""
        seller = frappe.get_doc("Seller", self.seller)
        self.seller_rating = seller.rating or 0
        self.fulfillment_rate = seller.fulfillment_rate or 0
        self.return_rate = seller.return_rate or 0
        self.is_verified = seller.is_verified or 0

        # Yetkilendirme kontrolü
        if self.item:
            item = frappe.get_doc("Item", self.item)
            if item.brand:
                brand = frappe.get_doc("Brand", item.brand)
                self.is_authorized = brand.is_seller_authorized(self.seller)
            else:
                self.is_authorized = True  # Markasız ürün

    def mark_as_winner(self):
        """Kazanan olarak işaretle"""
        # Önceki kazananı kaldır
        frappe.db.sql("""
            UPDATE `tabBuyBox Candidate`
            SET is_current_winner = 0, status = 'Active'
            WHERE item = %s AND is_current_winner = 1
        """, self.item)

        self.is_current_winner = 1
        self.status = "Winner"
        self.wins_count = (self.wins_count or 0) + 1
        self.last_win_date = frappe.utils.now()
        self.save()

        # Log oluştur
        create_winner_log(self)
```

---

#### G. BuyBox Winner Log (BuyBox Kazanan Logu) DocType

BuyBox kazanan geçmişi.

- [ ] `BuyBox Winner Log` DocType oluştur
- [ ] `log_code` Data field ekle (Otomatik - BWL-XXXXX formatı)
- [ ] `item` Link field ekle (Item'a)
- [ ] `item_name` Data field ekle (Read Only - fetch)
- [ ] `candidate` Link field ekle (BuyBox Candidate'a)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_name` Data field ekle (Read Only - fetch)
- [ ] `win_date` Datetime field ekle (Kazanma tarihi)
- [ ] `end_date` Datetime field ekle (Bitiş tarihi)
- [ ] `win_reason` Select field ekle (Highest Score, Rotation, Manual Override, Tie Breaker)
- [ ] `buybox_score` Float field ekle (Kazanma anındaki puan)
- [ ] `score_breakdown` JSON field ekle (Puan detayları)
- [ ] `price_at_win` Currency field ekle (Kazanma anındaki fiyat)
- [ ] `previous_winner` Link field ekle (Seller'a - önceki kazanan)
- [ ] `triggered_by` Select field ekle (Scheduled, Price Change, Stock Change, Manual, New Candidate)
- [ ] `rotation_cycle` Int field ekle (Rotasyon döngüsü numarası)
- [ ] `duration_minutes` Int field ekle (Kazanma süresi - dakika)
- [ ] `orders_during_win` Int field ekle (Kazanma süresindeki sipariş sayısı)
- [ ] `revenue_during_win` Currency field ekle (Kazanma süresindeki gelir)
- [ ] `config_used` Link field ekle (BuyBox Config'e)

```python
class BuyBoxWinnerLog(Document):
    def before_insert(self):
        self.log_code = f"BWL-{frappe.generate_hash(length=8).upper()}"
        self.win_date = frappe.utils.now()

    @staticmethod
    def close_previous_winner(item_name, new_winner_seller):
        """Önceki kazananın logunu kapat"""
        previous = frappe.db.get_value("BuyBox Winner Log", {
            "item": item_name,
            "end_date": ["is", "not set"]
        }, "name")

        if previous:
            log = frappe.get_doc("BuyBox Winner Log", previous)
            log.end_date = frappe.utils.now()

            # Süreyi hesapla
            from frappe.utils import time_diff_in_seconds
            duration = time_diff_in_seconds(log.end_date, log.win_date) / 60
            log.duration_minutes = int(duration)

            # Dönem içi siparişleri hesapla
            orders = frappe.db.sql("""
                SELECT COUNT(*) as count, COALESCE(SUM(grand_total), 0) as revenue
                FROM `tabSales Order`
                WHERE item = %s
                AND seller = %s
                AND creation BETWEEN %s AND %s
            """, (item_name, log.seller, log.win_date, log.end_date), as_dict=True)[0]

            log.orders_during_win = orders.count
            log.revenue_during_win = orders.revenue
            log.save()
```

---

#### H. BuyBox Score Log (BuyBox Puan Logu) DocType

Puan hesaplama geçmişi.

- [ ] `BuyBox Score Log` DocType oluştur
- [ ] `log_code` Data field ekle (Otomatik - BSL-XXXXX formatı)
- [ ] `candidate` Link field ekle (BuyBox Candidate'a)
- [ ] `item` Link field ekle (Item'a)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `calculation_date` Datetime field ekle (Hesaplama tarihi)
- [ ] `previous_score` Float field ekle (Önceki puan)
- [ ] `new_score` Float field ekle (Yeni puan)
- [ ] `score_change` Float field ekle (Değişim)
- [ ] `previous_ranking` Int field ekle (Önceki sıralama)
- [ ] `new_ranking` Int field ekle (Yeni sıralama)
- [ ] `score_components` JSON field ekle (Puan bileşenleri detayı)
- [ ] `config_used` Link field ekle (BuyBox Config'e)
- [ ] `triggered_by` Select field ekle (Scheduled, Price Change, Stock Change, Rating Update, Manual)
- [ ] `became_winner` Checkbox field ekle (Bu hesaplamada kazanan oldu mu)
- [ ] `lost_winner` Checkbox field ekle (Bu hesaplamada kazanan statüsünü kaybetti mi)
- [ ] `notes` Text field ekle (Notlar)

---

### 2. BuyBox Puan Hesaplama Algoritması

```python
# tr_tradehub/buybox/scoring.py
import frappe
from frappe import _
from frappe.utils import flt, cint, now, getdate, add_days
import json

class BuyBoxScoringEngine:
    """
    BuyBox Puan Hesaplama Motoru.

    Satıcıları çeşitli kriterlere göre puanlar ve sıralar:
    - Fiyat (varsayılan ağırlık: %35)
    - Kargo hızı (varsayılan ağırlık: %20)
    - Satıcı puanı (varsayılan ağırlık: %20)
    - Sipariş karşılama oranı (varsayılan ağırlık: %15)
    - Stok durumu (varsayılan ağırlık: %10)

    Puanlar 0-100 arasında normalize edilir.
    En yüksek puanlı satıcı BuyBox'ı kazanır.
    """

    def __init__(self, item_name, config=None):
        self.item_name = item_name
        self.item = frappe.get_doc("Item", item_name)
        self.config = config or BuyBoxConfig.get_config_for_item(item_name)
        self.candidates = []
        self.results = []

        if not self.config:
            # Varsayılan değerler
            self.weights = {
                "price": 35,
                "shipping_speed": 20,
                "seller_rating": 20,
                "fulfillment_rate": 15,
                "stock_availability": 10
            }
        else:
            self.weights = {
                "price": self.config.price_weight,
                "shipping_speed": self.config.shipping_speed_weight,
                "seller_rating": self.config.seller_rating_weight,
                "fulfillment_rate": self.config.fulfillment_rate_weight,
                "stock_availability": self.config.stock_availability_weight
            }

    def load_candidates(self):
        """Uygun adayları yükle"""
        filters = {
            "item": self.item_name,
            "status": ["in", ["Active", "Winner"]]
        }

        self.candidates = frappe.get_all(
            "BuyBox Candidate",
            filters=filters,
            fields=["*"]
        )

        # Uygunluk kontrolü
        self.candidates = [c for c in self.candidates if self._is_eligible(c)]

        return self.candidates

    def _is_eligible(self, candidate):
        """Aday uygunluk kontrolü"""
        # Minimum stok kontrolü
        min_stock = self.config.min_stock_quantity if self.config else 1
        if (candidate.stock_quantity or 0) < min_stock:
            return False

        # Minimum satıcı puanı kontrolü
        min_rating = self.config.min_seller_rating if self.config else 0
        if (candidate.seller_rating or 0) < min_rating:
            return False

        # Minimum karşılama oranı kontrolü
        min_fulfillment = self.config.min_fulfillment_rate if self.config else 0
        if (candidate.fulfillment_rate or 0) < min_fulfillment:
            return False

        # Yeni satıcı kontrolü
        if self.config and self.config.exclude_new_sellers_days:
            seller = frappe.get_doc("Seller", candidate.seller)
            days_since_creation = (getdate() - getdate(seller.creation)).days
            if days_since_creation < self.config.exclude_new_sellers_days:
                return False

        # Yetkilendirme kontrolü (markalar için)
        if self.item.brand:
            brand = frappe.get_doc("Brand", self.item.brand)
            if brand.requires_authorization and not candidate.is_authorized:
                return False

        return True

    def calculate_scores(self):
        """
        Tüm adaylar için puan hesapla.
        Returns: List of (candidate_name, score, breakdown)
        """
        if not self.candidates:
            self.load_candidates()

        if len(self.candidates) < 1:
            return []

        # Min/max değerleri bul (normalizasyon için)
        self._calculate_normalization_ranges()

        results = []
        for candidate in self.candidates:
            score, breakdown = self._score_candidate(candidate)
            results.append({
                "candidate_name": candidate.name,
                "seller": candidate.seller,
                "seller_name": candidate.seller_name,
                "total_score": round(score, 2),
                "breakdown": breakdown,
                "price": candidate.total_price,
                "stock": candidate.stock_quantity
            })

        # Puana göre sırala
        results.sort(key=lambda x: x["total_score"], reverse=True)

        # Sıralama numarası ata
        for i, result in enumerate(results, 1):
            result["ranking"] = i

        self.results = results
        return results

    def _calculate_normalization_ranges(self):
        """Normalizasyon için min/max değerleri hesapla"""
        prices = [c.total_price for c in self.candidates if c.total_price]
        shipping_days = [c.shipping_days for c in self.candidates if c.shipping_days]
        stocks = [c.stock_quantity for c in self.candidates if c.stock_quantity]

        self.ranges = {
            "price": {
                "min": min(prices) if prices else 0,
                "max": max(prices) if prices else 1
            },
            "shipping": {
                "min": min(shipping_days) if shipping_days else 1,
                "max": max(shipping_days) if shipping_days else 7
            },
            "stock": {
                "min": min(stocks) if stocks else 0,
                "max": max(stocks) if stocks else 100
            }
        }

    def _score_candidate(self, candidate):
        """Tek bir adayı puanla"""
        breakdown = {}

        # 1. Fiyat puanı (düşük = iyi)
        price_score = self._score_price(candidate.total_price)
        breakdown["price"] = {
            "raw_value": candidate.total_price,
            "score": price_score,
            "weight": self.weights["price"],
            "weighted_score": price_score * self.weights["price"] / 100
        }

        # 2. Kargo hızı puanı (kısa = iyi)
        shipping_score = self._score_shipping(candidate.shipping_days)
        breakdown["shipping_speed"] = {
            "raw_value": candidate.shipping_days,
            "score": shipping_score,
            "weight": self.weights["shipping_speed"],
            "weighted_score": shipping_score * self.weights["shipping_speed"] / 100
        }

        # 3. Satıcı puanı (yüksek = iyi)
        rating_score = self._score_rating(candidate.seller_rating)
        breakdown["seller_rating"] = {
            "raw_value": candidate.seller_rating,
            "score": rating_score,
            "weight": self.weights["seller_rating"],
            "weighted_score": rating_score * self.weights["seller_rating"] / 100
        }

        # 4. Sipariş karşılama oranı (yüksek = iyi)
        fulfillment_score = self._score_fulfillment(candidate.fulfillment_rate)
        breakdown["fulfillment_rate"] = {
            "raw_value": candidate.fulfillment_rate,
            "score": fulfillment_score,
            "weight": self.weights["fulfillment_rate"],
            "weighted_score": fulfillment_score * self.weights["fulfillment_rate"] / 100
        }

        # 5. Stok durumu (yüksek = iyi)
        stock_score = self._score_stock(candidate.stock_quantity)
        breakdown["stock_availability"] = {
            "raw_value": candidate.stock_quantity,
            "score": stock_score,
            "weight": self.weights["stock_availability"],
            "weighted_score": stock_score * self.weights["stock_availability"] / 100
        }

        # Temel toplam
        total_score = sum(item["weighted_score"] for item in breakdown.values())

        # Bonus puanlar
        bonuses = self._calculate_bonuses(candidate)
        breakdown["bonuses"] = bonuses
        total_score += bonuses.get("total", 0)

        # Ceza puanları
        penalties = self._calculate_penalties(candidate)
        breakdown["penalties"] = penalties
        total_score -= penalties.get("total", 0)

        # 0-100 arasında sınırla
        total_score = max(0, min(100, total_score))

        return total_score, breakdown

    def _score_price(self, price):
        """
        Fiyat puanlama (düşük fiyat = yüksek puan).
        En düşük fiyat 100, en yüksek 0 alır.
        """
        if not price:
            return 0

        min_price = self.ranges["price"]["min"]
        max_price = self.ranges["price"]["max"]

        if max_price == min_price:
            return 100

        # Ters normalize
        normalized = (max_price - price) / (max_price - min_price)
        return normalized * 100

    def _score_shipping(self, days):
        """
        Kargo hızı puanlama (kısa süre = yüksek puan).
        """
        if not days:
            return 50  # Belirtilmemiş

        min_days = self.ranges["shipping"]["min"]
        max_days = self.ranges["shipping"]["max"]

        if max_days == min_days:
            return 100

        # Ters normalize
        normalized = (max_days - days) / (max_days - min_days)
        return max(0, normalized * 100)

    def _score_rating(self, rating):
        """
        Satıcı puanı (0-5 -> 0-100).
        """
        if not rating:
            return 0
        return (rating / 5) * 100

    def _score_fulfillment(self, rate):
        """
        Karşılama oranı (yüzde olarak direkt kullan).
        """
        return rate or 0

    def _score_stock(self, quantity):
        """
        Stok durumu puanlama.
        Yeterli stok (100+) tam puan, düşük stok düşük puan.
        """
        if not quantity:
            return 0

        # 100+ stok tam puan
        if quantity >= 100:
            return 100

        # 0-100 arası lineer
        return quantity

    def _calculate_bonuses(self, candidate):
        """Bonus puanları hesapla"""
        bonuses = {"items": [], "total": 0}

        if not self.config:
            return bonuses

        # Doğrulanmış satıcı bonusu
        if self.config.boost_verified_sellers and candidate.is_verified:
            bonus = self.config.verified_seller_bonus or 5
            bonuses["items"].append({
                "type": "verified_seller",
                "value": bonus,
                "description": "Doğrulanmış satıcı bonusu"
            })
            bonuses["total"] += bonus

        # Yetkili satıcı bonusu
        if self.config.boost_authorized_sellers and candidate.is_authorized:
            bonus = self.config.authorized_seller_bonus or 5
            bonuses["items"].append({
                "type": "authorized_seller",
                "value": bonus,
                "description": "Yetkili satıcı bonusu"
            })
            bonuses["total"] += bonus

        return bonuses

    def _calculate_penalties(self, candidate):
        """Ceza puanlarını hesapla"""
        penalties = {"items": [], "total": 0}

        if not self.config:
            return penalties

        seller = frappe.get_doc("Seller", candidate.seller)

        # Geç kargo cezası
        if self.config.penalty_late_shipment and seller.late_shipment_rate:
            penalty = (seller.late_shipment_rate / 100) * self.config.penalty_late_shipment
            penalties["items"].append({
                "type": "late_shipment",
                "value": penalty,
                "description": f"Geç kargo cezası ({seller.late_shipment_rate}%)"
            })
            penalties["total"] += penalty

        # İptal cezası
        if self.config.penalty_cancellation and seller.cancellation_rate:
            penalty = (seller.cancellation_rate / 100) * self.config.penalty_cancellation
            penalties["items"].append({
                "type": "cancellation",
                "value": penalty,
                "description": f"İptal cezası ({seller.cancellation_rate}%)"
            })
            penalties["total"] += penalty

        # Yüksek iade oranı cezası
        if self.config.penalty_return_rate and candidate.return_rate > 10:
            excess_rate = candidate.return_rate - 10
            penalty = (excess_rate / 100) * self.config.penalty_return_rate
            penalties["items"].append({
                "type": "return_rate",
                "value": penalty,
                "description": f"Yüksek iade oranı cezası ({candidate.return_rate}%)"
            })
            penalties["total"] += penalty

        return penalties

    def get_winner(self):
        """Kazananı belirle"""
        if not self.results:
            self.calculate_scores()

        if not self.results:
            return None

        return self.results[0]

    def save_scores(self):
        """Hesaplanan puanları kaydet"""
        for result in self.results:
            candidate = frappe.get_doc("BuyBox Candidate", result["candidate_name"])

            # Önceki değerleri sakla (log için)
            previous_score = candidate.buybox_score
            previous_ranking = candidate.ranking

            # Güncelle
            candidate.buybox_score = result["total_score"]
            candidate.score_breakdown = json.dumps(result["breakdown"])
            candidate.ranking = result["ranking"]
            candidate.last_calculated = now()
            candidate.save()

            # Log oluştur
            create_score_log(
                candidate=candidate,
                previous_score=previous_score,
                previous_ranking=previous_ranking,
                config=self.config
            )

        frappe.db.commit()

    def determine_winner(self):
        """
        Kazananı belirle ve BuyBox'ı güncelle.
        Returns: (winner_candidate, reason)
        """
        if not self.results:
            self.calculate_scores()

        if not self.results:
            return None, "no_candidates"

        winner = self.results[0]
        reason = "highest_score"

        # Rotasyon kontrolü
        if self.config and self.config.rotation_enabled:
            winner, reason = self._apply_rotation_logic(winner)

        # Kazananı işaretle
        candidate = frappe.get_doc("BuyBox Candidate", winner["candidate_name"])

        # Önceki kazananın logunu kapat
        BuyBoxWinnerLog.close_previous_winner(self.item_name, candidate.seller)

        # Yeni kazanan olarak işaretle
        candidate.mark_as_winner()

        # Winner log oluştur
        frappe.get_doc({
            "doctype": "BuyBox Winner Log",
            "item": self.item_name,
            "candidate": candidate.name,
            "seller": candidate.seller,
            "win_reason": self._map_reason_to_select(reason),
            "buybox_score": candidate.buybox_score,
            "score_breakdown": candidate.score_breakdown,
            "price_at_win": candidate.total_price,
            "triggered_by": "Scheduled",
            "config_used": self.config.name if self.config else None
        }).insert(ignore_permissions=True)

        return candidate, reason

    def _apply_rotation_logic(self, current_winner):
        """
        Rotasyon mantığını uygula.
        Returns: (winner_result, reason)
        """
        # Eşik puanı kontrolü
        threshold = self.config.score_threshold_for_rotation or 80
        eligible_for_rotation = [
            r for r in self.results
            if r["total_score"] >= threshold
        ]

        if len(eligible_for_rotation) <= 1:
            return current_winner, "highest_score"

        # Rotasyon tipine göre işlem
        if self.config.rotation_type == "Time Based":
            return self._time_based_rotation(eligible_for_rotation)
        elif self.config.rotation_type == "Order Based":
            return self._order_based_rotation(eligible_for_rotation)
        else:  # Hybrid
            return self._hybrid_rotation(eligible_for_rotation)

    def _time_based_rotation(self, eligible):
        """Zaman bazlı rotasyon"""
        interval_hours = self.config.rotation_interval_hours or 4

        # Mevcut kazananı bul
        current = frappe.db.get_value("BuyBox Candidate", {
            "item": self.item_name,
            "is_current_winner": 1
        }, ["seller", "last_win_date"], as_dict=True)

        if not current or not current.last_win_date:
            return eligible[0], "rotation_start"

        # Süre kontrolü
        from frappe.utils import time_diff_in_hours
        hours_since_win = time_diff_in_hours(now(), current.last_win_date)

        if hours_since_win < interval_hours:
            # Mevcut kazanan devam eder
            for e in eligible:
                if e["seller"] == current.seller:
                    return e, "rotation_continued"
            return eligible[0], "highest_score"

        # Sıradaki satıcıya geç
        current_idx = next(
            (i for i, e in enumerate(eligible) if e["seller"] == current.seller),
            -1
        )
        next_idx = (current_idx + 1) % len(eligible)
        return eligible[next_idx], "rotation_time"

    def _order_based_rotation(self, eligible):
        """Sipariş bazlı rotasyon"""
        order_threshold = self.config.rotation_order_threshold or 10

        # Mevcut kazananın dönem içi sipariş sayısını kontrol et
        current_winner_log = frappe.db.get_value("BuyBox Winner Log", {
            "item": self.item_name,
            "end_date": ["is", "not set"]
        }, ["seller", "orders_during_win"], as_dict=True)

        if not current_winner_log:
            return eligible[0], "rotation_start"

        if (current_winner_log.orders_during_win or 0) < order_threshold:
            # Mevcut kazanan devam eder
            for e in eligible:
                if e["seller"] == current_winner_log.seller:
                    return e, "rotation_continued"

        # Sıradaki satıcıya geç
        current_idx = next(
            (i for i, e in enumerate(eligible) if e["seller"] == current_winner_log.seller),
            -1
        )
        next_idx = (current_idx + 1) % len(eligible)
        return eligible[next_idx], "rotation_order"

    def _hybrid_rotation(self, eligible):
        """Hibrit rotasyon (zaman + sipariş)"""
        time_result, time_reason = self._time_based_rotation(eligible)
        order_result, order_reason = self._order_based_rotation(eligible)

        # Her iki koşul da karşılanırsa rotasyon yap
        if "rotation_time" in time_reason or "rotation_order" in order_reason:
            # En az sipariş alan yüksek puanlı satıcıya geç
            sorted_by_wins = sorted(eligible, key=lambda x: x.get("wins_count", 0))
            return sorted_by_wins[0], "rotation_hybrid"

        return time_result, time_reason

    def _map_reason_to_select(self, reason):
        """Reason'ı Select field değerine dönüştür"""
        mapping = {
            "highest_score": "Highest Score",
            "rotation_start": "Rotation",
            "rotation_time": "Rotation",
            "rotation_order": "Rotation",
            "rotation_hybrid": "Rotation",
            "rotation_continued": "Highest Score",
            "tie_breaker": "Tie Breaker"
        }
        return mapping.get(reason, "Highest Score")


def create_score_log(candidate, previous_score, previous_ranking, config):
    """Puan değişikliği logu oluştur"""
    frappe.get_doc({
        "doctype": "BuyBox Score Log",
        "candidate": candidate.name,
        "item": candidate.item,
        "seller": candidate.seller,
        "calculation_date": now(),
        "previous_score": previous_score,
        "new_score": candidate.buybox_score,
        "score_change": (candidate.buybox_score or 0) - (previous_score or 0),
        "previous_ranking": previous_ranking,
        "new_ranking": candidate.ranking,
        "score_components": candidate.score_breakdown,
        "config_used": config.name if config else None,
        "triggered_by": "Scheduled"
    }).insert(ignore_permissions=True)


# API Endpoints
@frappe.whitelist()
def calculate_buybox(item_name, force_recalculate=False):
    """
    Ürün için BuyBox hesapla.

    Args:
        item_name: Item adı
        force_recalculate: Önbelleği yoksay

    Returns:
        dict: {winner, all_candidates, config_used}
    """
    engine = BuyBoxScoringEngine(item_name)
    results = engine.calculate_scores()
    engine.save_scores()
    winner, reason = engine.determine_winner()

    return {
        "winner": {
            "seller": winner.seller if winner else None,
            "seller_name": winner.seller_name if winner else None,
            "score": winner.buybox_score if winner else None,
            "price": winner.total_price if winner else None,
            "reason": reason
        },
        "all_candidates": results,
        "config_used": engine.config.name if engine.config else "default",
        "calculation_time": now()
    }


@frappe.whitelist()
def get_buybox_winner(item_name):
    """
    Ürün için mevcut BuyBox kazananını getir.

    Args:
        item_name: Item adı

    Returns:
        dict: Kazanan bilgileri veya None
    """
    candidate = frappe.db.get_value("BuyBox Candidate", {
        "item": item_name,
        "is_current_winner": 1
    }, ["*"], as_dict=True)

    if not candidate:
        return None

    return {
        "seller": candidate.seller,
        "seller_name": candidate.seller_name,
        "price": candidate.total_price,
        "shipping_days": candidate.shipping_days,
        "stock_quantity": candidate.stock_quantity,
        "buybox_score": candidate.buybox_score,
        "is_authorized": candidate.is_authorized,
        "is_verified": candidate.is_verified,
        "last_calculated": candidate.last_calculated
    }


@frappe.whitelist()
def add_buybox_candidate(item_name, listing_name, seller_name):
    """
    BuyBox yarışmasına yeni aday ekle.

    Args:
        item_name: Item adı
        listing_name: Listing adı
        seller_name: Seller adı

    Returns:
        dict: Oluşturulan aday bilgileri
    """
    listing = frappe.get_doc("Listing", listing_name)

    candidate = frappe.get_doc({
        "doctype": "BuyBox Candidate",
        "item": item_name,
        "listing": listing_name,
        "seller": seller_name,
        "price": listing.price,
        "shipping_price": listing.shipping_price,
        "stock_quantity": listing.stock_quantity,
        "shipping_days": listing.shipping_days,
        "status": "Active"
    })
    candidate.insert()

    # BuyBox'ı yeniden hesapla
    calculate_buybox(item_name, force_recalculate=True)

    return {
        "candidate_name": candidate.name,
        "message": _("Aday başarıyla eklendi")
    }
```

---

### 3. Marka Yetkilendirme İş Akışı Diyagramı

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                     MARKA YETKİLENDİRME İŞ AKIŞI                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  1. BAŞVURU (APPLICATION)                                                        │
│     ┌──────────────┐                                                           │
│     │   Satıcı     │ ──► Marka sayfasında "Yetkili Satıcı Ol" butonuna tıklar   │
│     └──────────────┘                                                           │
│            │                                                                    │
│            ▼                                                                    │
│     ┌──────────────────────────────────────────────────────────────────┐       │
│     │  Başvuru Formu:                                                   │       │
│     │  • Yetki tipi seçimi (Distribütör/Yetkili/Standart)              │       │
│     │  • İş gerekçesi                                                   │       │
│     │  • Tahmini aylık satış                                            │       │
│     │  • Destekleyici belgeler                                          │       │
│     │    - Distribütörlük sözleşmesi (varsa)                           │       │
│     │    - Alım faturaları                                              │       │
│     │    - Yetki belgesi                                                │       │
│     └──────────────────────────────────────────────────────────────────┘       │
│            │                                                                    │
│            ▼                                                                    │
│  2. UYGUNLUK KONTROLÜ (ELIGIBILITY CHECK)                                       │
│     ┌──────────────┐     ┌────────────────────────────────────────────┐        │
│     │    Sistem    │ ──► │ Otomatik kontroller:                        │        │
│     └──────────────┘     │  • KYC doğrulaması yapılmış mı?             │        │
│            │             │  • Minimum satıcı puanı karşılanıyor mu?     │        │
│            │             │  • Aktif hesap durumu mu?                    │        │
│            │             │  • Daha önce reddedilmiş başvuru var mı?     │        │
│            │             └────────────────────────────────────────────┘        │
│            │                                                                    │
│            ├──────────────────┬──────────────────┐                             │
│            ▼                  ▼                  ▼                              │
│     ┌──────────────┐   ┌──────────────┐   ┌──────────────┐                     │
│     │   Uygun      │   │  Uygun Değil │   │  Eksik Belge │                     │
│     │ Status:      │   │  Status:     │   │  Status:     │                     │
│     │ Submitted    │   │  Rejected    │   │  Draft       │                     │
│     └──────────────┘   └──────────────┘   └──────────────┘                     │
│            │                  │                  │                              │
│            │                  ▼                  ▼                              │
│            │           Satıcıya           Eksik belge                          │
│            │           bildirim           bildirimi                            │
│            │                                                                    │
│            ▼                                                                    │
│  3. İNCELEME (REVIEW)                                                          │
│     ┌──────────────┐                                                           │
│     │ Marka Sahibi │ ──► Başvuruyu inceler                                     │
│     │    veya      │                                                           │
│     │   Admin      │                                                           │
│     └──────────────┘                                                           │
│            │                                                                    │
│     ┌──────┴──────────────────────────────────────────────────────┐            │
│     │  İnceleme kriterleri:                                        │            │
│     │  • Satıcı geçmişi ve performansı                            │            │
│     │  • Belge doğruluğu                                           │            │
│     │  • Bölgesel çakışma kontrolü                                 │            │
│     │  • Marka stratejisi uyumu                                    │            │
│     └─────────────────────────────────────────────────────────────┘            │
│            │                                                                    │
│            ├──────────────────┬──────────────────┐                             │
│            ▼                  ▼                  ▼                              │
│  4. KARAR (DECISION)                                                            │
│     ┌──────────────┐   ┌──────────────┐   ┌──────────────┐                     │
│     │   ONAY       │   │    RED       │   │ EK BİLGİ     │                     │
│     │  Approved    │   │  Rejected    │   │  İSTEĞİ      │                     │
│     └──────────────┘   └──────────────┘   └──────────────┘                     │
│            │                  │                  │                              │
│            │                  │                  ▼                              │
│            │                  │           Satıcıya ek                          │
│            │                  │           belge talebi                         │
│            │                  │                                                │
│            ▼                  ▼                                                │
│  5. SONUÇ (RESULT)                                                             │
│     ┌─────────────────────────────────────────────────────────────────┐        │
│     │  ONAYLANDI                  │  REDDEDİLDİ                        │        │
│     │  ──────────                 │  ──────────                        │        │
│     │  • Yetkili satıcı listesine │  • Red gerekçesi bildirimi        │        │
│     │    eklenir                  │  • 30 gün sonra yeniden           │        │
│     │  • Yetki belgesi oluşur     │    başvuru hakkı                  │        │
│     │  • Marka ürünleri           │  • İtiraz süreci                  │        │
│     │    listelenebilir          │    başlatılabilir                  │        │
│     │  • BuyBox'a katılabilir     │                                   │        │
│     │  • Bildirim gönderilir      │                                   │        │
│     └─────────────────────────────────────────────────────────────────┘        │
│                                                                                 │
│  6. YETKİ YÖNETİMİ (POST-AUTHORIZATION)                                         │
│     ┌──────────────┐                                                           │
│     │   Scheduler  │ ──► Periyodik kontroller                                  │
│     └──────────────┘                                                           │
│            │                                                                    │
│     ┌──────┴──────────────────────────────────────────────────────┐            │
│     │  • Yetki süre dolumu kontrolü (30 gün önceden uyarı)        │            │
│     │  • Performans değerlendirmesi                                │            │
│     │  • Şikayet/ihlal kontrolü                                    │            │
│     │  • Otomatik yenileme veya askıya alma                       │            │
│     └─────────────────────────────────────────────────────────────┘            │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

### 4. BuyBox Rotasyon Mekanizması Diyagramı

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        BUYBOX ROTASYON MEKANİZMASI                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ROTASYON TİPLERİ                                                               │
│  ════════════════                                                               │
│                                                                                 │
│  1. ZAMAN BAZLI (TIME BASED)                                                    │
│     ┌─────────────────────────────────────────────────────────────────┐        │
│     │                                                                  │        │
│     │   Satıcı A ──[4 saat]──► Satıcı B ──[4 saat]──► Satıcı C       │        │
│     │       ▲                                              │          │        │
│     │       └──────────────────[4 saat]───────────────────┘          │        │
│     │                                                                  │        │
│     │   • Belirli süre sonunda sıradaki uygun satıcıya geçer          │        │
│     │   • Varsayılan: 4 saat                                          │        │
│     │   • Tüm satıcılar eşit süre BuyBox'ta kalır                    │        │
│     │                                                                  │        │
│     └─────────────────────────────────────────────────────────────────┘        │
│                                                                                 │
│  2. SİPARİŞ BAZLI (ORDER BASED)                                                 │
│     ┌─────────────────────────────────────────────────────────────────┐        │
│     │                                                                  │        │
│     │   Satıcı A ──[10 sipariş]──► Satıcı B ──[10 sipariş]──► ...    │        │
│     │                                                                  │        │
│     │   • Belirli sipariş sayısına ulaşınca sıradaki satıcıya geçer  │        │
│     │   • Varsayılan: 10 sipariş                                      │        │
│     │   • Yoğun satış dönemlerinde daha hızlı rotasyon               │        │
│     │                                                                  │        │
│     └─────────────────────────────────────────────────────────────────┘        │
│                                                                                 │
│  3. HİBRİT (HYBRID)                                                             │
│     ┌─────────────────────────────────────────────────────────────────┐        │
│     │                                                                  │        │
│     │   Koşul 1: Süre doldu (4+ saat)                                 │        │
│     │        VEYA                                                      │        │
│     │   Koşul 2: Sipariş eşiği aşıldı (10+ sipariş)                   │        │
│     │        ↓                                                         │        │
│     │   Rotasyon tetiklenir                                           │        │
│     │                                                                  │        │
│     │   • Her iki koşuldan biri sağlandığında rotasyon                │        │
│     │   • En esnek ve adil sistem                                     │        │
│     │                                                                  │        │
│     └─────────────────────────────────────────────────────────────────┘        │
│                                                                                 │
│  ROTASYON UYGUNLUK KRİTERLERİ                                                   │
│  ════════════════════════════                                                   │
│                                                                                 │
│     ┌─────────────────────────────────────────────────────────────────┐        │
│     │                                                                  │        │
│     │   Satıcı rotasyona dahil olmak için:                            │        │
│     │                                                                  │        │
│     │   ✓ BuyBox puanı >= Eşik değeri (varsayılan: 80)               │        │
│     │   ✓ Stok mevcut (minimum stok şartı)                           │        │
│     │   ✓ Aktif durumda                                               │        │
│     │   ✓ Diskalifiye edilmemiş                                       │        │
│     │   ✓ Fiyat makul aralıkta (max premium aşılmamış)               │        │
│     │                                                                  │        │
│     └─────────────────────────────────────────────────────────────────┘        │
│                                                                                 │
│  ÖRNEK SENARYO                                                                  │
│  ═════════════                                                                  │
│                                                                                 │
│     Ürün: "Kablosuz Mouse XYZ"                                                  │
│     Rotasyon Tipi: Hybrid                                                       │
│     Eşik Puanı: 80                                                              │
│                                                                                 │
│     ┌────────────┬────────┬────────┬──────────────┐                            │
│     │  Satıcı    │  Puan  │ Fiyat  │   Durum      │                            │
│     ├────────────┼────────┼────────┼──────────────┤                            │
│     │  Satıcı A  │  92    │ ₺150   │ ✓ Rotasyonda │                            │
│     │  Satıcı B  │  88    │ ₺155   │ ✓ Rotasyonda │                            │
│     │  Satıcı C  │  85    │ ₺148   │ ✓ Rotasyonda │                            │
│     │  Satıcı D  │  75    │ ₺145   │ ✗ Eşik altı  │                            │
│     │  Satıcı E  │  90    │ ₺200   │ ✗ Fiyat yüksek│                           │
│     └────────────┴────────┴────────┴──────────────┘                            │
│                                                                                 │
│     Rotasyon Sırası: A → B → C → A → B → C → ...                               │
│                                                                                 │
│     Zaman Çizelgesi:                                                            │
│     ─────────────────────────────────────────────────────────────►             │
│     │  A (4s)  │  B (4s)  │  C (4s)  │  A (4s)  │  B ...                       │
│     ├──────────┼──────────┼──────────┼──────────┼────                          │
│     0h        4h         8h         12h        16h                              │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

### 5. Scheduled Jobs (Zamanlanmış Görevler)

```python
# tr_tradehub/hooks.py (excerpt - BuyBox modülü)

scheduler_events = {
    "daily": [
        # Marka yetki süre dolumu kontrolü
        "tr_tradehub.buybox.scheduled.check_authorization_expiry",

        # Marka yetki yenileme hatırlatmaları
        "tr_tradehub.buybox.scheduled.send_authorization_reminders",

        # BuyBox performans raporu
        "tr_tradehub.buybox.scheduled.generate_daily_buybox_report"
    ],
    "hourly": [
        # BuyBox rotasyon kontrolü (Time Based)
        "tr_tradehub.buybox.scheduled.check_buybox_rotations"
    ],
    "cron": {
        # Her 15 dakikada - BuyBox puanlarını yeniden hesapla
        "*/15 * * * *": [
            "tr_tradehub.buybox.scheduled.recalculate_buybox_scores"
        ],

        # Her 5 dakikada - Fiyat değişikliği kontrolü
        "*/5 * * * *": [
            "tr_tradehub.buybox.scheduled.check_price_changes"
        ],

        # Her gece 02:00 - BuyBox istatistik temizliği
        "0 2 * * *": [
            "tr_tradehub.buybox.scheduled.cleanup_old_logs"
        ],

        # Her Pazartesi 09:00 - Haftalık marka raporu
        "0 9 * * 1": [
            "tr_tradehub.buybox.scheduled.send_weekly_brand_report"
        ]
    }
}


# Scheduled Job Implementations
# tr_tradehub/buybox/scheduled.py

import frappe
from frappe import _
from frappe.utils import now, today, add_days, getdate

def check_authorization_expiry():
    """
    Süresi dolan marka yetkilerini kontrol et ve güncelle.
    """
    # 30 gün içinde süresi dolacak yetkileri bul
    expiring_soon = frappe.db.sql("""
        SELECT
            bas.name, bas.parent as brand, bas.seller, bas.expiry_date,
            b.brand_name, s.user as seller_user
        FROM `tabBrand Authorized Seller` bas
        JOIN `tabBrand` b ON bas.parent = b.name
        JOIN `tabSeller` s ON bas.seller = s.name
        WHERE bas.status = 'Active'
        AND bas.expiry_date IS NOT NULL
        AND bas.expiry_date BETWEEN %(today)s AND %(future)s
    """, {
        "today": today(),
        "future": add_days(today(), 30)
    }, as_dict=True)

    for auth in expiring_soon:
        # Yenileme hatırlatması gönder
        frappe.sendmail(
            recipients=[auth.seller_user],
            subject=_("Marka Yetkisi Süre Dolumu Yaklaşıyor - {0}").format(auth.brand_name),
            template="authorization_expiry_reminder",
            args={
                "brand_name": auth.brand_name,
                "expiry_date": auth.expiry_date,
                "days_remaining": (getdate(auth.expiry_date) - getdate()).days
            }
        )

    # Süresi dolmuş yetkileri pasifleştir
    expired = frappe.db.sql("""
        UPDATE `tabBrand Authorized Seller`
        SET status = 'Expired'
        WHERE status = 'Active'
        AND expiry_date IS NOT NULL
        AND expiry_date < %(today)s
    """, {"today": today()})

    return f"Checked {len(expiring_soon)} expiring, expired {expired} authorizations"


def check_buybox_rotations():
    """
    Zaman bazlı BuyBox rotasyonlarını kontrol et.
    """
    from tr_tradehub.buybox.scoring import BuyBoxScoringEngine

    # Rotasyon aktif olan config'leri bul
    configs = frappe.get_all("BuyBox Config", filters={
        "status": "Active",
        "rotation_enabled": 1,
        "rotation_type": ["in", ["Time Based", "Hybrid"]]
    }, pluck="name")

    rotations_made = 0

    for config_name in configs:
        config = frappe.get_doc("BuyBox Config", config_name)

        # Bu config'e bağlı ürünleri bul
        if config.applies_to == "Item":
            items = [config.item]
        elif config.applies_to == "Brand":
            items = frappe.get_all("Item", filters={"brand": config.brand}, pluck="name")
        elif config.applies_to == "Category":
            items = frappe.get_all("Item", filters={"item_group": config.category}, pluck="name")
        else:
            items = frappe.get_all("Item", pluck="name")

        for item_name in items:
            # Mevcut kazananın süresini kontrol et
            current_winner = frappe.db.get_value("BuyBox Winner Log", {
                "item": item_name,
                "end_date": ["is", "not set"]
            }, ["win_date", "seller"], as_dict=True)

            if not current_winner:
                continue

            # Süre kontrolü
            from frappe.utils import time_diff_in_hours
            hours_since_win = time_diff_in_hours(now(), current_winner.win_date)

            if hours_since_win >= (config.rotation_interval_hours or 4):
                # Rotasyon yap
                engine = BuyBoxScoringEngine(item_name, config)
                engine.calculate_scores()
                engine.determine_winner()
                rotations_made += 1

    return f"Made {rotations_made} rotations"


def recalculate_buybox_scores():
    """
    Tüm aktif BuyBox adaylarının puanlarını yeniden hesapla.
    """
    from tr_tradehub.buybox.scoring import BuyBoxScoringEngine

    # Aktif adayları olan ürünleri bul
    items_with_candidates = frappe.db.sql("""
        SELECT DISTINCT item
        FROM `tabBuyBox Candidate`
        WHERE status IN ('Active', 'Winner')
    """, as_dict=True)

    recalculated = 0

    for row in items_with_candidates:
        try:
            engine = BuyBoxScoringEngine(row.item)
            engine.calculate_scores()
            engine.save_scores()
            recalculated += 1
        except Exception as e:
            frappe.log_error(f"BuyBox recalculation failed for {row.item}: {str(e)}")

    return f"Recalculated {recalculated} items"


def check_price_changes():
    """
    Fiyat değişikliklerini kontrol et ve BuyBox'ı güncelle.
    """
    from tr_tradehub.buybox.scoring import BuyBoxScoringEngine

    # Son 5 dakikada fiyatı değişen listing'leri bul
    from frappe.utils import add_to_date
    five_minutes_ago = add_to_date(now(), minutes=-5)

    changed_listings = frappe.db.sql("""
        SELECT DISTINCT bc.item
        FROM `tabBuyBox Candidate` bc
        JOIN `tabListing` l ON bc.listing = l.name
        WHERE l.modified >= %(since)s
        AND bc.status IN ('Active', 'Winner')
    """, {"since": five_minutes_ago}, as_dict=True)

    updated = 0

    for row in changed_listings:
        try:
            engine = BuyBoxScoringEngine(row.item)
            engine.calculate_scores()
            engine.save_scores()
            engine.determine_winner()
            updated += 1
        except Exception as e:
            frappe.log_error(f"BuyBox update failed for {row.item}: {str(e)}")

    return f"Updated {updated} items due to price changes"


def generate_daily_buybox_report():
    """
    Günlük BuyBox performans raporu oluştur.
    """
    yesterday = add_days(today(), -1)

    # İstatistikleri hesapla
    stats = {
        "total_buybox_wins": frappe.db.count("BuyBox Winner Log", {
            "win_date": [">=", yesterday],
            "win_date": ["<", today()]
        }),
        "unique_winners": frappe.db.sql("""
            SELECT COUNT(DISTINCT seller) as count
            FROM `tabBuyBox Winner Log`
            WHERE DATE(win_date) = %(date)s
        """, {"date": yesterday})[0][0],
        "rotations_made": frappe.db.count("BuyBox Winner Log", {
            "win_date": [">=", yesterday],
            "win_date": ["<", today()],
            "win_reason": "Rotation"
        }),
        "total_revenue": frappe.db.sql("""
            SELECT COALESCE(SUM(revenue_during_win), 0)
            FROM `tabBuyBox Winner Log`
            WHERE DATE(win_date) = %(date)s
        """, {"date": yesterday})[0][0]
    }

    # Raporu admin'lere gönder
    admins = frappe.get_all("User", filters={
        "role": "BuyBox Manager"
    }, pluck="email")

    if admins:
        frappe.sendmail(
            recipients=admins,
            subject=_("Günlük BuyBox Raporu - {0}").format(yesterday),
            template="daily_buybox_report",
            args=stats
        )

    return stats
```

---

## Kabul Kriterleri

### Fonksiyonel Gereksinimler

| # | Kriter | Test Yöntemi | Beklenen Sonuç |
|---|--------|--------------|----------------|
| 1 | Marka oluşturulabilmeli | Form testi | Brand kaydı başarıyla oluşturulmalı |
| 2 | Marka doğrulama akışı çalışmalı | Manuel test | Draft → Pending → Active geçişi |
| 3 | Yetkili satıcı eklenebilmeli | API/Form testi | Brand Authorized Seller kaydı oluşmalı |
| 4 | Yetkilendirme başvurusu yapılabilmeli | Form testi | Başvuru workflow'u çalışmalı |
| 5 | BuyBox Config oluşturulabilmeli | Form testi | Ağırlık toplamı 100 kontrolü çalışmalı |
| 6 | BuyBox puanı hesaplanabilmeli | Unit test | Puan 0-100 arasında, doğru hesaplama |
| 7 | BuyBox kazananı belirlenebilmeli | Integration test | En yüksek puanlı satıcı kazanmalı |
| 8 | Rotasyon mekanizması çalışmalı | Integration test | Zaman/sipariş bazlı geçiş olmalı |
| 9 | Yetkisiz satıcı BuyBox'a katılamamalı | Güvenlik testi | requires_authorization kontrolü |
| 10 | BuyBox geçmişi loglanmalı | Log kontrolü | Winner Log ve Score Log oluşmalı |
| 11 | Yetki süre dolumu kontrolü çalışmalı | Scheduler testi | Otomatik hatırlatma ve expire |
| 12 | Fiyat değişikliğinde BuyBox güncellenebilmeli | Event testi | Otomatik yeniden hesaplama |

### Teknik Gereksinimler

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Tüm 8 DocType oluşturulmalı | `bench --site [site] list-doctypes tr_tradehub` |
| 2 | BuyBox Config fixtures yüklenmeli | Admin panel kontrolü |
| 3 | Scheduled job'lar çalışmalı | `bench --site [site] scheduler` |
| 4 | API endpoint'ler erişilebilir olmalı | Postman/curl testi |
| 5 | Role'ler tanımlı olmalı | Role Permission Manager |
| 6 | Email şablonları oluşturulmalı | Email Template listesi |

### Güvenlik Gereksinimleri

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Marka yönetimi sadece sahibi tarafından yapılabilmeli | Permission testi |
| 2 | Yetkilendirme başvurusu sadece satıcı yapabilmeli | Role Permission testi |
| 3 | BuyBox Config sadece admin düzenleyebilmeli | Permission testi |
| 4 | Puan hesaplama logları değiştirilemez olmalı | Immutable field kontrolü |
| 5 | Yetkisiz satıcı markalı ürün listeleyememeli | Business logic testi |

---

## Notlar

### Entegrasyon Notları

1. **Listing Entegrasyonu**: Satıcı yeni listing oluştururken otomatik BuyBox Candidate oluşturulmalı.

2. **Order Entegrasyonu**: Sipariş oluşturulduğunda BuyBox kazananı kontrolü ve rotasyon güncelleme.

3. **Seller Entegrasyonu**: Satıcı performans metrikleri (rating, fulfillment, return rate) güncel tutulmalı.

4. **Certificate Entegrasyonu**: Marka tescil belgeleri Certificate modülü ile yönetilebilir.

### Performans Notları

1. **BuyBox Puan Cache**: Sık sorgulanan BuyBox puanları Redis'te cache'lenebilir (varsayılan 5 dakika).

2. **Batch Hesaplama**: Toplu puan hesaplamaları background job olarak çalıştırılmalı.

3. **Index Optimizasyonu**: BuyBox Candidate tablosunda (item, status) ve (item, is_current_winner) index'leri.

### İş Kuralları

1. **Fiyat Primi**: Kazanan fiyatı, en düşük fiyatın max_price_premium_percent (varsayılan %15) üzerinde olamaz.

2. **Minimum Aday**: BuyBox rotasyonu için en az 2 uygun aday gerekli.

3. **Yeni Satıcı Karantinası**: Yeni satıcılar exclude_new_sellers_days (varsayılan 30 gün) sonra BuyBox'a katılabilir.

4. **Diskalifiye Kuralları**: 3 ardışık düşük performans döneminden sonra satıcı BuyBox'tan çıkarılır.

---

## API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/api/method/tr_tradehub.buybox.api.create_brand` | POST | Yeni marka oluştur |
| `/api/method/tr_tradehub.buybox.api.verify_brand` | POST | Marka doğrula |
| `/api/method/tr_tradehub.buybox.api.submit_authorization_request` | POST | Yetkilendirme başvurusu |
| `/api/method/tr_tradehub.buybox.api.approve_authorization` | POST | Yetkilendirme onayla |
| `/api/method/tr_tradehub.buybox.api.reject_authorization` | POST | Yetkilendirme reddet |
| `/api/method/tr_tradehub.buybox.api.add_authorized_seller` | POST | Yetkili satıcı ekle |
| `/api/method/tr_tradehub.buybox.api.remove_authorized_seller` | POST | Yetkili satıcı kaldır |
| `/api/method/tr_tradehub.buybox.api.check_seller_authorization` | GET | Satıcı yetki kontrolü |
| `/api/method/tr_tradehub.buybox.scoring.calculate_buybox` | POST | BuyBox hesapla |
| `/api/method/tr_tradehub.buybox.scoring.get_buybox_winner` | GET | BuyBox kazananı getir |
| `/api/method/tr_tradehub.buybox.scoring.add_buybox_candidate` | POST | BuyBox adayı ekle |
| `/api/method/tr_tradehub.buybox.api.get_buybox_history` | GET | BuyBox geçmişi |

---

*Döküman Versiyonu: 1.0*
*Son Güncelleme: 2026-02-01*
*Modül: BuyBox & Brand (017)*
