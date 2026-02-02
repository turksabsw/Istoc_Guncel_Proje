# 016 - RFQ & B2B (Teklif Talebi ve Toptan Ticaret)

## Özet

Bu modül TR-TradeHub platformu için Request for Quote (RFQ) sistemi, kapalı/açık teklif mekanizmaları, teklif karşılaştırma algoritması, toptan satın alma talepleri ve B2B pazarlık süreçlerini tanımlar. Profesyonel alıcıların tedarikçilerden teklif almasını ve değerlendirmesini sağlayan kritik B2B bileşenlerini kapsar.

**Modül Önceliği:** Düşük (Low)
**Karmaşıklık:** Karmaşık (Complex)
**Tahmini DocType Sayısı:** 11

## Bağlam ve Bağımlılıklar

### Bağımlılıklar (Dependencies)

| Bağımlılık | Dosya | Açıklama |
|------------|-------|----------|
| User | Frappe Core | Kullanıcı kimlik doğrulama |
| Seller | 009-seller-management.md | Satıcı profili ve teklif verme yetkisi |
| Buyer | 011-buyer-management.md | Alıcı profili ve RFQ oluşturma yetkisi |
| Category | 004-catalog-categories.md | Ürün kategorileri |
| Item | 005-catalog-listing-sku.md | Ürün bilgileri |
| Subscription Plan | 012-payments-finance.md | Paket bazlı RFQ görüntüleme limitleri |
| Contract | 015-contracts-compliance.md | Sözleşme ve uyumluluk kontrolleri |

### İlişkili Modüller

- **009-seller-management.md**: Satıcı doğrulama ve yetkilendirme
- **011-buyer-management.md**: Kurumsal alıcı yönetimi
- **012-payments-finance.md**: Ödeme ve faturalama entegrasyonu
- **015-contracts-compliance.md**: Sözleşme kontrolleri
- **010-order-management.md**: RFQ'dan siparişe dönüşüm

## Kapsam

### Bu Modül Kapsar

- [x] RFQ (Teklif Talebi) oluşturma ve yönetimi
- [x] RFQ kalem detayları (miktar, spesifikasyon)
- [x] Satıcı davet sistemi
- [x] Açık teklif (Open Bid) mekanizması
- [x] Kapalı teklif (Sealed Bid) mekanizması
- [x] Teklif gönderme ve revizyon
- [x] Teklif karşılaştırma ve puanlama
- [x] Paket bazlı RFQ görüntüleme limitleri
- [x] RFQ görüntüleme logları
- [x] Toptan satın alma talepleri
- [x] Kademeli fiyatlandırma
- [x] Teklif ihale süreci
- [x] Kazanan teklif bildirimi

### Kapsam Dışı

- Sipariş oluşturma (010-order-management.md)
- Ödeme işlemleri (012-payments-finance.md)
- Sözleşme yönetimi (015-contracts-compliance.md)
- Mesajlaşma sistemi (ayrı modül)

---

## Teknik Detaylar

### 1. DocType Tanımları

#### A. Marketplace RFQ (Teklif Talebi) DocType

Ana RFQ kaydı - alıcının teklif talebi.

- [ ] `Marketplace RFQ` DocType oluştur
- [ ] `rfq_code` Data field ekle (Otomatik - RFQ-XXXXX formatı)
- [ ] `rfq_title` Data field ekle (Teklif talebi başlığı)
- [ ] `buyer` Link field ekle (Buyer'a)
- [ ] `buyer_company` Link field ekle (Company'ye)
- [ ] `category` Link field ekle (Category'ye - ana kategori)
- [ ] `subcategory` Link field ekle (Category'ye - alt kategori)
- [ ] `rfq_type` Select field ekle (Open Bid, Sealed Bid, Invited Only)
- [ ] `status` Select field ekle (Draft, Published, Collecting Quotes, Under Review, Awarded, Cancelled, Expired, No Quote)
- [ ] `description` Text Editor field ekle (Detaylı açıklama)
- [ ] `specifications` Text field ekle (Teknik şartname)
- [ ] `quantity_type` Select field ekle (Exact, Range, Minimum)
- [ ] `total_quantity` Float field ekle (Toplam miktar)
- [ ] `quantity_min` Float field ekle (Minimum miktar - range için)
- [ ] `quantity_max` Float field ekle (Maksimum miktar - range için)
- [ ] `unit_of_measure` Link field ekle (UOM'a)
- [ ] `target_price` Currency field ekle (Hedef fiyat - opsiyonel)
- [ ] `show_target_price` Checkbox field ekle (Hedef fiyatı göster)
- [ ] `currency` Link field ekle (Currency'ye)
- [ ] `delivery_location` Data field ekle (Teslimat yeri)
- [ ] `delivery_city` Link field ekle (City'ye)
- [ ] `delivery_deadline` Date field ekle (İstenen teslimat tarihi)
- [ ] `quote_deadline` Datetime field ekle (Teklif son tarihi)
- [ ] `validity_days` Int field ekle (Teklif geçerlilik süresi - gün)
- [ ] `payment_terms` Select field ekle (Cash, Credit 30, Credit 60, Credit 90, Negotiable)
- [ ] `payment_terms_detail` Text field ekle (Ödeme koşulları detay)
- [ ] `attachments` Table field ekle (File Attachment child table)
- [ ] `items` Table field ekle (RFQ Item child table)
- [ ] `invited_sellers` Table field ekle (RFQ Invited Seller child table)
- [ ] `max_quotes` Int field ekle (Maksimum teklif sayısı - 0=sınırsız)
- [ ] `min_seller_rating` Float field ekle (Minimum satıcı puanı - 0-5)
- [ ] `require_verified_seller` Checkbox field ekle (Doğrulanmış satıcı gerekli)
- [ ] `allow_partial_quote` Checkbox field ekle (Kısmi teklif kabul edilir)
- [ ] `allow_alternative` Checkbox field ekle (Alternatif ürün teklifi kabul edilir)
- [ ] `is_urgent` Checkbox field ekle (Acil talep)
- [ ] `is_recurring` Checkbox field ekle (Tekrarlayan talep)
- [ ] `recurrence_frequency` Select field ekle (Weekly, Monthly, Quarterly)
- [ ] `visibility` Select field ekle (Public, Category Sellers, Invited Only)
- [ ] `quotes_received` Int field ekle (Alınan teklif sayısı - computed)
- [ ] `view_count` Int field ekle (Görüntülenme sayısı)
- [ ] `awarded_to` Link field ekle (Seller'a - kazanan)
- [ ] `awarded_quote` Link field ekle (RFQ Quote'a)
- [ ] `award_date` Datetime field ekle (İhale tarihi)
- [ ] `award_notes` Text field ekle (İhale notları)
- [ ] `cancellation_reason` Text field ekle (İptal gerekçesi)
- [ ] `published_date` Datetime field ekle (Yayın tarihi)
- [ ] `created_by` Link field ekle (User'a)

```python
# Marketplace RFQ Controller örneği
class MarketplaceRFQ(Document):
    def before_insert(self):
        self.rfq_code = f"RFQ-{frappe.generate_hash(length=8).upper()}"
        self.status = "Draft"

    def validate(self):
        self.validate_dates()
        self.validate_quantities()
        self.validate_invited_sellers()

    def validate_dates(self):
        """Tarih validasyonları"""
        if self.quote_deadline and getdate(self.quote_deadline) < getdate():
            frappe.throw(_("Teklif son tarihi bugünden önce olamaz"))

        if self.delivery_deadline and self.quote_deadline:
            if getdate(self.delivery_deadline) < getdate(self.quote_deadline):
                frappe.throw(_("Teslimat tarihi teklif son tarihinden önce olamaz"))

    def validate_quantities(self):
        """Miktar validasyonları"""
        if self.quantity_type == "Range":
            if not self.quantity_min or not self.quantity_max:
                frappe.throw(_("Miktar aralığı için min ve max değerleri gerekli"))
            if self.quantity_min >= self.quantity_max:
                frappe.throw(_("Minimum miktar maksimumdan küçük olmalı"))
        elif self.quantity_type == "Exact":
            if not self.total_quantity or self.total_quantity <= 0:
                frappe.throw(_("Geçerli bir miktar giriniz"))

    def validate_invited_sellers(self):
        """Davetli satıcı kontrolü"""
        if self.rfq_type == "Invited Only" and not self.invited_sellers:
            frappe.throw(_("Sadece davetli modu için en az bir satıcı davet edilmeli"))

    def on_update(self):
        if self.has_value_changed("status"):
            self.handle_status_change()

    def handle_status_change(self):
        """Durum değişikliği işlemleri"""
        if self.status == "Published":
            self.published_date = now()
            self.notify_eligible_sellers()
        elif self.status == "Awarded":
            self.award_date = now()
            self.notify_award()
        elif self.status == "Cancelled":
            self.notify_cancellation()

    def notify_eligible_sellers(self):
        """Uygun satıcılara bildirim gönder"""
        if self.rfq_type == "Invited Only":
            # Sadece davetli satıcılara
            sellers = [s.seller for s in self.invited_sellers]
        else:
            # Kategori bazlı satıcılar
            sellers = self.get_eligible_sellers()

        for seller in sellers:
            self.send_rfq_notification(seller)

    def get_eligible_sellers(self):
        """Uygun satıcıları bul"""
        filters = {
            "status": "Active",
            "categories": ["like", f"%{self.category}%"]
        }

        if self.require_verified_seller:
            filters["is_verified"] = 1

        if self.min_seller_rating:
            filters["rating"] = [">=", self.min_seller_rating]

        return frappe.get_all("Seller", filters=filters, pluck="name")

    def can_seller_view(self, seller_name):
        """Satıcının RFQ'yu görüntüleme yetkisi kontrolü"""
        # Paket limiti kontrolü
        seller = frappe.get_doc("Seller", seller_name)
        plan = seller.subscription_plan

        if not self.check_view_limit(seller_name, plan):
            return False, "view_limit_exceeded"

        # Davetli kontrolü
        if self.rfq_type == "Invited Only":
            invited = any(s.seller == seller_name for s in self.invited_sellers)
            if not invited:
                return False, "not_invited"

        return True, "allowed"

    def check_view_limit(self, seller_name, plan):
        """Görüntüleme limiti kontrolü"""
        limit = frappe.db.get_value("RFQ View Limit", {"plan": plan}, "monthly_limit")
        if not limit:
            return True  # Limit tanımlı değilse sınırsız

        current_month = getdate().replace(day=1)
        view_count = frappe.db.count("RFQ View Log", {
            "seller": seller_name,
            "view_date": [">=", current_month]
        })

        return view_count < limit
```

#### B. RFQ Item (Teklif Kalemi) Child Table

- [ ] `RFQ Item` Child Table oluştur
- [ ] `item_code` Data field ekle (Ürün kodu - opsiyonel)
- [ ] `item_name` Data field ekle (Ürün/hizmet adı)
- [ ] `item_description` Text field ekle (Detaylı açıklama)
- [ ] `specifications` Text field ekle (Teknik özellikler)
- [ ] `quantity` Float field ekle (İstenen miktar)
- [ ] `uom` Link field ekle (UOM'a)
- [ ] `target_unit_price` Currency field ekle (Hedef birim fiyat)
- [ ] `brand_preference` Data field ekle (Marka tercihi - opsiyonel)
- [ ] `accept_alternative` Checkbox field ekle (Alternatif kabul edilir)
- [ ] `sample_required` Checkbox field ekle (Numune gerekli)
- [ ] `sample_quantity` Float field ekle (Numune miktarı)
- [ ] `attachment` Attach field ekle (Ürün görseli/doküman)
- [ ] `notes` Small Text field ekle (Notlar)
- [ ] `sort_order` Int field ekle (Sıralama)

---

#### C. RFQ Invited Seller (Davetli Satıcı) Child Table

- [ ] `RFQ Invited Seller` Child Table oluştur
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_name` Data field ekle (Read Only - fetch)
- [ ] `company_name` Data field ekle (Read Only - fetch)
- [ ] `invited_date` Datetime field ekle (Davet tarihi)
- [ ] `invitation_status` Select field ekle (Pending, Viewed, Quoted, Declined)
- [ ] `viewed_date` Datetime field ekle (Görüntüleme tarihi)
- [ ] `quote_submitted` Checkbox field ekle (Teklif verildi mi)
- [ ] `decline_reason` Text field ekle (Reddetme gerekçesi)
- [ ] `notes` Small Text field ekle (Notlar)

---

#### D. RFQ Quote (Teklif) DocType

Satıcının RFQ'ya verdiği teklif.

- [ ] `RFQ Quote` DocType oluştur
- [ ] `quote_code` Data field ekle (Otomatik - QTE-XXXXX formatı)
- [ ] `rfq` Link field ekle (Marketplace RFQ'ya)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_company` Link field ekle (Company'ye)
- [ ] `status` Select field ekle (Draft, Submitted, Under Review, Accepted, Rejected, Expired, Withdrawn)
- [ ] `quote_type` Select field ekle (Full, Partial, Alternative)
- [ ] `submission_date` Datetime field ekle (Gönderim tarihi)
- [ ] `validity_date` Date field ekle (Geçerlilik bitiş tarihi)
- [ ] `items` Table field ekle (Quote Item child table)
- [ ] `subtotal` Currency field ekle (Ara toplam)
- [ ] `tax_amount` Currency field ekle (Vergi tutarı)
- [ ] `tax_rate` Percent field ekle (Vergi oranı)
- [ ] `shipping_cost` Currency field ekle (Kargo/nakliye ücreti)
- [ ] `total_amount` Currency field ekle (Toplam tutar)
- [ ] `currency` Link field ekle (Currency'ye)
- [ ] `payment_terms` Select field ekle (Cash, Credit 30, Credit 60, Credit 90)
- [ ] `payment_terms_detail` Text field ekle (Ödeme koşulları detay)
- [ ] `delivery_time_days` Int field ekle (Teslim süresi - gün)
- [ ] `delivery_date` Date field ekle (Tahmini teslim tarihi)
- [ ] `delivery_terms` Select field ekle (Ex Works, FOB, CIF, DDP, DAP)
- [ ] `delivery_notes` Text field ekle (Teslimat notları)
- [ ] `warranty_months` Int field ekle (Garanti süresi - ay)
- [ ] `warranty_terms` Text field ekle (Garanti koşulları)
- [ ] `cover_letter` Text Editor field ekle (Ön yazı/tanıtım)
- [ ] `attachments` Table field ekle (File Attachment child table)
- [ ] `seller_notes` Text field ekle (Satıcı notları)
- [ ] `buyer_notes` Text field ekle (Alıcı notları - internal)
- [ ] `score` Float field ekle (Karşılaştırma puanı - 0-100)
- [ ] `score_breakdown` JSON field ekle (Puan detayları)
- [ ] `ranking` Int field ekle (Sıralama)
- [ ] `is_sealed` Checkbox field ekle (Kapalı teklif mi)
- [ ] `seal_opened_date` Datetime field ekle (Mühür açılma tarihi)
- [ ] `seal_opened_by` Link field ekle (User'a)
- [ ] `revision_number` Int field ekle (Revizyon numarası)
- [ ] `previous_revision` Link field ekle (RFQ Quote'a - önceki versiyon)
- [ ] `rejection_reason` Text field ekle (Red gerekçesi)
- [ ] `is_winner` Checkbox field ekle (Kazanan teklif mi)

```python
# RFQ Quote Controller örneği
class RFQQuote(Document):
    def before_insert(self):
        self.quote_code = f"QTE-{frappe.generate_hash(length=8).upper()}"
        self.revision_number = 1
        self.check_rfq_status()

    def check_rfq_status(self):
        """RFQ durumu kontrolü"""
        rfq = frappe.get_doc("Marketplace RFQ", self.rfq)

        if rfq.status not in ["Published", "Collecting Quotes"]:
            frappe.throw(_("Bu RFQ için teklif verilemez. Durum: {0}").format(rfq.status))

        if rfq.quote_deadline and getdate(rfq.quote_deadline) < getdate():
            frappe.throw(_("Teklif süresi dolmuş"))

        # Maksimum teklif kontrolü
        if rfq.max_quotes:
            current_quotes = frappe.db.count("RFQ Quote", {
                "rfq": self.rfq,
                "status": ["not in", ["Draft", "Withdrawn"]]
            })
            if current_quotes >= rfq.max_quotes:
                frappe.throw(_("Bu RFQ için maksimum teklif sayısına ulaşıldı"))

    def validate(self):
        self.validate_items()
        self.calculate_totals()
        self.set_validity_date()

    def validate_items(self):
        """Kalem validasyonları"""
        if not self.items:
            frappe.throw(_("En az bir kalem eklenmelidir"))

        rfq = frappe.get_doc("Marketplace RFQ", self.rfq)

        if not rfq.allow_partial_quote:
            # Tüm kalemlerin tekliflenmesi gerekli
            rfq_items = {item.item_name for item in rfq.items}
            quote_items = {item.rfq_item_name for item in self.items}

            missing = rfq_items - quote_items
            if missing:
                frappe.throw(_("Kısmi teklif kabul edilmiyor. Eksik kalemler: {0}").format(", ".join(missing)))

    def calculate_totals(self):
        """Toplam hesaplama"""
        self.subtotal = sum(item.total_price or 0 for item in self.items)
        self.tax_amount = self.subtotal * (self.tax_rate or 0) / 100
        self.total_amount = self.subtotal + self.tax_amount + (self.shipping_cost or 0)

    def set_validity_date(self):
        """Geçerlilik tarihi ayarla"""
        if not self.validity_date:
            rfq = frappe.get_doc("Marketplace RFQ", self.rfq)
            validity_days = rfq.validity_days or 30
            self.validity_date = add_days(today(), validity_days)

    def on_submit(self):
        """Teklif gönderiminde"""
        self.submission_date = now()

        rfq = frappe.get_doc("Marketplace RFQ", self.rfq)

        # Kapalı teklif ise mühürle
        if rfq.rfq_type == "Sealed Bid":
            self.is_sealed = 1

        # RFQ durumunu güncelle
        if rfq.status == "Published":
            rfq.status = "Collecting Quotes"
            rfq.save()

        # Teklif sayısını güncelle
        rfq.quotes_received = frappe.db.count("RFQ Quote", {
            "rfq": self.rfq,
            "status": ["not in", ["Draft", "Withdrawn"]]
        })
        rfq.save()

        # Alıcıya bildirim
        self.notify_buyer()

    def open_seal(self, user):
        """Kapalı teklif mührünü aç"""
        if not self.is_sealed:
            frappe.throw(_("Bu teklif zaten açık"))

        rfq = frappe.get_doc("Marketplace RFQ", self.rfq)

        # Sadece teklif süresi dolduktan sonra açılabilir
        if rfq.quote_deadline and getdate(rfq.quote_deadline) > getdate():
            frappe.throw(_("Teklif süresi dolmadan mühür açılamaz"))

        self.is_sealed = 0
        self.seal_opened_date = now()
        self.seal_opened_by = user
        self.save()

        # Log oluştur
        frappe.get_doc({
            "doctype": "Activity Log",
            "subject": f"Teklif mührü açıldı: {self.quote_code}",
            "content": f"Kullanıcı {user} tarafından mühür açıldı",
            "reference_doctype": "RFQ Quote",
            "reference_name": self.name
        }).insert(ignore_permissions=True)

    def create_revision(self):
        """Teklif revizyonu oluştur"""
        if self.status != "Submitted":
            frappe.throw(_("Sadece gönderilmiş teklifler revize edilebilir"))

        new_quote = frappe.copy_doc(self)
        new_quote.revision_number = self.revision_number + 1
        new_quote.previous_revision = self.name
        new_quote.status = "Draft"
        new_quote.submission_date = None
        new_quote.score = None
        new_quote.ranking = None
        new_quote.insert()

        # Eski teklifin durumunu güncelle
        self.status = "Withdrawn"
        self.save()

        return new_quote
```

#### E. Quote Item (Teklif Kalemi) Child Table

- [ ] `Quote Item` Child Table oluştur
- [ ] `rfq_item_name` Data field ekle (RFQ kalem adı - referans)
- [ ] `item_code` Data field ekle (Teklif edilen ürün kodu)
- [ ] `item_name` Data field ekle (Teklif edilen ürün adı)
- [ ] `item_description` Text field ekle (Açıklama)
- [ ] `is_alternative` Checkbox field ekle (Alternatif ürün mü)
- [ ] `alternative_reason` Text field ekle (Alternatif gerekçesi)
- [ ] `brand` Data field ekle (Marka)
- [ ] `model` Data field ekle (Model)
- [ ] `specifications` Text field ekle (Teknik özellikler)
- [ ] `quantity` Float field ekle (Teklif edilen miktar)
- [ ] `uom` Link field ekle (UOM'a)
- [ ] `unit_price` Currency field ekle (Birim fiyat)
- [ ] `discount_percent` Percent field ekle (İndirim oranı)
- [ ] `discount_amount` Currency field ekle (İndirim tutarı)
- [ ] `total_price` Currency field ekle (Toplam fiyat)
- [ ] `lead_time_days` Int field ekle (Temin süresi - gün)
- [ ] `stock_available` Float field ekle (Mevcut stok)
- [ ] `sample_available` Checkbox field ekle (Numune mevcut)
- [ ] `warranty_months` Int field ekle (Garanti - ay)
- [ ] `attachment` Attach field ekle (Ürün detay dokümanı)
- [ ] `notes` Small Text field ekle (Notlar)
- [ ] `sort_order` Int field ekle (Sıralama)

---

#### F. RFQ View Limit (Görüntüleme Limiti) DocType

Paket bazlı RFQ görüntüleme limitleri.

- [ ] `RFQ View Limit` DocType oluştur
- [ ] `plan` Link field ekle (Subscription Plan'a)
- [ ] `plan_name` Data field ekle (Read Only - fetch)
- [ ] `monthly_limit` Int field ekle (Aylık görüntüleme limiti - 0=sınırsız)
- [ ] `daily_limit` Int field ekle (Günlük limit - opsiyonel)
- [ ] `can_view_contact` Checkbox field ekle (İletişim bilgisi görüntüleyebilir)
- [ ] `can_view_sealed` Checkbox field ekle (Kapalı teklif detayı görebilir)
- [ ] `priority_access` Checkbox field ekle (Öncelikli erişim)
- [ ] `priority_hours` Int field ekle (Öncelikli erişim süresi - saat)
- [ ] `can_export` Checkbox field ekle (RFQ listesi export edebilir)
- [ ] `notification_priority` Select field ekle (Instant, Hourly, Daily)
- [ ] `enabled` Checkbox field ekle (Aktif/Pasif)
- [ ] `notes` Text field ekle (Notlar)

```python
# Paket bazlı RFQ görüntüleme limitleri örneği (fixtures)
rfq_view_limits = [
    {
        "plan": "Free",
        "monthly_limit": 10,
        "daily_limit": 3,
        "can_view_contact": False,
        "can_view_sealed": False,
        "priority_access": False,
        "notification_priority": "Daily"
    },
    {
        "plan": "Basic",
        "monthly_limit": 50,
        "daily_limit": 10,
        "can_view_contact": True,
        "can_view_sealed": False,
        "priority_access": False,
        "notification_priority": "Hourly"
    },
    {
        "plan": "Professional",
        "monthly_limit": 200,
        "daily_limit": 30,
        "can_view_contact": True,
        "can_view_sealed": True,
        "priority_access": True,
        "priority_hours": 24,
        "notification_priority": "Instant"
    },
    {
        "plan": "Enterprise",
        "monthly_limit": 0,  # Sınırsız
        "daily_limit": 0,
        "can_view_contact": True,
        "can_view_sealed": True,
        "priority_access": True,
        "priority_hours": 48,
        "notification_priority": "Instant"
    }
]
```

#### G. RFQ View Log (Görüntüleme Logu) DocType

RFQ görüntüleme kayıtları.

- [ ] `RFQ View Log` DocType oluştur
- [ ] `log_code` Data field ekle (Otomatik - RVL-XXXXX formatı)
- [ ] `rfq` Link field ekle (Marketplace RFQ'ya)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `view_date` Datetime field ekle (Görüntüleme tarihi)
- [ ] `view_type` Select field ekle (List View, Detail View, Download)
- [ ] `ip_address` Data field ekle (IP adresi)
- [ ] `user_agent` Data field ekle (Tarayıcı bilgisi)
- [ ] `session_id` Data field ekle (Oturum ID)
- [ ] `duration_seconds` Int field ekle (Sayfa kalma süresi)
- [ ] `quote_submitted` Checkbox field ekle (Teklif verildi mi)
- [ ] `plan_at_view` Data field ekle (Görüntüleme anındaki paket)

```python
class RFQViewLog(Document):
    def before_insert(self):
        self.log_code = f"RVL-{frappe.generate_hash(length=8).upper()}"
        self.view_date = now()
        self.capture_context()

    def capture_context(self):
        """Görüntüleme bağlamını kaydet"""
        self.ip_address = frappe.local.request_ip
        self.user_agent = frappe.request.headers.get("User-Agent", "")[:500]

        # Satıcının mevcut paketini kaydet
        seller = frappe.get_doc("Seller", self.seller)
        self.plan_at_view = seller.subscription_plan

    @staticmethod
    def log_view(rfq_name, seller_name, view_type="Detail View"):
        """RFQ görüntüleme logla"""
        log = frappe.get_doc({
            "doctype": "RFQ View Log",
            "rfq": rfq_name,
            "seller": seller_name,
            "view_type": view_type
        })
        log.insert(ignore_permissions=True)

        # RFQ view count güncelle
        frappe.db.set_value("Marketplace RFQ", rfq_name,
            "view_count", frappe.db.count("RFQ View Log", {"rfq": rfq_name}))

        return log
```

---

#### H. Wholesale Purchase Request (Toptan Satın Alma Talebi) DocType

Büyük miktarlı satın alma talepleri.

- [ ] `Wholesale Purchase Request` DocType oluştur
- [ ] `request_code` Data field ekle (Otomatik - WPR-XXXXX formatı)
- [ ] `request_title` Data field ekle (Talep başlığı)
- [ ] `buyer` Link field ekle (Buyer'a)
- [ ] `buyer_company` Link field ekle (Company'ye)
- [ ] `item` Link field ekle (Item'a - talep edilen ürün)
- [ ] `item_name` Data field ekle (Read Only - fetch)
- [ ] `category` Link field ekle (Category'ye)
- [ ] `status` Select field ekle (Draft, Active, Offers Received, Negotiating, Accepted, Completed, Cancelled, Expired)
- [ ] `quantity` Float field ekle (Talep edilen miktar)
- [ ] `uom` Link field ekle (UOM'a)
- [ ] `target_unit_price` Currency field ekle (Hedef birim fiyat)
- [ ] `max_unit_price` Currency field ekle (Maksimum birim fiyat)
- [ ] `currency` Link field ekle (Currency'ye)
- [ ] `description` Text field ekle (Talep açıklaması)
- [ ] `specifications` Text field ekle (Teknik şartname)
- [ ] `delivery_location` Data field ekle (Teslimat yeri)
- [ ] `delivery_deadline` Date field ekle (Teslimat tarihi)
- [ ] `offer_deadline` Datetime field ekle (Teklif son tarihi)
- [ ] `payment_terms` Select field ekle (Cash, Credit 30, Credit 60, Negotiable)
- [ ] `offers` Table field ekle (Wholesale Offer child table)
- [ ] `accepted_offer` Link field ekle (Wholesale Offer'a)
- [ ] `offers_received_count` Int field ekle (Alınan teklif sayısı)
- [ ] `is_recurring` Checkbox field ekle (Tekrarlayan talep)
- [ ] `recurrence_interval` Select field ekle (Weekly, Biweekly, Monthly, Quarterly)
- [ ] `next_recurrence_date` Date field ekle (Sonraki tekrar tarihi)
- [ ] `visibility` Select field ekle (Public, Category Only, Private)
- [ ] `min_seller_rating` Float field ekle (Minimum satıcı puanı)
- [ ] `notes` Text field ekle (Notlar)

---

#### I. Wholesale Offer (Toptan Teklif) DocType

Toptan taleplere verilen teklifler.

- [ ] `Wholesale Offer` DocType oluştur
- [ ] `offer_code` Data field ekle (Otomatik - WOF-XXXXX formatı)
- [ ] `purchase_request` Link field ekle (Wholesale Purchase Request'e)
- [ ] `seller` Link field ekle (Seller'a)
- [ ] `seller_company` Link field ekle (Company'ye)
- [ ] `status` Select field ekle (Draft, Submitted, Under Review, Accepted, Rejected, Withdrawn, Expired)
- [ ] `submission_date` Datetime field ekle (Gönderim tarihi)
- [ ] `validity_date` Date field ekle (Geçerlilik tarihi)
- [ ] `item` Link field ekle (Item'a - teklif edilen ürün)
- [ ] `is_alternative` Checkbox field ekle (Alternatif ürün mü)
- [ ] `quantity_available` Float field ekle (Mevcut stok)
- [ ] `min_order_quantity` Float field ekle (Minimum sipariş miktarı)
- [ ] `tiered_prices` Table field ekle (Tiered Price child table)
- [ ] `base_unit_price` Currency field ekle (Baz birim fiyat)
- [ ] `currency` Link field ekle (Currency'ye)
- [ ] `delivery_time_days` Int field ekle (Teslim süresi - gün)
- [ ] `delivery_terms` Select field ekle (Ex Works, FOB, CIF, DDP)
- [ ] `payment_terms` Select field ekle (Cash, Credit 30, Credit 60)
- [ ] `warranty_months` Int field ekle (Garanti süresi)
- [ ] `certifications` Data field ekle (Sertifikalar)
- [ ] `cover_letter` Text field ekle (Tanıtım yazısı)
- [ ] `attachments` Table field ekle (File Attachment child table)
- [ ] `score` Float field ekle (Değerlendirme puanı)
- [ ] `buyer_notes` Text field ekle (Alıcı notları)
- [ ] `rejection_reason` Text field ekle (Red gerekçesi)

#### J. Tiered Price (Kademeli Fiyat) Child Table

- [ ] `Tiered Price` Child Table oluştur
- [ ] `min_quantity` Float field ekle (Minimum miktar)
- [ ] `max_quantity` Float field ekle (Maksimum miktar - boş ise sınırsız)
- [ ] `unit_price` Currency field ekle (Birim fiyat)
- [ ] `discount_percent` Percent field ekle (İndirim oranı)
- [ ] `notes` Small Text field ekle (Notlar)
- [ ] `sort_order` Int field ekle (Sıralama)

```python
# Kademeli fiyatlandırma örneği
tiered_prices_example = [
    {"min_quantity": 1, "max_quantity": 99, "unit_price": 100, "discount_percent": 0},
    {"min_quantity": 100, "max_quantity": 499, "unit_price": 90, "discount_percent": 10},
    {"min_quantity": 500, "max_quantity": 999, "unit_price": 80, "discount_percent": 20},
    {"min_quantity": 1000, "max_quantity": None, "unit_price": 70, "discount_percent": 30}
]

def get_price_for_quantity(tiered_prices, quantity):
    """
    Miktara göre uygun fiyatı bul.
    Returns: (unit_price, discount_percent)
    """
    for tier in sorted(tiered_prices, key=lambda x: x.min_quantity, reverse=True):
        if quantity >= tier.min_quantity:
            if tier.max_quantity is None or quantity <= tier.max_quantity:
                return tier.unit_price, tier.discount_percent

    # Default - ilk kademe
    return tiered_prices[0].unit_price, tiered_prices[0].discount_percent
```

---

### 2. RFQ Yaşam Döngüsü Diyagramı

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        RFQ YAŞAM DÖNGÜSÜ (LIFECYCLE)                             │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  1. OLUŞTURMA (CREATE)                                                          │
│     ┌──────────────┐                                                           │
│     │    Alıcı     │ ──► RFQ oluştur ──► Kalemleri ekle ──► Status: Draft      │
│     └──────────────┘                                                           │
│            │                                                                    │
│            ▼                                                                    │
│  2. YAYIN (PUBLISH)                                                             │
│     ┌──────────────┐     ┌────────────────────────────────────────────┐        │
│     │    Alıcı     │ ──► │ RFQ tipi seç:                              │        │
│     └──────────────┘     │  • Open Bid - Herkese açık                 │        │
│            │             │  • Sealed Bid - Kapalı zarf                │        │
│            │             │  • Invited Only - Sadece davetli           │        │
│            │             └────────────────────────────────────────────┘        │
│            │                                                                    │
│            ▼                                                                    │
│     ┌──────────────────────────────────────────────────────────────────┐       │
│     │                    Status: Published                              │       │
│     │  • Uygun satıcılara bildirim gönderilir                          │       │
│     │  • RFQ listelerde görünür olur                                    │       │
│     │  • Görüntüleme limitleri aktif                                    │       │
│     └──────────────────────────────────────────────────────────────────┘       │
│            │                                                                    │
│            ▼                                                                    │
│  3. TEKLİF TOPLAMA (COLLECTING QUOTES)                                         │
│     ┌──────────────┐                                                           │
│     │   Satıcılar  │ ──► RFQ görüntüle ──► Teklif hazırla ──► Gönder           │
│     └──────────────┘                                                           │
│            │                                                                    │
│     ┌──────┴──────────────────────────────────────────────────────┐            │
│     │  Teklif alındığında:                                         │            │
│     │  • Open Bid: Alıcı teklifleri anında görebilir               │            │
│     │  • Sealed Bid: Teklifler süre dolana kadar kapalı            │            │
│     └─────────────────────────────────────────────────────────────┘            │
│            │                                                                    │
│            ▼                                                                    │
│  4. SÜRE DOLUMU / MANUEL KAPATMA                                               │
│     ┌──────────────┐                                                           │
│     │    Sistem    │ ──► quote_deadline geçti ──► Status: Under Review         │
│     └──────────────┘                                                           │
│            │                                                                    │
│            │     Sealed Bid için:                                               │
│            │     ┌─────────────────────────────────────────────────┐           │
│            │     │  • Tüm teklifler aynı anda açılır               │           │
│            │     │  • Açılma tarihi/saati loglanır                 │           │
│            │     │  • Alıcıya bildirim gönderilir                  │           │
│            │     └─────────────────────────────────────────────────┘           │
│            │                                                                    │
│            ▼                                                                    │
│  5. DEĞERLENDİRME (EVALUATION)                                                 │
│     ┌──────────────┐     ┌────────────────────────────────────────────┐        │
│     │    Alıcı     │ ──► │ Karşılaştırma araçları:                    │        │
│     └──────────────┘     │  • Yan yana fiyat karşılaştırma           │        │
│                          │  • Otomatik puanlama                       │        │
│                          │  • Teslimat süresi analizi                 │        │
│                          │  • Satıcı güvenilirlik skoru              │        │
│                          └────────────────────────────────────────────┘        │
│            │                                                                    │
│            ▼                                                                    │
│  6. İHALE (AWARD)                                                              │
│     ┌──────────────┐                                                           │
│     │    Alıcı     │ ──► Kazanan teklifi seç ──► Status: Awarded               │
│     └──────────────┘                                                           │
│            │                                                                    │
│     ┌──────┴──────────────────────────────────────────────────────┐            │
│     │  İhale sonrası:                                              │            │
│     │  • Kazanan satıcıya bildirim                                 │            │
│     │  • Diğer satıcılara red bildirimi                           │            │
│     │  • Sipariş oluşturma bağlantısı                             │            │
│     │  • İstatistikler güncellenir                                 │            │
│     └─────────────────────────────────────────────────────────────┘            │
│                                                                                 │
│  ALTERNATIF DURUMLAR:                                                          │
│  ────────────────────                                                          │
│  • Cancelled: Alıcı tarafından iptal                                           │
│  • Expired: Süre doldu, teklif yok veya değerlendirme yapılmadı                │
│  • No Quote: Süre doldu, hiç teklif alınmadı                                   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

### 3. Açık Teklif vs Kapalı Teklif Karşılaştırması

```
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                    AÇIK TEKLİF (OPEN BID) vs KAPALI TEKLİF (SEALED BID)               │
├───────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                       │
│  ┌─────────────────────────────────┐   ┌─────────────────────────────────┐           │
│  │       AÇIK TEKLİF (OPEN)        │   │     KAPALI TEKLİF (SEALED)      │           │
│  ├─────────────────────────────────┤   ├─────────────────────────────────┤           │
│  │                                 │   │                                 │           │
│  │  Görünürlük:                    │   │  Görünürlük:                    │           │
│  │  • Teklifler anında görünür     │   │  • Teklifler süre dolana        │           │
│  │  • Diğer satıcılar teklifleri   │   │    kadar gizli                  │           │
│  │    görebilir (opsiyonel)        │   │  • Hiçbir satıcı diğerinin      │           │
│  │                                 │   │    teklifini göremez            │           │
│  │  Avantajlar:                    │   │                                 │           │
│  │  ✓ Şeffaf rekabet              │   │  Avantajlar:                    │           │
│  │  ✓ Fiyat optimizasyonu         │   │  ✓ Adil rekabet                 │           │
│  │  ✓ Hızlı karar                 │   │  ✓ Gizlilik korunur             │           │
│  │  ✓ Revizyon imkanı             │   │  ✓ Manipülasyon önlenir         │           │
│  │                                 │   │  ✓ En iyi ilk teklif            │           │
│  │  Dezavantajlar:                 │   │                                 │           │
│  │  ✗ Fiyat manipülasyonu riski   │   │  Dezavantajlar:                 │           │
│  │  ✗ Son dakika savaşları        │   │  ✗ Revizyon zorluğu             │           │
│  │  ✗ Küçük satıcılar dezavantajlı│   │  ✗ Uzun değerlendirme süresi    │           │
│  │                                 │   │  ✗ İletişim kısıtlı             │           │
│  │  Kullanım Alanları:             │   │                                 │           │
│  │  • Standart ürünler             │   │  Kullanım Alanları:             │           │
│  │  • Hızlı kararlar               │   │  • Yüksek değerli ihaleler      │           │
│  │  • Düşük/orta değerli RFQ'lar   │   │  • Kamu ihaleleri               │           │
│  │                                 │   │  • Özel/gizli projeler          │           │
│  └─────────────────────────────────┘   └─────────────────────────────────┘           │
│                                                                                       │
│  ┌─────────────────────────────────────────────────────────────────────────┐         │
│  │                         SÜREÇ KARŞILAŞTIRMASI                           │         │
│  ├──────────────────┬──────────────────────┬──────────────────────────────┤         │
│  │     Aşama        │     Açık Teklif      │      Kapalı Teklif           │         │
│  ├──────────────────┼──────────────────────┼──────────────────────────────┤         │
│  │ Teklif Gönderme  │ Her an görülebilir   │ Şifreli/Mühürlü saklanır    │         │
│  │ Revizyon         │ Süre bitene kadar OK │ Genelde tek hak             │         │
│  │ Süre Dolumu      │ Anında değerlendirme │ Toplu mühür açılışı         │         │
│  │ Değerlendirme    │ Kademeli/anlık       │ Eşzamanlı başlar            │         │
│  │ Müzakere         │ Aktif mümkün         │ Sınırlı/yok                 │         │
│  │ Şeffaflık        │ Yüksek               │ Sonuçta tam                 │         │
│  └──────────────────┴──────────────────────┴──────────────────────────────┘         │
│                                                                                       │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

---

### 4. Teklif Karşılaştırma ve Puanlama Algoritması

```python
# tr_tradehub/rfq/quote_scoring.py
import frappe
from frappe import _
from frappe.utils import flt, cint
import json

class QuoteScoringEngine:
    """
    RFQ Teklif Puanlama ve Karşılaştırma Motoru.

    Teklifleri çeşitli kriterlere göre puanlar ve sıralar:
    - Fiyat (varsayılan ağırlık: %40)
    - Teslimat süresi (varsayılan ağırlık: %20)
    - Satıcı güvenilirliği (varsayılan ağırlık: %20)
    - Ödeme koşulları (varsayılan ağırlık: %10)
    - Garanti ve ek hizmetler (varsayılan ağırlık: %10)

    Puanlar 0-100 arasında normalize edilir.
    """

    DEFAULT_WEIGHTS = {
        "price": 40,
        "delivery": 20,
        "seller_reliability": 20,
        "payment_terms": 10,
        "warranty": 10
    }

    PAYMENT_TERMS_SCORES = {
        "Cash": 100,
        "Credit 30": 80,
        "Credit 60": 60,
        "Credit 90": 40,
        "Negotiable": 70
    }

    def __init__(self, rfq_name, weights=None):
        self.rfq = frappe.get_doc("Marketplace RFQ", rfq_name)
        self.weights = weights or self.DEFAULT_WEIGHTS
        self.quotes = []
        self.results = []

    def load_quotes(self):
        """RFQ'ya ait değerlendirilebilir teklifleri yükle"""
        filters = {
            "rfq": self.rfq.name,
            "status": ["in", ["Submitted", "Under Review"]]
        }

        # Sealed bid için mühür kontrolü
        if self.rfq.rfq_type == "Sealed Bid":
            filters["is_sealed"] = 0  # Sadece mührü açılmış teklifler

        self.quotes = frappe.get_all(
            "RFQ Quote",
            filters=filters,
            fields=["*"]
        )

        return self.quotes

    def calculate_scores(self):
        """
        Tüm teklifler için puan hesapla.
        Returns: List of (quote_name, score, breakdown)
        """
        if not self.quotes:
            self.load_quotes()

        if len(self.quotes) < 1:
            return []

        # Her kriter için min/max değerleri bul (normalizasyon için)
        self._calculate_normalization_ranges()

        results = []
        for quote in self.quotes:
            score, breakdown = self._score_quote(quote)
            results.append({
                "quote_name": quote.name,
                "quote_code": quote.quote_code,
                "seller": quote.seller,
                "total_score": round(score, 2),
                "breakdown": breakdown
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
        prices = [q.total_amount for q in self.quotes if q.total_amount]
        deliveries = [q.delivery_time_days for q in self.quotes if q.delivery_time_days]
        warranties = [q.warranty_months for q in self.quotes if q.warranty_months]

        self.ranges = {
            "price": {
                "min": min(prices) if prices else 0,
                "max": max(prices) if prices else 1
            },
            "delivery": {
                "min": min(deliveries) if deliveries else 0,
                "max": max(deliveries) if deliveries else 30
            },
            "warranty": {
                "min": min(warranties) if warranties else 0,
                "max": max(warranties) if warranties else 24
            }
        }

    def _score_quote(self, quote):
        """Tek bir teklifi puanla"""
        breakdown = {}

        # 1. Fiyat puanı (düşük = iyi)
        price_score = self._score_price(quote.total_amount)
        breakdown["price"] = {
            "raw_value": quote.total_amount,
            "score": price_score,
            "weight": self.weights["price"],
            "weighted_score": price_score * self.weights["price"] / 100
        }

        # 2. Teslimat süresi puanı (kısa = iyi)
        delivery_score = self._score_delivery(quote.delivery_time_days)
        breakdown["delivery"] = {
            "raw_value": quote.delivery_time_days,
            "score": delivery_score,
            "weight": self.weights["delivery"],
            "weighted_score": delivery_score * self.weights["delivery"] / 100
        }

        # 3. Satıcı güvenilirliği
        reliability_score = self._score_seller_reliability(quote.seller)
        breakdown["seller_reliability"] = {
            "raw_value": reliability_score,
            "score": reliability_score,
            "weight": self.weights["seller_reliability"],
            "weighted_score": reliability_score * self.weights["seller_reliability"] / 100
        }

        # 4. Ödeme koşulları
        payment_score = self._score_payment_terms(quote.payment_terms)
        breakdown["payment_terms"] = {
            "raw_value": quote.payment_terms,
            "score": payment_score,
            "weight": self.weights["payment_terms"],
            "weighted_score": payment_score * self.weights["payment_terms"] / 100
        }

        # 5. Garanti
        warranty_score = self._score_warranty(quote.warranty_months)
        breakdown["warranty"] = {
            "raw_value": quote.warranty_months,
            "score": warranty_score,
            "weight": self.weights["warranty"],
            "weighted_score": warranty_score * self.weights["warranty"] / 100
        }

        # Toplam ağırlıklı puan
        total_score = sum(item["weighted_score"] for item in breakdown.values())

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

        # Ters normalize (düşük = iyi)
        normalized = (max_price - price) / (max_price - min_price)
        return normalized * 100

    def _score_delivery(self, days):
        """
        Teslimat süresi puanlama (kısa süre = yüksek puan).
        """
        if not days:
            return 50  # Belirtilmemiş - orta puan

        min_days = self.ranges["delivery"]["min"]
        max_days = self.ranges["delivery"]["max"]

        if max_days == min_days:
            return 100

        # Ters normalize (kısa = iyi)
        normalized = (max_days - days) / (max_days - min_days)
        return max(0, normalized * 100)

    def _score_seller_reliability(self, seller_name):
        """
        Satıcı güvenilirlik puanı.
        Rating, işlem sayısı, KYC durumu, rozetler dikkate alınır.
        """
        seller = frappe.get_doc("Seller", seller_name)

        score = 0

        # Rating (0-5 -> 0-40 puan)
        rating = flt(seller.rating) or 0
        score += (rating / 5) * 40

        # İşlem sayısı (0-100+ -> 0-20 puan)
        transaction_count = cint(seller.total_transactions) or 0
        transaction_score = min(transaction_count / 100, 1) * 20
        score += transaction_score

        # KYC durumu (0 veya 20 puan)
        if seller.kyc_status == "Verified":
            score += 20

        # Rozetler (her rozet 5 puan, max 20)
        badge_count = frappe.db.count("Seller Badge", {"seller": seller_name})
        score += min(badge_count * 5, 20)

        return min(score, 100)

    def _score_payment_terms(self, terms):
        """Ödeme koşulları puanlama"""
        return self.PAYMENT_TERMS_SCORES.get(terms, 50)

    def _score_warranty(self, months):
        """
        Garanti süresi puanlama (uzun garanti = yüksek puan).
        """
        if not months:
            return 30  # Garanti yok - düşük puan

        min_warranty = self.ranges["warranty"]["min"]
        max_warranty = self.ranges["warranty"]["max"]

        if max_warranty == min_warranty:
            return 100

        # Normal normalize (uzun = iyi)
        normalized = (months - min_warranty) / (max_warranty - min_warranty)
        return normalized * 100

    def save_scores(self):
        """Hesaplanan puanları kaydet"""
        for result in self.results:
            frappe.db.set_value("RFQ Quote", result["quote_name"], {
                "score": result["total_score"],
                "score_breakdown": json.dumps(result["breakdown"]),
                "ranking": result["ranking"]
            })

        frappe.db.commit()

    def get_comparison_table(self):
        """
        Karşılaştırma tablosu için veri hazırla.
        Returns: dict with headers and rows
        """
        if not self.results:
            self.calculate_scores()

        headers = [
            "Sıra", "Teklif Kodu", "Satıcı", "Toplam Tutar",
            "Teslimat (gün)", "Ödeme", "Garanti (ay)", "Puan"
        ]

        rows = []
        for result in self.results:
            quote = frappe.get_doc("RFQ Quote", result["quote_name"])
            rows.append([
                result["ranking"],
                quote.quote_code,
                quote.seller_company or quote.seller,
                f"{quote.currency} {quote.total_amount:,.2f}",
                quote.delivery_time_days or "-",
                quote.payment_terms or "-",
                quote.warranty_months or "-",
                f"{result['total_score']:.1f}"
            ])

        return {
            "headers": headers,
            "rows": rows,
            "total_quotes": len(rows)
        }


# API Endpoints
@frappe.whitelist()
def calculate_quote_scores(rfq_name, weights=None):
    """
    RFQ tekliflerini puanla ve sırala.

    Args:
        rfq_name: Marketplace RFQ adı
        weights: Opsiyonel ağırlık dict'i

    Returns:
        dict: {results: [...], comparison_table: {...}}
    """
    if weights and isinstance(weights, str):
        weights = json.loads(weights)

    engine = QuoteScoringEngine(rfq_name, weights)
    results = engine.calculate_scores()
    engine.save_scores()

    return {
        "results": results,
        "comparison_table": engine.get_comparison_table()
    }


@frappe.whitelist()
def get_quote_comparison(rfq_name):
    """
    RFQ için teklif karşılaştırma tablosu getir.

    Args:
        rfq_name: Marketplace RFQ adı

    Returns:
        dict: Karşılaştırma tablosu verisi
    """
    engine = QuoteScoringEngine(rfq_name)
    engine.load_quotes()
    engine.calculate_scores()

    return engine.get_comparison_table()


@frappe.whitelist()
def award_quote(rfq_name, quote_name, notes=None):
    """
    Teklifi kazanan olarak işaretle ve RFQ'yu kapat.

    Args:
        rfq_name: Marketplace RFQ adı
        quote_name: Kazanan RFQ Quote adı
        notes: İhale notları

    Returns:
        dict: {success: bool, message: str}
    """
    rfq = frappe.get_doc("Marketplace RFQ", rfq_name)
    quote = frappe.get_doc("RFQ Quote", quote_name)

    # Validasyonlar
    if rfq.status == "Awarded":
        frappe.throw(_("Bu RFQ zaten ihale edilmiş"))

    if quote.rfq != rfq_name:
        frappe.throw(_("Teklif bu RFQ'ya ait değil"))

    if quote.status not in ["Submitted", "Under Review"]:
        frappe.throw(_("Bu teklif ihale edilemez. Durum: {0}").format(quote.status))

    # RFQ güncelle
    rfq.status = "Awarded"
    rfq.awarded_to = quote.seller
    rfq.awarded_quote = quote_name
    rfq.award_date = frappe.utils.now()
    rfq.award_notes = notes
    rfq.save()

    # Kazanan teklifi güncelle
    quote.status = "Accepted"
    quote.is_winner = 1
    quote.save()

    # Diğer teklifleri reddet
    other_quotes = frappe.get_all("RFQ Quote", filters={
        "rfq": rfq_name,
        "name": ["!=", quote_name],
        "status": ["in", ["Submitted", "Under Review"]]
    }, pluck="name")

    for other_quote in other_quotes:
        frappe.db.set_value("RFQ Quote", other_quote, {
            "status": "Rejected",
            "rejection_reason": "Başka bir teklif kabul edildi"
        })

    # Bildirimleri gönder
    send_award_notification(rfq, quote)
    send_rejection_notifications(rfq, other_quotes)

    return {
        "success": True,
        "message": _("Teklif başarıyla ihale edildi"),
        "awarded_to": quote.seller
    }


def send_award_notification(rfq, quote):
    """Kazanan satıcıya bildirim gönder"""
    seller = frappe.get_doc("Seller", quote.seller)

    frappe.sendmail(
        recipients=[seller.user],
        subject=_("Tebrikler! Teklifiniz Kabul Edildi - {0}").format(rfq.rfq_code),
        template="quote_accepted",
        args={
            "rfq_title": rfq.rfq_title,
            "rfq_code": rfq.rfq_code,
            "quote_code": quote.quote_code,
            "total_amount": f"{quote.currency} {quote.total_amount:,.2f}",
            "buyer_company": rfq.buyer_company
        }
    )


def send_rejection_notifications(rfq, quote_names):
    """Reddedilen satıcılara bildirim gönder"""
    for quote_name in quote_names:
        quote = frappe.get_doc("RFQ Quote", quote_name)
        seller = frappe.get_doc("Seller", quote.seller)

        frappe.sendmail(
            recipients=[seller.user],
            subject=_("RFQ Sonuçlandı - {0}").format(rfq.rfq_code),
            template="quote_rejected",
            args={
                "rfq_title": rfq.rfq_title,
                "rfq_code": rfq.rfq_code,
                "message": "Başka bir teklif kabul edildi. Katılımınız için teşekkür ederiz."
            }
        )
```

---

### 5. Paket Bazlı RFQ Limitleri Tablosu

| Paket | Aylık RFQ Görüntüleme | Günlük Limit | İletişim Bilgisi | Kapalı Teklif Detayı | Öncelikli Erişim | Bildirim |
|-------|----------------------|--------------|------------------|---------------------|------------------|----------|
| **Free** | 10 | 3 | ❌ | ❌ | ❌ | Günlük |
| **Basic** | 50 | 10 | ✅ | ❌ | ❌ | Saatlik |
| **Professional** | 200 | 30 | ✅ | ✅ | ✅ (24 saat) | Anlık |
| **Enterprise** | Sınırsız | Sınırsız | ✅ | ✅ | ✅ (48 saat) | Anlık |

---

### 6. Scheduled Jobs (Zamanlanmış Görevler)

```python
# tr_tradehub/hooks.py (excerpt - RFQ modülü)

scheduler_events = {
    "daily": [
        # Süresi dolan RFQ'ları kontrol et
        "tr_tradehub.rfq.scheduled.check_expired_rfqs",

        # Teklif süresi yaklaşan RFQ hatırlatmaları
        "tr_tradehub.rfq.scheduled.send_deadline_reminders",

        # Teklif süresi dolan teklifleri expire et
        "tr_tradehub.rfq.scheduled.expire_old_quotes"
    ],
    "hourly": [
        # Yeni RFQ bildirimleri (Basic paket)
        "tr_tradehub.rfq.scheduled.send_hourly_rfq_notifications"
    ],
    "cron": {
        # Her 15 dakikada - yeni RFQ bildirimleri (Professional/Enterprise)
        "*/15 * * * *": [
            "tr_tradehub.rfq.scheduled.send_instant_rfq_notifications"
        ],

        # Her gece 01:00 - RFQ istatistik raporu
        "0 1 * * *": [
            "tr_tradehub.rfq.scheduled.generate_daily_rfq_report"
        ],

        # Her Pazartesi 09:00 - haftalık RFQ özeti
        "0 9 * * 1": [
            "tr_tradehub.rfq.scheduled.send_weekly_rfq_summary"
        ]
    }
}


# Scheduled Job Implementations
# tr_tradehub/rfq/scheduled.py

def check_expired_rfqs():
    """
    Süresi dolan RFQ'ları kontrol et ve durumunu güncelle.
    """
    from frappe.utils import now, getdate

    # Teklif süresi dolmuş, hala Published/Collecting olan RFQ'lar
    expired_rfqs = frappe.get_all("Marketplace RFQ", filters={
        "status": ["in", ["Published", "Collecting Quotes"]],
        "quote_deadline": ["<", now()]
    }, pluck="name")

    for rfq_name in expired_rfqs:
        rfq = frappe.get_doc("Marketplace RFQ", rfq_name)

        # Teklif var mı kontrol et
        quote_count = frappe.db.count("RFQ Quote", {
            "rfq": rfq_name,
            "status": ["not in", ["Draft", "Withdrawn"]]
        })

        if quote_count > 0:
            rfq.status = "Under Review"

            # Sealed bid için mühürleri aç
            if rfq.rfq_type == "Sealed Bid":
                open_all_seals(rfq_name)
        else:
            rfq.status = "No Quote"

        rfq.save()

        # Alıcıya bildirim
        notify_rfq_deadline_passed(rfq, quote_count)

    return f"Processed {len(expired_rfqs)} expired RFQs"


def open_all_seals(rfq_name):
    """Tüm kapalı tekliflerin mührünü aç"""
    sealed_quotes = frappe.get_all("RFQ Quote", filters={
        "rfq": rfq_name,
        "is_sealed": 1
    }, pluck="name")

    for quote_name in sealed_quotes:
        frappe.db.set_value("RFQ Quote", quote_name, {
            "is_sealed": 0,
            "seal_opened_date": frappe.utils.now(),
            "seal_opened_by": "System"
        })

    # Log oluştur
    frappe.get_doc({
        "doctype": "Activity Log",
        "subject": f"RFQ {rfq_name} - Tüm mühürler açıldı",
        "content": f"{len(sealed_quotes)} teklif mührü sistem tarafından açıldı",
        "reference_doctype": "Marketplace RFQ",
        "reference_name": rfq_name
    }).insert(ignore_permissions=True)


def send_deadline_reminders():
    """Teklif süresi yaklaşan RFQ'lar için hatırlatma gönder"""
    from frappe.utils import add_days, today

    # 24 saat içinde süresi dolacak RFQ'lar
    approaching_rfqs = frappe.get_all("Marketplace RFQ", filters={
        "status": ["in", ["Published", "Collecting Quotes"]],
        "quote_deadline": ["between", [today(), add_days(today(), 1)]]
    }, fields=["name", "rfq_code", "rfq_title", "quote_deadline", "buyer"])

    for rfq in approaching_rfqs:
        # Henüz teklif vermemiş davetli satıcılara hatırlat
        pending_sellers = frappe.get_all("RFQ Invited Seller", filters={
            "parent": rfq.name,
            "quote_submitted": 0,
            "invitation_status": ["!=", "Declined"]
        }, pluck="seller")

        for seller_name in pending_sellers:
            seller = frappe.get_doc("Seller", seller_name)
            frappe.sendmail(
                recipients=[seller.user],
                subject=_("Son 24 Saat! RFQ Teklif Süresi Doluyor - {0}").format(rfq.rfq_code),
                template="rfq_deadline_reminder",
                args={
                    "rfq_title": rfq.rfq_title,
                    "rfq_code": rfq.rfq_code,
                    "deadline": rfq.quote_deadline
                }
            )

    return f"Sent reminders for {len(approaching_rfqs)} RFQs"


def send_instant_rfq_notifications():
    """Premium satıcılara anlık RFQ bildirimleri"""
    from frappe.utils import add_to_date, now

    # Son 15 dakikada yayınlanan RFQ'lar
    recent_rfqs = frappe.get_all("Marketplace RFQ", filters={
        "status": "Published",
        "published_date": [">=", add_to_date(now(), minutes=-15)],
        "visibility": ["in", ["Public", "Category Sellers"]]
    }, fields=["name", "rfq_code", "rfq_title", "category", "total_quantity", "quote_deadline"])

    if not recent_rfqs:
        return "No new RFQs"

    # Premium (Professional/Enterprise) satıcıları bul
    premium_sellers = frappe.get_all("Seller", filters={
        "status": "Active",
        "subscription_plan": ["in", ["Professional", "Enterprise"]]
    }, fields=["name", "user", "categories"])

    notifications_sent = 0

    for rfq in recent_rfqs:
        for seller in premium_sellers:
            # Kategori eşleşmesi kontrolü
            if rfq.category in (seller.categories or []):
                frappe.sendmail(
                    recipients=[seller.user],
                    subject=_("Yeni RFQ: {0}").format(rfq.rfq_title),
                    template="new_rfq_notification",
                    args={
                        "rfq_title": rfq.rfq_title,
                        "rfq_code": rfq.rfq_code,
                        "quantity": rfq.total_quantity,
                        "deadline": rfq.quote_deadline,
                        "rfq_url": f"/rfq/{rfq.name}"
                    }
                )
                notifications_sent += 1

    return f"Sent {notifications_sent} instant notifications"


def generate_daily_rfq_report():
    """Günlük RFQ aktivite raporu"""
    from frappe.utils import today, add_days

    yesterday = add_days(today(), -1)

    stats = {
        "new_rfqs": frappe.db.count("Marketplace RFQ", {
            "creation": [">=", yesterday],
            "creation": ["<", today()]
        }),
        "quotes_submitted": frappe.db.count("RFQ Quote", {
            "submission_date": [">=", yesterday],
            "submission_date": ["<", today()]
        }),
        "rfqs_awarded": frappe.db.count("Marketplace RFQ", {
            "award_date": [">=", yesterday],
            "award_date": ["<", today()]
        }),
        "total_active_rfqs": frappe.db.count("Marketplace RFQ", {
            "status": ["in", ["Published", "Collecting Quotes"]]
        })
    }

    # Admin'lere rapor gönder
    admins = frappe.get_all("User", filters={
        "role": "RFQ Manager"
    }, pluck="email")

    if admins:
        frappe.sendmail(
            recipients=admins,
            subject=_("Günlük RFQ Raporu - {0}").format(yesterday),
            template="daily_rfq_report",
            args=stats
        )

    return stats
```

---

## Kabul Kriterleri

### Fonksiyonel Gereksinimler

| # | Kriter | Test Yöntemi | Beklenen Sonuç |
|---|--------|--------------|----------------|
| 1 | RFQ oluşturulabilmeli (Open/Sealed/Invited) | Form testi | 3 tip RFQ başarıyla oluşturulmalı |
| 2 | RFQ kalemleri eklenebilmeli | Form testi | Çoklu kalem desteği çalışmalı |
| 3 | Satıcı davet edilebilmeli | Manuel test | Davet listesi ve bildirim çalışmalı |
| 4 | Satıcı RFQ görüntüleyebilmeli (limit dahilinde) | API testi | Paket limiti uygulanmalı |
| 5 | Satıcı teklif verebilmeli | Form/API testi | Teklif başarıyla kaydedilmeli |
| 6 | Sealed Bid mühürü süre dolmadan açılmamalı | Güvenlik testi | Erken açılma engellemeli |
| 7 | Teklif puanlama algoritması çalışmalı | Unit test | Puanlar 0-100 arasında, sıralama doğru |
| 8 | Teklif karşılaştırma tablosu görüntülenebilmeli | UI testi | Yan yana karşılaştırma çalışmalı |
| 9 | Teklif ihale edilebilmeli | Manuel test | Kazanan işaretlenmeli, bildirimler gitmeli |
| 10 | Toptan satın alma talebi oluşturulabilmeli | Form testi | Wholesale Purchase Request çalışmalı |
| 11 | Kademeli fiyatlandırma desteklenmeli | Form testi | Tiered Price doğru hesaplanmalı |
| 12 | Süre dolan RFQ'lar otomatik kapatılmalı | Scheduler testi | Günlük job çalışmalı |
| 13 | RFQ bildirimleri paket bazlı gönderilmeli | Integration testi | Anlık/saatlik/günlük ayrımı çalışmalı |

### Teknik Gereksinimler

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Tüm 11 DocType oluşturulmalı | `bench --site [site] list-doctypes tr_tradehub` |
| 2 | RFQ View Limit fixtures yüklenmeli | Admin panel kontrolü |
| 3 | Scheduled job'lar çalışmalı | `bench --site [site] scheduler` |
| 4 | API endpoint'ler erişilebilir olmalı | Postman/curl testi |
| 5 | Role'ler tanımlı olmalı | Role Permission Manager |
| 6 | Email şablonları oluşturulmalı | Email Template listesi |

### Güvenlik Gereksinimleri

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Sealed Bid teklifleri süre dolmadan görülememeli | Permission testi |
| 2 | RFQ görüntüleme limitleri uygulanmalı | API testi |
| 3 | Invited Only RFQ sadece davetliler görebilmeli | Permission testi |
| 4 | Teklif sadece sahibi tarafından düzenlenebilmeli | Permission testi |
| 5 | İhale sonuçları sadece yetkililere görünmeli | Role Permission testi |

---

## Notlar

### Entegrasyon Notları

1. **Sipariş Oluşturma**: İhale edilen tekliften sipariş oluşturma için 010-order-management.md ile entegrasyon gerekli.

2. **Mesajlaşma**: RFQ/Quote bazlı mesajlaşma için ayrı mesajlaşma modülü ile entegrasyon planlanmalı.

3. **E-Posta Şablonları**: Tüm bildirim şablonları oluşturulmalı:
   - new_rfq_notification
   - rfq_deadline_reminder
   - quote_accepted
   - quote_rejected
   - daily_rfq_report

### Performans Notları

1. **RFQ Listesi Cache**: Sık erişilen RFQ listeleri Redis'te cache'lenebilir.

2. **Puan Hesaplama**: Büyük RFQ'larda (50+ teklif) puan hesaplama background job olarak çalıştırılabilir.

3. **View Log**: Yüksek hacimli loglama için partitioning düşünülmeli.

### İş Kuralları

1. **Teklif Revizyonu**: Açık tekliflerde süre bitene kadar revizyon yapılabilir. Kapalı tekliflerde revizyon sınırlı.

2. **Minimum Teklif**: RFQ en az 1 teklif almadan ihale edilemez.

3. **Otomatik Uzatma**: Teklif sayısı yetersizse süre uzatma önerilmeli.

4. **İptal Kuralları**: Teklif alındıktan sonra iptal için gerekçe zorunlu.

---

## API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/api/method/tr_tradehub.rfq.api.create_rfq` | POST | Yeni RFQ oluştur |
| `/api/method/tr_tradehub.rfq.api.publish_rfq` | POST | RFQ yayınla |
| `/api/method/tr_tradehub.rfq.api.get_rfq_list` | GET | RFQ listesi (filtreleme destekli) |
| `/api/method/tr_tradehub.rfq.api.get_rfq_detail` | GET | RFQ detayı (görüntüleme logu ile) |
| `/api/method/tr_tradehub.rfq.api.invite_seller` | POST | Satıcı davet et |
| `/api/method/tr_tradehub.rfq.api.submit_quote` | POST | Teklif gönder |
| `/api/method/tr_tradehub.rfq.api.revise_quote` | POST | Teklif revize et |
| `/api/method/tr_tradehub.rfq.api.withdraw_quote` | POST | Teklifi geri çek |
| `/api/method/tr_tradehub.rfq.quote_scoring.calculate_quote_scores` | POST | Teklifleri puanla |
| `/api/method/tr_tradehub.rfq.quote_scoring.get_quote_comparison` | GET | Karşılaştırma tablosu |
| `/api/method/tr_tradehub.rfq.quote_scoring.award_quote` | POST | Teklif ihale et |

---

*Döküman Versiyonu: 1.0*
*Son Güncelleme: 2026-02-01*
*Modül: RFQ & B2B (016)*
