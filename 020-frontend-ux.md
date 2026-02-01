# 020 - Frontend & UX (Ön Yüz ve Kullanıcı Deneyimi)

## Özet

Bu modül TR-TradeHub platformu için dinamik filtre sistemi, hedef segment yönetimi, SEO optimizasyonları, PWA desteği, form özelleştirmeleri ve kullanıcı arayüzü bileşenlerini tanımlar. Kullanıcı deneyimini optimize eden ve arama motoru görünürlüğünü artıran kritik frontend altyapısını kapsar.

**Modül Önceliği:** Düşük (Low)
**Karmaşıklık:** Standart (Standard)
**Tahmini DocType Sayısı:** 9

## Bağlam ve Bağımlılıklar

### Bağımlılıklar (Dependencies)

| Bağımlılık | Dosya | Açıklama |
|------------|-------|----------|
| User | Frappe Core | Kullanıcı kimlik doğrulama ve tercihleri |
| Category | 004-catalog-categories.md | Kategori bazlı filtre yapılandırması |
| Item | 005-catalog-listing-sku.md | Ürün listeleme ve filtreleme |
| Seller | 009-seller-management.md | Satıcı profil sayfaları |
| Brand | 017-buybox-brand.md | Marka sayfaları ve filtreleri |
| Website Settings | Frappe Core | Site genel ayarları |

### İlişkili Modüller

- **004-catalog-categories.md**: Kategori hiyerarşisi ve filtre yapısı
- **005-catalog-listing-sku.md**: Ürün listeleme sayfaları
- **006-search-discovery.md**: Arama ve keşif UX bileşenleri
- **009-seller-management.md**: Satıcı vitrin sayfaları
- **017-buybox-brand.md**: BuyBox UI bileşenleri ve marka sayfaları

## Kapsam

### Bu Modül Kapsar

- [x] Dinamik filtre konfigürasyonu
- [x] Filtre jeneratör motoru
- [x] Hedef segment tanımları
- [x] SEO meta tag yönetimi
- [x] JSON-LD yapısal veri şablonları
- [x] PWA manifest ve service worker
- [x] Form özelleştirme sistemi
- [x] DocType kullanım kılavuzları
- [x] JSON field editör widget'ı
- [x] Liste görünümü şablonları
- [x] Filtre paneli UX bileşenleri
- [x] Responsive tasarım kuralları
- [x] Performans optimizasyonları

### Kapsam Dışı

- Arama algoritması (006-search-discovery.md)
- Ödeme sayfası UI (012-payments-finance.md)
- Admin dashboard (ayrı modül)
- Mobil uygulama (native app)

---

## Teknik Detaylar

### 1. DocType Tanımları

#### A. Filter Config (Filtre Yapılandırması) DocType

Kategori bazlı dinamik filtre tanımları.

- [ ] `Filter Config` DocType oluştur
- [ ] `config_code` Data field ekle (Otomatik - FLT-XXXXX formatı)
- [ ] `config_name` Data field ekle (Yapılandırma adı)
- [ ] `category` Link field ekle (Category'ye)
- [ ] `category_path` Data field ekle (Read Only - kategori yolu)
- [ ] `status` Select field ekle (Draft, Active, Inactive)
- [ ] `inherit_from_parent` Checkbox field ekle (Üst kategoriden miras al)
- [ ] `filter_type` Select field ekle (Faceted, Range, Boolean, Custom)
- [ ] `priority` Int field ekle (Görüntüleme sırası - düşük=önce)
- [ ] `is_default` Checkbox field ekle (Varsayılan filtre seti mi)
- [ ] `filters` Table field ekle (Filter Option child table)
- [ ] `display_settings` JSON field ekle (Görüntüleme ayarları)
- [ ] `cache_ttl` Int field ekle (Cache süresi - saniye, varsayılan 3600)
- [ ] `requires_login` Checkbox field ekle (Giriş gerektirir mi)
- [ ] `applicable_segments` Table MultiSelect field ekle (Target Segment'e)
- [ ] `created_by` Link field ekle (User'a - oluşturan)
- [ ] `notes` Text field ekle (Notlar)

```python
# Filter Config Controller örneği
class FilterConfig(Document):
    def before_insert(self):
        self.config_code = f"FLT-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_category()
        self.validate_filter_options()
        self.set_category_path()

    def validate_category(self):
        """Kategori validasyonu"""
        if not self.category:
            frappe.throw(_("Kategori seçimi zorunludur"))

        # Aktif kategori kontrolü
        category_status = frappe.db.get_value("Category", self.category, "status")
        if category_status != "Active":
            frappe.throw(_("Seçilen kategori aktif değil"))

    def validate_filter_options(self):
        """Filtre seçenekleri validasyonu"""
        if not self.filters:
            frappe.throw(_("En az bir filtre seçeneği tanımlanmalıdır"))

        # Duplike field kontrolü
        fields = [f.field_name for f in self.filters]
        if len(fields) != len(set(fields)):
            frappe.throw(_("Aynı alan için birden fazla filtre tanımlanamaz"))

    def set_category_path(self):
        """Kategori yolunu hesapla"""
        path_parts = []
        current = self.category

        while current:
            cat = frappe.get_doc("Category", current)
            path_parts.insert(0, cat.category_name)
            current = cat.parent_category

        self.category_path = " > ".join(path_parts)

    def on_update(self):
        self.clear_filter_cache()

    def clear_filter_cache(self):
        """Filtre cache'ini temizle"""
        cache_key = f"filter_config:{self.category}"
        frappe.cache().delete_value(cache_key)

    @staticmethod
    def get_filters_for_category(category_name, user_segment=None):
        """
        Kategori için aktif filtreleri getir.
        Returns: list of filter definitions
        """
        cache_key = f"filter_config:{category_name}:{user_segment or 'default'}"
        cached = frappe.cache().get_value(cache_key)

        if cached:
            return cached

        # Kategori hiyerarşisinde filtre ara
        filters = []
        current_category = category_name

        while current_category:
            config = frappe.db.get_value("Filter Config", {
                "category": current_category,
                "status": "Active"
            }, "name")

            if config:
                config_doc = frappe.get_doc("Filter Config", config)

                # Segment kontrolü
                if user_segment and config_doc.applicable_segments:
                    applicable = [s.target_segment for s in config_doc.applicable_segments]
                    if user_segment not in applicable:
                        continue

                filters = config_doc.get_filter_definitions()
                break

            # Üst kategoriye git
            current_category = frappe.db.get_value("Category", current_category, "parent_category")

        # Cache'e kaydet
        ttl = frappe.db.get_value("Filter Config", config, "cache_ttl") if config else 3600
        frappe.cache().set_value(cache_key, filters, expires_in_sec=ttl)

        return filters

    def get_filter_definitions(self):
        """Filtre tanımlarını döndür"""
        definitions = []

        for f in self.filters:
            definition = {
                "field": f.field_name,
                "label": f.display_label,
                "type": f.filter_type,
                "options": f.get_options() if f.filter_type == "Select" else None,
                "range": {
                    "min": f.range_min,
                    "max": f.range_max,
                    "step": f.range_step
                } if f.filter_type == "Range" else None,
                "is_multi": f.allow_multiple,
                "collapsed": f.collapsed_by_default,
                "show_count": f.show_option_count
            }
            definitions.append(definition)

        return definitions
```

#### B. Filter Option (Filtre Seçeneği) Child Table

- [ ] `Filter Option` Child Table oluştur
- [ ] `field_name` Data field ekle (Alan adı - item.brand, item.price vb.)
- [ ] `display_label` Data field ekle (Görüntüleme etiketi)
- [ ] `display_label_en` Data field ekle (İngilizce etiket)
- [ ] `filter_type` Select field ekle (Select, Range, Boolean, Date, Text)
- [ ] `data_source` Select field ekle (DocType Field, Custom Query, Static Values)
- [ ] `source_doctype` Link field ekle (DocType'a - data_source=DocType Field için)
- [ ] `source_field` Data field ekle (Kaynak alan adı)
- [ ] `custom_query` Code field ekle (SQL sorgusu - data_source=Custom Query için)
- [ ] `static_options` JSON field ekle (Sabit seçenekler - data_source=Static Values için)
- [ ] `range_min` Float field ekle (Range minimum değeri)
- [ ] `range_max` Float field ekle (Range maksimum değeri)
- [ ] `range_step` Float field ekle (Range adım değeri)
- [ ] `allow_multiple` Checkbox field ekle (Çoklu seçim izni)
- [ ] `collapsed_by_default` Checkbox field ekle (Varsayılan kapalı)
- [ ] `show_option_count` Checkbox field ekle (Seçenek sayısını göster)
- [ ] `sort_order` Int field ekle (Sıralama)
- [ ] `is_visible` Checkbox field ekle (Görünür mü - varsayılan: evet)

```python
# Filter Option methods
def get_options(self):
    """Filtre seçeneklerini getir"""
    if self.data_source == "Static Values":
        return json.loads(self.static_options or "[]")

    elif self.data_source == "DocType Field":
        # DocType'tan distinct değerleri al
        values = frappe.db.sql("""
            SELECT DISTINCT {field}
            FROM `tab{doctype}`
            WHERE {field} IS NOT NULL AND {field} != ''
            ORDER BY {field}
            LIMIT 100
        """.format(
            field=self.source_field,
            doctype=self.source_doctype
        ), as_list=True)

        return [v[0] for v in values]

    elif self.data_source == "Custom Query":
        # Güvenli sorgu çalıştır
        try:
            values = frappe.db.sql(self.custom_query, as_list=True)
            return [v[0] for v in values]
        except Exception as e:
            frappe.log_error(f"Filter query error: {str(e)}")
            return []

    return []
```

---

#### C. Target Segment (Hedef Segment) DocType

Kullanıcı segmentasyonu için hedef kitle tanımları.

- [ ] `Target Segment` DocType oluştur
- [ ] `segment_code` Data field ekle (Otomatik - SEG-XXXXX formatı)
- [ ] `segment_name` Data field ekle (Segment adı)
- [ ] `segment_name_en` Data field ekle (İngilizce ad)
- [ ] `description` Text field ekle (Açıklama)
- [ ] `segment_type` Select field ekle (User Type, Behavior, Geographic, Custom)
- [ ] `status` Select field ekle (Active, Inactive)
- [ ] `priority` Int field ekle (Öncelik sırası)
- [ ] `conditions` JSON field ekle (Segment koşulları)
- [ ] `user_types` MultiSelect field ekle (Seller, Buyer, Guest, Admin)
- [ ] `min_order_count` Int field ekle (Minimum sipariş sayısı)
- [ ] `max_order_count` Int field ekle (Maksimum sipariş sayısı)
- [ ] `min_total_spent` Currency field ekle (Minimum harcama)
- [ ] `max_total_spent` Currency field ekle (Maksimum harcama)
- [ ] `registration_days_min` Int field ekle (Minimum kayıt günü)
- [ ] `registration_days_max` Int field ekle (Maksimum kayıt günü)
- [ ] `cities` Table MultiSelect field ekle (Şehir listesi)
- [ ] `regions` Table MultiSelect field ekle (Bölge listesi)
- [ ] `categories_of_interest` Table MultiSelect field ekle (İlgi alanı kategorileri)
- [ ] `custom_function` Data field ekle (Özel değerlendirme fonksiyonu)
- [ ] `cache_ttl` Int field ekle (Cache süresi - saniye)
- [ ] `notes` Text field ekle (Notlar)

```python
# Target Segment Controller
class TargetSegment(Document):
    def before_insert(self):
        self.segment_code = f"SEG-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_conditions()

    def validate_conditions(self):
        """Koşul validasyonu"""
        if self.segment_type == "Custom" and not self.custom_function:
            frappe.throw(_("Custom segment için değerlendirme fonksiyonu gereklidir"))

    def evaluate_user(self, user):
        """
        Kullanıcının bu segmente ait olup olmadığını değerlendir.
        Returns: bool
        """
        # User type kontrolü
        if self.user_types:
            user_type = self.get_user_type(user)
            if user_type not in self.user_types:
                return False

        # Sipariş sayısı kontrolü
        if self.min_order_count or self.max_order_count:
            order_count = self.get_order_count(user)
            if self.min_order_count and order_count < self.min_order_count:
                return False
            if self.max_order_count and order_count > self.max_order_count:
                return False

        # Harcama kontrolü
        if self.min_total_spent or self.max_total_spent:
            total_spent = self.get_total_spent(user)
            if self.min_total_spent and total_spent < self.min_total_spent:
                return False
            if self.max_total_spent and total_spent > self.max_total_spent:
                return False

        # Kayıt süresi kontrolü
        if self.registration_days_min or self.registration_days_max:
            reg_days = self.get_registration_days(user)
            if self.registration_days_min and reg_days < self.registration_days_min:
                return False
            if self.registration_days_max and reg_days > self.registration_days_max:
                return False

        # Coğrafi kontrol
        if self.cities or self.regions:
            if not self.check_geographic(user):
                return False

        # Custom fonksiyon
        if self.custom_function:
            return self.evaluate_custom(user)

        return True

    def get_user_type(self, user):
        """Kullanıcı tipini belirle"""
        if frappe.db.exists("Seller", {"user": user}):
            return "Seller"
        elif frappe.db.exists("Buyer", {"user": user}):
            return "Buyer"
        elif user == "Guest":
            return "Guest"
        return "User"

    def get_order_count(self, user):
        """Kullanıcının sipariş sayısını getir"""
        return frappe.db.count("Sales Order", {"owner": user, "docstatus": 1})

    def get_total_spent(self, user):
        """Kullanıcının toplam harcamasını getir"""
        result = frappe.db.sql("""
            SELECT COALESCE(SUM(grand_total), 0)
            FROM `tabSales Order`
            WHERE owner = %s AND docstatus = 1
        """, user)
        return result[0][0] if result else 0

    def get_registration_days(self, user):
        """Kullanıcının kayıt gün sayısını getir"""
        creation = frappe.db.get_value("User", user, "creation")
        if creation:
            return date_diff(today(), creation)
        return 0

    @staticmethod
    def get_user_segments(user):
        """
        Kullanıcının dahil olduğu tüm segmentleri getir.
        Returns: list of segment names
        """
        cache_key = f"user_segments:{user}"
        cached = frappe.cache().get_value(cache_key)

        if cached:
            return cached

        segments = []
        all_segments = frappe.get_all("Target Segment", filters={"status": "Active"}, order_by="priority")

        for seg in all_segments:
            segment_doc = frappe.get_doc("Target Segment", seg.name)
            if segment_doc.evaluate_user(user):
                segments.append(seg.name)

        # Cache (5 dakika)
        frappe.cache().set_value(cache_key, segments, expires_in_sec=300)

        return segments
```

---

#### D. SEO Settings (SEO Ayarları) DocType

Sayfa bazlı SEO meta tag ve yapısal veri yönetimi.

- [ ] `SEO Settings` DocType oluştur
- [ ] `seo_code` Data field ekle (Otomatik - SEO-XXXXX formatı)
- [ ] `page_type` Select field ekle (Category, Product, Seller, Brand, Static, Custom)
- [ ] `reference_doctype` Link field ekle (DocType'a - opsiyonel)
- [ ] `reference_name` Dynamic Link field ekle (İlgili kayıt)
- [ ] `url_pattern` Data field ekle (URL pattern - /category/{slug})
- [ ] `status` Select field ekle (Active, Inactive)
- [ ] `meta_title` Data field ekle (Sayfa başlığı - max 60 karakter)
- [ ] `meta_title_template` Data field ekle (Başlık şablonu - {category_name} | TR TradeHub)
- [ ] `meta_description` Text field ekle (Meta açıklama - max 160 karakter)
- [ ] `meta_description_template` Text field ekle (Açıklama şablonu)
- [ ] `meta_keywords` Data field ekle (Anahtar kelimeler - virgülle ayrılmış)
- [ ] `canonical_url` Data field ekle (Canonical URL)
- [ ] `og_title` Data field ekle (Open Graph başlık)
- [ ] `og_description` Text field ekle (Open Graph açıklama)
- [ ] `og_image` Attach Image field ekle (Open Graph görseli)
- [ ] `og_type` Select field ekle (website, product, article, profile)
- [ ] `twitter_card` Select field ekle (summary, summary_large_image, product)
- [ ] `json_ld_type` Select field ekle (Product, Organization, BreadcrumbList, WebPage, ItemList, LocalBusiness)
- [ ] `json_ld_template` Code field ekle (JSON-LD şablonu)
- [ ] `robots` Select field ekle (index follow, noindex follow, index nofollow, noindex nofollow)
- [ ] `hreflang_tags` JSON field ekle (Çoklu dil URL'leri)
- [ ] `additional_meta` JSON field ekle (Ek meta taglar)
- [ ] `priority` Float field ekle (Sitemap önceliği - 0.0-1.0)
- [ ] `changefreq` Select field ekle (always, hourly, daily, weekly, monthly, yearly, never)
- [ ] `notes` Text field ekle (Notlar)

```python
# SEO Settings Controller
class SEOSettings(Document):
    def before_insert(self):
        self.seo_code = f"SEO-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_meta_lengths()
        self.validate_json_ld()

    def validate_meta_lengths(self):
        """Meta tag uzunluk kontrolü"""
        if self.meta_title and len(self.meta_title) > 60:
            frappe.msgprint(_("Meta başlık 60 karakteri aşıyor, kırpılabilir"), alert=True)

        if self.meta_description and len(self.meta_description) > 160:
            frappe.msgprint(_("Meta açıklama 160 karakteri aşıyor, kırpılabilir"), alert=True)

    def validate_json_ld(self):
        """JSON-LD validasyonu"""
        if self.json_ld_template:
            try:
                json.loads(self.json_ld_template)
            except json.JSONDecodeError:
                frappe.throw(_("JSON-LD şablonu geçersiz JSON formatında"))

    def render_meta_tags(self, context=None):
        """
        Meta tagları render et.
        Returns: dict with all meta tags
        """
        context = context or {}

        # Başlık render
        title = self.meta_title or self.render_template(self.meta_title_template, context)

        # Açıklama render
        description = self.meta_description or self.render_template(self.meta_description_template, context)

        return {
            "title": title,
            "description": description,
            "keywords": self.meta_keywords,
            "canonical": self.canonical_url or context.get("current_url"),
            "robots": self.robots or "index, follow",
            "og": {
                "title": self.og_title or title,
                "description": self.og_description or description,
                "image": self.og_image,
                "type": self.og_type or "website",
                "url": context.get("current_url")
            },
            "twitter": {
                "card": self.twitter_card or "summary",
                "title": self.og_title or title,
                "description": self.og_description or description,
                "image": self.og_image
            },
            "hreflang": json.loads(self.hreflang_tags or "{}"),
            "additional": json.loads(self.additional_meta or "{}")
        }

    def render_json_ld(self, context=None):
        """
        JSON-LD yapısal veriyi render et.
        Returns: JSON string
        """
        if not self.json_ld_template:
            return self.get_default_json_ld(context)

        template = self.json_ld_template
        context = context or {}

        # Jinja template olarak render et
        try:
            from jinja2 import Template
            t = Template(template)
            rendered = t.render(**context)
            return rendered
        except Exception as e:
            frappe.log_error(f"JSON-LD render error: {str(e)}")
            return "{}"

    def get_default_json_ld(self, context):
        """Varsayılan JSON-LD şablonları"""
        defaults = {
            "Product": self.get_product_json_ld,
            "Organization": self.get_organization_json_ld,
            "BreadcrumbList": self.get_breadcrumb_json_ld,
            "ItemList": self.get_itemlist_json_ld
        }

        if self.json_ld_type in defaults:
            return json.dumps(defaults[self.json_ld_type](context), ensure_ascii=False)

        return "{}"

    def render_template(self, template, context):
        """Şablon render et"""
        if not template:
            return ""

        try:
            from jinja2 import Template
            t = Template(template)
            return t.render(**context)
        except:
            return template

    @staticmethod
    def get_product_json_ld(context):
        """Ürün JSON-LD şablonu"""
        return {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": context.get("product_name", ""),
            "description": context.get("product_description", ""),
            "image": context.get("product_image", ""),
            "sku": context.get("sku", ""),
            "brand": {
                "@type": "Brand",
                "name": context.get("brand_name", "")
            },
            "offers": {
                "@type": "Offer",
                "price": context.get("price", ""),
                "priceCurrency": "TRY",
                "availability": "https://schema.org/InStock" if context.get("in_stock") else "https://schema.org/OutOfStock",
                "seller": {
                    "@type": "Organization",
                    "name": context.get("seller_name", "")
                }
            },
            "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": context.get("rating", ""),
                "reviewCount": context.get("review_count", "")
            } if context.get("rating") else None
        }

    @staticmethod
    def get_organization_json_ld(context):
        """Organizasyon JSON-LD şablonu"""
        return {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "TR TradeHub",
            "url": context.get("site_url", "https://trtradehub.com"),
            "logo": context.get("logo_url", ""),
            "contactPoint": {
                "@type": "ContactPoint",
                "telephone": context.get("phone", ""),
                "contactType": "customer service",
                "availableLanguage": ["Turkish", "English"]
            },
            "sameAs": context.get("social_links", [])
        }

    @staticmethod
    def get_breadcrumb_json_ld(context):
        """Breadcrumb JSON-LD şablonu"""
        items = []
        for i, crumb in enumerate(context.get("breadcrumbs", []), 1):
            items.append({
                "@type": "ListItem",
                "position": i,
                "name": crumb.get("name", ""),
                "item": crumb.get("url", "")
            })

        return {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": items
        }

    @staticmethod
    def get_itemlist_json_ld(context):
        """ItemList JSON-LD şablonu (kategori sayfaları için)"""
        items = []
        for i, item in enumerate(context.get("items", []), 1):
            items.append({
                "@type": "ListItem",
                "position": i,
                "url": item.get("url", ""),
                "name": item.get("name", "")
            })

        return {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "itemListElement": items,
            "numberOfItems": len(items)
        }
```

---

#### E. PWA Settings (PWA Ayarları) DocType

Progressive Web App manifest ve service worker yapılandırması.

- [ ] `PWA Settings` DocType oluştur (Single DocType)
- [ ] `enabled` Checkbox field ekle (PWA aktif mi)
- [ ] `app_name` Data field ekle (Uygulama adı)
- [ ] `app_short_name` Data field ekle (Kısa ad - max 12 karakter)
- [ ] `app_description` Text field ekle (Uygulama açıklaması)
- [ ] `start_url` Data field ekle (Başlangıç URL - varsayılan /)
- [ ] `display_mode` Select field ekle (standalone, fullscreen, minimal-ui, browser)
- [ ] `orientation` Select field ekle (portrait, landscape, any)
- [ ] `theme_color` Data field ekle (Tema rengi - hex)
- [ ] `background_color` Data field ekle (Arka plan rengi - hex)
- [ ] `icons` JSON field ekle (İkon boyutları ve yolları)
- [ ] `icon_192` Attach Image field ekle (192x192 ikon)
- [ ] `icon_512` Attach Image field ekle (512x512 ikon)
- [ ] `icon_maskable` Attach Image field ekle (Maskable ikon)
- [ ] `screenshots` JSON field ekle (Ekran görüntüleri)
- [ ] `categories` Data field ekle (Uygulama kategorileri - virgülle ayrılmış)
- [ ] `shortcuts` JSON field ekle (Uygulama kısayolları)
- [ ] `share_target` JSON field ekle (Share Target API ayarları)
- [ ] `related_applications` JSON field ekle (İlgili uygulamalar)
- [ ] `prefer_related_applications` Checkbox field ekle (İlgili uygulamaları tercih et)
- [ ] `service_worker_scope` Data field ekle (SW kapsamı)
- [ ] `offline_page` Data field ekle (Çevrimdışı sayfa URL)
- [ ] `cache_strategy` Select field ekle (NetworkFirst, CacheFirst, StaleWhileRevalidate)
- [ ] `cache_assets` JSON field ekle (Önbelleğe alınacak varlıklar)
- [ ] `push_enabled` Checkbox field ekle (Push bildirim aktif)
- [ ] `push_vapid_public_key` Data field ekle (VAPID public key)
- [ ] `push_vapid_private_key` Password field ekle (VAPID private key)

```python
# PWA Settings Controller
class PWASettings(Document):
    def validate(self):
        self.validate_colors()
        self.validate_icons()

    def validate_colors(self):
        """Renk formatı kontrolü"""
        import re
        hex_pattern = r'^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'

        if self.theme_color and not re.match(hex_pattern, self.theme_color):
            frappe.throw(_("Tema rengi geçerli hex formatında olmalıdır"))

        if self.background_color and not re.match(hex_pattern, self.background_color):
            frappe.throw(_("Arka plan rengi geçerli hex formatında olmalıdır"))

    def validate_icons(self):
        """İkon kontrolü"""
        if self.enabled and not (self.icon_192 and self.icon_512):
            frappe.throw(_("PWA için 192x192 ve 512x512 ikonlar zorunludur"))

    def generate_manifest(self):
        """
        manifest.json oluştur.
        Returns: dict (manifest içeriği)
        """
        manifest = {
            "name": self.app_name or "TR TradeHub",
            "short_name": self.app_short_name or "TradeHub",
            "description": self.app_description or "",
            "start_url": self.start_url or "/",
            "display": self.display_mode or "standalone",
            "orientation": self.orientation or "any",
            "theme_color": self.theme_color or "#1976d2",
            "background_color": self.background_color or "#ffffff",
            "icons": self.get_icons(),
            "categories": self.categories.split(",") if self.categories else ["shopping", "business"],
            "lang": "tr"
        }

        # Opsiyonel alanlar
        if self.shortcuts:
            manifest["shortcuts"] = json.loads(self.shortcuts)

        if self.screenshots:
            manifest["screenshots"] = json.loads(self.screenshots)

        if self.share_target:
            manifest["share_target"] = json.loads(self.share_target)

        if self.related_applications:
            manifest["related_applications"] = json.loads(self.related_applications)
            manifest["prefer_related_applications"] = self.prefer_related_applications

        return manifest

    def get_icons(self):
        """İkon listesini oluştur"""
        icons = []

        if self.icon_192:
            icons.append({
                "src": self.icon_192,
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "any"
            })

        if self.icon_512:
            icons.append({
                "src": self.icon_512,
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "any"
            })

        if self.icon_maskable:
            icons.append({
                "src": self.icon_maskable,
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "maskable"
            })

        # Ek ikonlar (JSON'dan)
        if self.icons:
            try:
                extra_icons = json.loads(self.icons)
                icons.extend(extra_icons)
            except:
                pass

        return icons

    def generate_service_worker(self):
        """
        Service Worker dosyası içeriğini oluştur.
        Returns: str (SW JavaScript kodu)
        """
        cache_name = f"tr-tradehub-v{frappe.generate_hash(length=6)}"
        offline_page = self.offline_page or "/offline.html"
        strategy = self.cache_strategy or "NetworkFirst"

        cache_assets = json.loads(self.cache_assets or "[]")
        default_assets = [
            "/",
            "/assets/css/main.css",
            "/assets/js/main.js",
            offline_page
        ]
        all_assets = list(set(default_assets + cache_assets))

        sw_template = f'''
// TR TradeHub Service Worker
const CACHE_NAME = '{cache_name}';
const OFFLINE_PAGE = '{offline_page}';
const CACHE_STRATEGY = '{strategy}';

const ASSETS_TO_CACHE = {json.dumps(all_assets)};

// Install event
self.addEventListener('install', (event) => {{
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then((cache) => cache.addAll(ASSETS_TO_CACHE))
            .then(() => self.skipWaiting())
    );
}});

// Activate event
self.addEventListener('activate', (event) => {{
    event.waitUntil(
        caches.keys().then((cacheNames) => {{
            return Promise.all(
                cacheNames
                    .filter((name) => name !== CACHE_NAME)
                    .map((name) => caches.delete(name))
            );
        }}).then(() => self.clients.claim())
    );
}});

// Fetch event
self.addEventListener('fetch', (event) => {{
    if (CACHE_STRATEGY === 'CacheFirst') {{
        event.respondWith(cacheFirst(event.request));
    }} else if (CACHE_STRATEGY === 'StaleWhileRevalidate') {{
        event.respondWith(staleWhileRevalidate(event.request));
    }} else {{
        event.respondWith(networkFirst(event.request));
    }}
}});

// Network First strategy
async function networkFirst(request) {{
    try {{
        const response = await fetch(request);
        if (response.ok) {{
            const cache = await caches.open(CACHE_NAME);
            cache.put(request, response.clone());
        }}
        return response;
    }} catch (error) {{
        const cachedResponse = await caches.match(request);
        if (cachedResponse) {{
            return cachedResponse;
        }}
        if (request.mode === 'navigate') {{
            return caches.match(OFFLINE_PAGE);
        }}
        throw error;
    }}
}}

// Cache First strategy
async function cacheFirst(request) {{
    const cachedResponse = await caches.match(request);
    if (cachedResponse) {{
        return cachedResponse;
    }}
    try {{
        const response = await fetch(request);
        if (response.ok) {{
            const cache = await caches.open(CACHE_NAME);
            cache.put(request, response.clone());
        }}
        return response;
    }} catch (error) {{
        if (request.mode === 'navigate') {{
            return caches.match(OFFLINE_PAGE);
        }}
        throw error;
    }}
}}

// Stale While Revalidate strategy
async function staleWhileRevalidate(request) {{
    const cachedResponse = await caches.match(request);

    const fetchPromise = fetch(request).then((response) => {{
        if (response.ok) {{
            caches.open(CACHE_NAME).then((cache) => {{
                cache.put(request, response.clone());
            }});
        }}
        return response;
    }});

    return cachedResponse || fetchPromise;
}}

// Push notification handler
self.addEventListener('push', (event) => {{
    const data = event.data ? event.data.json() : {{}};
    const title = data.title || 'TR TradeHub';
    const options = {{
        body: data.body || '',
        icon: '/assets/icons/icon-192x192.png',
        badge: '/assets/icons/badge-72x72.png',
        data: data.url || '/',
        actions: data.actions || []
    }};

    event.waitUntil(
        self.registration.showNotification(title, options)
    );
}});

// Notification click handler
self.addEventListener('notificationclick', (event) => {{
    event.notification.close();
    event.waitUntil(
        clients.openWindow(event.notification.data)
    );
}});
'''
        return sw_template.strip()
```

---

#### F. UI Config (Arayüz Yapılandırması) DocType

Global UI ayarları ve tema yapılandırması.

- [ ] `UI Config` DocType oluştur (Single DocType)
- [ ] `site_name` Data field ekle (Site adı)
- [ ] `site_tagline` Data field ekle (Site sloganı)
- [ ] `logo` Attach Image field ekle (Logo)
- [ ] `logo_dark` Attach Image field ekle (Koyu tema logosu)
- [ ] `favicon` Attach Image field ekle (Favicon)
- [ ] `primary_color` Data field ekle (Ana renk - hex)
- [ ] `secondary_color` Data field ekle (İkincil renk - hex)
- [ ] `accent_color` Data field ekle (Vurgu rengi - hex)
- [ ] `text_color` Data field ekle (Metin rengi - hex)
- [ ] `background_color` Data field ekle (Arka plan rengi - hex)
- [ ] `font_family` Data field ekle (Yazı tipi ailesi)
- [ ] `font_size_base` Data field ekle (Temel yazı boyutu - px)
- [ ] `border_radius` Data field ekle (Kenar yuvarlaklığı - px)
- [ ] `enable_dark_mode` Checkbox field ekle (Koyu mod desteği)
- [ ] `dark_theme_colors` JSON field ekle (Koyu tema renkleri)
- [ ] `header_style` Select field ekle (Fixed, Static, Sticky)
- [ ] `footer_columns` Int field ekle (Footer sütun sayısı)
- [ ] `show_breadcrumbs` Checkbox field ekle (Breadcrumb göster)
- [ ] `show_back_to_top` Checkbox field ekle (Yukarı çık butonu)
- [ ] `items_per_page` Int field ekle (Sayfa başına öğe - varsayılan 24)
- [ ] `image_lazy_loading` Checkbox field ekle (Tembel görsel yükleme)
- [ ] `enable_animations` Checkbox field ekle (Animasyonları etkinleştir)
- [ ] `custom_css` Code field ekle (Özel CSS)
- [ ] `custom_js` Code field ekle (Özel JavaScript)
- [ ] `gtm_id` Data field ekle (Google Tag Manager ID)
- [ ] `ga_id` Data field ekle (Google Analytics ID)
- [ ] `fb_pixel_id` Data field ekle (Facebook Pixel ID)
- [ ] `hotjar_id` Data field ekle (Hotjar ID)
- [ ] `cookie_consent_enabled` Checkbox field ekle (Çerez onayı aktif)
- [ ] `cookie_consent_text` Text field ekle (Çerez onay metni)

```python
# UI Config methods
def get_theme_css_variables(self):
    """CSS değişkenlerini oluştur"""
    variables = {
        "--primary-color": self.primary_color or "#1976d2",
        "--secondary-color": self.secondary_color or "#424242",
        "--accent-color": self.accent_color or "#ff4081",
        "--text-color": self.text_color or "#212121",
        "--background-color": self.background_color or "#ffffff",
        "--font-family": self.font_family or "'Inter', sans-serif",
        "--font-size-base": self.font_size_base or "16px",
        "--border-radius": self.border_radius or "8px"
    }

    css = ":root {\n"
    for var, value in variables.items():
        css += f"    {var}: {value};\n"
    css += "}\n"

    # Dark mode
    if self.enable_dark_mode and self.dark_theme_colors:
        dark_colors = json.loads(self.dark_theme_colors)
        css += "\n@media (prefers-color-scheme: dark) {\n    :root {\n"
        for var, value in dark_colors.items():
            css += f"        --{var}: {value};\n"
        css += "    }\n}\n"

    return css
```

---

#### G. DocType Guide (DocType Kılavuzu) DocType

DocType kullanım kılavuzları ve yardım metinleri.

- [ ] `DocType Guide` DocType oluştur
- [ ] `guide_code` Data field ekle (Otomatik - GDE-XXXXX formatı)
- [ ] `target_doctype` Link field ekle (DocType'a)
- [ ] `title` Data field ekle (Kılavuz başlığı)
- [ ] `title_en` Data field ekle (İngilizce başlık)
- [ ] `guide_type` Select field ekle (Overview, Field Guide, Workflow, FAQ, Video)
- [ ] `status` Select field ekle (Draft, Published, Archived)
- [ ] `content` Text Editor field ekle (Kılavuz içeriği - HTML)
- [ ] `content_en` Text Editor field ekle (İngilizce içerik)
- [ ] `video_url` Data field ekle (Video URL - YouTube/Vimeo)
- [ ] `video_thumbnail` Attach Image field ekle (Video önizleme)
- [ ] `video_duration` Data field ekle (Video süresi)
- [ ] `display_location` Select field ekle (Sidebar, Modal, Inline, Tooltip)
- [ ] `trigger_event` Select field ekle (Page Load, First Visit, Button Click, Field Focus)
- [ ] `trigger_field` Data field ekle (Tetikleyici alan adı)
- [ ] `show_once` Checkbox field ekle (Sadece bir kez göster)
- [ ] `target_roles` Table MultiSelect field ekle (Hedef roller)
- [ ] `priority` Int field ekle (Görüntüleme önceliği)
- [ ] `related_guides` Table MultiSelect field ekle (İlgili kılavuzlar)
- [ ] `helpful_count` Int field ekle (Faydalı sayısı - computed)
- [ ] `view_count` Int field ekle (Görüntüleme sayısı - computed)
- [ ] `created_by` Link field ekle (User'a)
- [ ] `published_date` Date field ekle (Yayın tarihi)

```python
# DocType Guide Controller
class DocTypeGuide(Document):
    def before_insert(self):
        self.guide_code = f"GDE-{frappe.generate_hash(length=8).upper()}"

    def on_update(self):
        if self.status == "Published" and not self.published_date:
            self.published_date = today()
            self.db_set("published_date", self.published_date)

    @staticmethod
    def get_guides_for_doctype(doctype, user=None, guide_type=None):
        """
        DocType için kılavuzları getir.
        Returns: list of guide documents
        """
        filters = {
            "target_doctype": doctype,
            "status": "Published"
        }

        if guide_type:
            filters["guide_type"] = guide_type

        guides = frappe.get_all("DocType Guide", filters=filters, fields=[
            "name", "title", "guide_type", "display_location",
            "trigger_event", "video_url", "priority"
        ], order_by="priority")

        # Rol filtresi
        if user:
            user_roles = frappe.get_roles(user)
            filtered_guides = []

            for guide in guides:
                target_roles = frappe.get_all("DocType Guide Target Role",
                    filters={"parent": guide.name},
                    pluck="role"
                )

                if not target_roles or any(r in user_roles for r in target_roles):
                    filtered_guides.append(guide)

            return filtered_guides

        return guides

    def increment_view_count(self):
        """Görüntüleme sayısını artır"""
        frappe.db.set_value("DocType Guide", self.name, "view_count", (self.view_count or 0) + 1)

    def mark_helpful(self, helpful=True):
        """Faydalı işaretle"""
        if helpful:
            frappe.db.set_value("DocType Guide", self.name, "helpful_count", (self.helpful_count or 0) + 1)
```

---

#### H. JSON Field Widget (JSON Alan Widget) DocType

JSON field'lar için özel editör widget tanımları.

- [ ] `JSON Field Widget` DocType oluştur
- [ ] `widget_code` Data field ekle (Otomatik - JFW-XXXXX formatı)
- [ ] `widget_name` Data field ekle (Widget adı)
- [ ] `target_doctype` Link field ekle (DocType'a)
- [ ] `target_field` Data field ekle (JSON field adı)
- [ ] `status` Select field ekle (Active, Inactive)
- [ ] `widget_type` Select field ekle (KeyValue, Array, Table, Tree, Custom)
- [ ] `schema` Code field ekle (JSON Schema tanımı)
- [ ] `default_value` Code field ekle (Varsayılan JSON değeri)
- [ ] `validation_rules` JSON field ekle (Validasyon kuralları)
- [ ] `ui_options` JSON field ekle (UI seçenekleri)
- [ ] `allow_add_remove` Checkbox field ekle (Öğe ekle/sil izni)
- [ ] `max_items` Int field ekle (Maksimum öğe sayısı)
- [ ] `min_items` Int field ekle (Minimum öğe sayısı)
- [ ] `sortable` Checkbox field ekle (Sıralama izni)
- [ ] `collapsible` Checkbox field ekle (Daraltılabilir)
- [ ] `readonly_fields` Data field ekle (Salt okunur alanlar - virgülle ayrılmış)
- [ ] `hidden_fields` Data field ekle (Gizli alanlar - virgülle ayrılmış)
- [ ] `custom_renderer` Code field ekle (Özel render fonksiyonu)
- [ ] `custom_validator` Code field ekle (Özel validasyon fonksiyonu)

```python
# JSON Field Widget Controller
class JSONFieldWidget(Document):
    def before_insert(self):
        self.widget_code = f"JFW-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_schema()
        self.validate_target_field()

    def validate_schema(self):
        """JSON Schema validasyonu"""
        if self.schema:
            try:
                schema = json.loads(self.schema)
                # Basic JSON Schema structure check
                if "type" not in schema:
                    frappe.throw(_("JSON Schema 'type' alanı içermelidir"))
            except json.JSONDecodeError:
                frappe.throw(_("JSON Schema geçersiz JSON formatında"))

    def validate_target_field(self):
        """Hedef alan validasyonu"""
        if self.target_doctype and self.target_field:
            meta = frappe.get_meta(self.target_doctype)
            field = meta.get_field(self.target_field)

            if not field:
                frappe.throw(_("Hedef alan bulunamadı: {0}").format(self.target_field))

            if field.fieldtype not in ["JSON", "Code", "Text"]:
                frappe.msgprint(
                    _("Hedef alan JSON, Code veya Text türünde olmalıdır"),
                    alert=True
                )

    def get_widget_config(self):
        """Widget yapılandırmasını döndür"""
        return {
            "type": self.widget_type,
            "schema": json.loads(self.schema or "{}"),
            "default": json.loads(self.default_value or "null"),
            "validation": json.loads(self.validation_rules or "{}"),
            "ui": json.loads(self.ui_options or "{}"),
            "options": {
                "allowAddRemove": self.allow_add_remove,
                "maxItems": self.max_items,
                "minItems": self.min_items,
                "sortable": self.sortable,
                "collapsible": self.collapsible,
                "readonlyFields": self.readonly_fields.split(",") if self.readonly_fields else [],
                "hiddenFields": self.hidden_fields.split(",") if self.hidden_fields else []
            }
        }

    @staticmethod
    def get_widget_for_field(doctype, fieldname):
        """Alan için widget yapılandırması getir"""
        widget = frappe.db.get_value("JSON Field Widget", {
            "target_doctype": doctype,
            "target_field": fieldname,
            "status": "Active"
        }, "name")

        if widget:
            return frappe.get_doc("JSON Field Widget", widget).get_widget_config()

        return None
```

---

#### I. List View Template (Liste Görünümü Şablonu) DocType

Özelleştirilmiş liste görünümü şablonları.

- [ ] `List View Template` DocType oluştur
- [ ] `template_code` Data field ekle (Otomatik - LVT-XXXXX formatı)
- [ ] `template_name` Data field ekle (Şablon adı)
- [ ] `target_doctype` Link field ekle (DocType'a)
- [ ] `status` Select field ekle (Active, Inactive)
- [ ] `is_default` Checkbox field ekle (Varsayılan şablon mu)
- [ ] `view_type` Select field ekle (List, Grid, Card, Table, Kanban)
- [ ] `columns` JSON field ekle (Görüntülenecek sütunlar)
- [ ] `filters` JSON field ekle (Varsayılan filtreler)
- [ ] `sort_field` Data field ekle (Sıralama alanı)
- [ ] `sort_order` Select field ekle (asc, desc)
- [ ] `page_size` Int field ekle (Sayfa başına öğe)
- [ ] `row_height` Select field ekle (Compact, Normal, Comfortable)
- [ ] `show_sidebar` Checkbox field ekle (Sidebar göster)
- [ ] `sidebar_filters` JSON field ekle (Sidebar filtreleri)
- [ ] `card_template` Code field ekle (Kart şablonu - HTML/Jinja)
- [ ] `row_template` Code field ekle (Satır şablonu - HTML/Jinja)
- [ ] `group_by` Data field ekle (Gruplama alanı)
- [ ] `aggregations` JSON field ekle (Toplam hesaplamaları)
- [ ] `actions` JSON field ekle (Toplu işlem butonları)
- [ ] `export_formats` MultiSelect field ekle (CSV, Excel, PDF)
- [ ] `enable_infinite_scroll` Checkbox field ekle (Sonsuz kaydırma)
- [ ] `refresh_interval` Int field ekle (Otomatik yenileme - saniye)
- [ ] `target_roles` Table MultiSelect field ekle (Hedef roller)
- [ ] `custom_css` Code field ekle (Özel CSS)
- [ ] `custom_js` Code field ekle (Özel JavaScript)

```python
# List View Template Controller
class ListViewTemplate(Document):
    def before_insert(self):
        self.template_code = f"LVT-{frappe.generate_hash(length=8).upper()}"

    def validate(self):
        self.validate_columns()
        self.validate_single_default()

    def validate_columns(self):
        """Sütun validasyonu"""
        if self.columns:
            try:
                columns = json.loads(self.columns)
                meta = frappe.get_meta(self.target_doctype)

                for col in columns:
                    field = meta.get_field(col.get("fieldname"))
                    if not field and col.get("fieldname") != "name":
                        frappe.msgprint(
                            _("Alan bulunamadı: {0}").format(col.get("fieldname")),
                            alert=True
                        )
            except json.JSONDecodeError:
                frappe.throw(_("Sütun tanımı geçersiz JSON formatında"))

    def validate_single_default(self):
        """Tek varsayılan şablon kontrolü"""
        if self.is_default:
            existing = frappe.db.get_value("List View Template", {
                "target_doctype": self.target_doctype,
                "is_default": 1,
                "name": ["!=", self.name]
            }, "name")

            if existing:
                frappe.db.set_value("List View Template", existing, "is_default", 0)

    def get_template_config(self):
        """Şablon yapılandırmasını döndür"""
        return {
            "viewType": self.view_type,
            "columns": json.loads(self.columns or "[]"),
            "filters": json.loads(self.filters or "{}"),
            "sortField": self.sort_field,
            "sortOrder": self.sort_order or "desc",
            "pageSize": self.page_size or 20,
            "rowHeight": self.row_height or "Normal",
            "showSidebar": self.show_sidebar,
            "sidebarFilters": json.loads(self.sidebar_filters or "[]"),
            "cardTemplate": self.card_template,
            "rowTemplate": self.row_template,
            "groupBy": self.group_by,
            "aggregations": json.loads(self.aggregations or "[]"),
            "actions": json.loads(self.actions or "[]"),
            "exportFormats": self.export_formats,
            "infiniteScroll": self.enable_infinite_scroll,
            "refreshInterval": self.refresh_interval,
            "customCss": self.custom_css,
            "customJs": self.custom_js
        }

    @staticmethod
    def get_template_for_doctype(doctype, user=None):
        """DocType için varsayılan şablonu getir"""
        # Kullanıcı rollerine göre ara
        if user:
            user_roles = frappe.get_roles(user)

            templates = frappe.get_all("List View Template", filters={
                "target_doctype": doctype,
                "status": "Active"
            }, order_by="is_default desc")

            for template in templates:
                target_roles = frappe.get_all("List View Template Target Role",
                    filters={"parent": template.name},
                    pluck="role"
                )

                if not target_roles or any(r in user_roles for r in target_roles):
                    return frappe.get_doc("List View Template", template.name).get_template_config()

        # Varsayılan şablonu getir
        default = frappe.db.get_value("List View Template", {
            "target_doctype": doctype,
            "status": "Active",
            "is_default": 1
        }, "name")

        if default:
            return frappe.get_doc("List View Template", default).get_template_config()

        return None
```

---

### 2. Filtre Sistemi Mimarisi

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         FİLTRE SİSTEMİ MİMARİSİ                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐         │
│  │   Kullanıcı     │      │   Target        │      │   Filter        │         │
│  │   İsteği        │─────►│   Segment       │─────►│   Config        │         │
│  │                 │      │   Tespiti       │      │   Seçimi        │         │
│  └─────────────────┘      └─────────────────┘      └─────────────────┘         │
│                                                            │                    │
│                                                            ▼                    │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         CACHE KATMANI (Redis)                            │   │
│  │   ┌───────────────┐  ┌───────────────┐  ┌───────────────┐               │   │
│  │   │ Segment Cache │  │ Filter Cache  │  │ Options Cache │               │   │
│  │   │ (5 dakika)    │  │ (1 saat)      │  │ (15 dakika)   │               │   │
│  │   └───────────────┘  └───────────────┘  └───────────────┘               │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                    │                                            │
│                                    ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                       FİLTRE JENERATÖR MOTORU                            │   │
│  │                                                                          │   │
│  │   1. Kategori Hiyerarşisi Tarama                                        │   │
│  │      └─► Üst kategorilerden miras alınan filtreler                      │   │
│  │                                                                          │   │
│  │   2. Filtre Seçenekleri Oluşturma                                       │   │
│  │      ├─► Static Values (sabit liste)                                    │   │
│  │      ├─► DocType Field (dinamik distinct değerler)                      │   │
│  │      └─► Custom Query (özel SQL sorgusu)                                │   │
│  │                                                                          │   │
│  │   3. Seçenek Sayısı Hesaplama (Faceted Count)                           │   │
│  │      └─► Her seçenek için mevcut ürün sayısı                            │   │
│  │                                                                          │   │
│  │   4. Segment Bazlı Filtreleme                                           │   │
│  │      └─► Kullanıcı segmentine göre filtre göster/gizle                  │   │
│  │                                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                    │                                            │
│                                    ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         FİLTRE PANELİ RENDER                             │   │
│  │                                                                          │   │
│  │   ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐         │   │
│  │   │  Faceted        │  │  Range          │  │  Boolean        │         │   │
│  │   │  (Checkbox)     │  │  (Slider)       │  │  (Toggle)       │         │   │
│  │   │                 │  │                 │  │                 │         │   │
│  │   │  ☑ Marka A (42) │  │  Fiyat:         │  │  Ücretsiz Kargo │         │   │
│  │   │  ☐ Marka B (18) │  │  ├──●───────┤   │  │  ○ ──────── ●   │         │   │
│  │   │  ☐ Marka C (7)  │  │  100₺   10000₺  │  │                 │         │   │
│  │   └─────────────────┘  └─────────────────┘  └─────────────────┘         │   │
│  │                                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                    │                                            │
│                                    ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                           SONUÇ İŞLEME                                   │   │
│  │                                                                          │   │
│  │   Seçilen Filtreler ──► URL Parametreleri ──► API İsteği ──► Sonuçlar   │   │
│  │                                                                          │   │
│  │   Örnek URL: /kategori/elektronik?brand=apple,samsung&price=1000-5000    │   │
│  │                                                                          │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### 3. Filtre Jeneratör Motoru

```python
# tr_tradehub/frontend/filter_engine.py
import frappe
from frappe import _
from frappe.utils import cint, flt
import json

class FilterGeneratorEngine:
    """
    Dinamik filtre oluşturma motoru.

    Bu motor kategori bazlı filtreleri dinamik olarak oluşturur,
    cache yönetimi yapar ve faceted search desteği sağlar.
    """

    def __init__(self, category, user=None, segment=None):
        self.category = category
        self.user = user or frappe.session.user
        self.segment = segment or self.detect_user_segment()
        self.config = None
        self.filters = []

    def detect_user_segment(self):
        """Kullanıcı segmentini tespit et"""
        from tr_tradehub.frontend.target_segment import TargetSegment
        segments = TargetSegment.get_user_segments(self.user)
        return segments[0] if segments else None

    def get_filters(self, include_counts=True, current_filters=None):
        """
        Kategori için filtreleri getir.

        Args:
            include_counts: Seçenek sayılarını dahil et
            current_filters: Mevcut uygulanan filtreler (count hesabı için)

        Returns: list of filter definitions with options
        """
        # Cache kontrolü
        cache_key = self.get_cache_key()
        cached = frappe.cache().get_value(cache_key)

        if cached and not include_counts:
            return cached

        # Filter Config getir
        self.config = self.get_filter_config()

        if not self.config:
            return []

        # Filtreleri oluştur
        filters = []

        for filter_opt in self.config.filters:
            if not filter_opt.is_visible:
                continue

            filter_def = {
                "field": filter_opt.field_name,
                "label": filter_opt.display_label,
                "type": filter_opt.filter_type,
                "multiSelect": filter_opt.allow_multiple,
                "collapsed": filter_opt.collapsed_by_default,
                "showCount": filter_opt.show_option_count
            }

            # Seçenekleri getir
            if filter_opt.filter_type == "Select":
                options = self.get_filter_options(filter_opt)

                # Sayıları ekle
                if include_counts and filter_opt.show_option_count:
                    options = self.add_option_counts(
                        options, filter_opt, current_filters
                    )

                filter_def["options"] = options

            elif filter_opt.filter_type == "Range":
                filter_def["range"] = self.get_range_bounds(filter_opt)

            elif filter_opt.filter_type == "Boolean":
                filter_def["options"] = [
                    {"value": "1", "label": _("Evet")},
                    {"value": "0", "label": _("Hayır")}
                ]

            filters.append(filter_def)

        # Cache'e kaydet (count'suz)
        if not include_counts:
            ttl = self.config.cache_ttl or 3600
            frappe.cache().set_value(cache_key, filters, expires_in_sec=ttl)

        return filters

    def get_filter_config(self):
        """Kategori için Filter Config getir"""
        config_name = frappe.db.get_value("Filter Config", {
            "category": self.category,
            "status": "Active"
        }, "name")

        if config_name:
            config = frappe.get_doc("Filter Config", config_name)

            # Segment kontrolü
            if config.applicable_segments:
                applicable = [s.target_segment for s in config.applicable_segments]
                if self.segment and self.segment not in applicable:
                    # Üst kategoriye git
                    parent = frappe.db.get_value("Category", self.category, "parent_category")
                    if parent:
                        self.category = parent
                        return self.get_filter_config()
                    return None

            return config

        # Üst kategoriden miras al
        parent = frappe.db.get_value("Category", self.category, "parent_category")
        if parent:
            self.category = parent
            return self.get_filter_config()

        return None

    def get_filter_options(self, filter_opt):
        """Filtre seçeneklerini getir"""
        options = []

        if filter_opt.data_source == "Static Values":
            options = json.loads(filter_opt.static_options or "[]")

        elif filter_opt.data_source == "DocType Field":
            # Distinct değerleri al
            values = frappe.db.sql("""
                SELECT DISTINCT `{field}` as value
                FROM `tab{doctype}`
                WHERE `{field}` IS NOT NULL AND `{field}` != ''
                ORDER BY `{field}`
                LIMIT 100
            """.format(
                field=filter_opt.source_field,
                doctype=filter_opt.source_doctype
            ), as_dict=True)

            options = [{"value": v["value"], "label": v["value"]} for v in values]

        elif filter_opt.data_source == "Custom Query":
            try:
                values = frappe.db.sql(filter_opt.custom_query, as_dict=True)
                options = values
            except Exception as e:
                frappe.log_error(f"Filter query error: {str(e)}")

        return options

    def add_option_counts(self, options, filter_opt, current_filters=None):
        """Seçeneklere ürün sayılarını ekle"""
        current_filters = current_filters or {}

        # Base query oluştur
        base_conditions = self.build_base_conditions(current_filters, exclude_field=filter_opt.field_name)

        for opt in options:
            count_query = f"""
                SELECT COUNT(DISTINCT i.name)
                FROM `tabItem` i
                LEFT JOIN `tabListing` l ON l.item = i.name
                WHERE l.category = %s
                AND l.status = 'Active'
                {base_conditions}
                AND i.`{filter_opt.source_field}` = %s
            """

            count = frappe.db.sql(count_query, (self.category, opt["value"]))[0][0]
            opt["count"] = count

        # Sıfır count'lu seçenekleri filtrele (opsiyonel)
        # options = [o for o in options if o.get("count", 0) > 0]

        return options

    def build_base_conditions(self, current_filters, exclude_field=None):
        """Mevcut filtreler için SQL koşulları oluştur"""
        conditions = []

        for field, values in current_filters.items():
            if field == exclude_field:
                continue

            if isinstance(values, list):
                placeholders = ", ".join(["%s"] * len(values))
                conditions.append(f"i.`{field}` IN ({placeholders})")
            else:
                conditions.append(f"i.`{field}` = %s")

        return " AND ".join(conditions) if conditions else ""

    def get_range_bounds(self, filter_opt):
        """Range filtresi için min/max değerleri hesapla"""
        if filter_opt.range_min is not None and filter_opt.range_max is not None:
            return {
                "min": filter_opt.range_min,
                "max": filter_opt.range_max,
                "step": filter_opt.range_step or 1
            }

        # Dinamik olarak hesapla
        result = frappe.db.sql(f"""
            SELECT MIN(`{filter_opt.source_field}`) as min_val,
                   MAX(`{filter_opt.source_field}`) as max_val
            FROM `tab{filter_opt.source_doctype}`
            WHERE `{filter_opt.source_field}` IS NOT NULL
        """, as_dict=True)

        if result:
            return {
                "min": flt(result[0].get("min_val", 0)),
                "max": flt(result[0].get("max_val", 10000)),
                "step": filter_opt.range_step or 1
            }

        return {"min": 0, "max": 10000, "step": 1}

    def get_cache_key(self):
        """Cache anahtarı oluştur"""
        return f"filter_config:{self.category}:{self.segment or 'default'}"

    @staticmethod
    def clear_category_cache(category):
        """Kategori filtre cache'ini temizle"""
        # Kategori ve alt kategorilerin cache'ini temizle
        categories = [category]
        children = frappe.get_all("Category", filters={"parent_category": category}, pluck="name")
        categories.extend(children)

        for cat in categories:
            pattern = f"filter_config:{cat}:*"
            frappe.cache().delete_keys(pattern)


# API endpoint
@frappe.whitelist(allow_guest=True)
def get_category_filters(category, include_counts=True, current_filters=None):
    """
    Kategori filtrelerini getir API endpoint.

    Args:
        category: Kategori adı
        include_counts: Seçenek sayılarını dahil et
        current_filters: JSON string - mevcut filtreler
    """
    if current_filters and isinstance(current_filters, str):
        current_filters = json.loads(current_filters)

    engine = FilterGeneratorEngine(category)
    filters = engine.get_filters(
        include_counts=cint(include_counts),
        current_filters=current_filters
    )

    return filters
```

---

### 4. SEO ve JSON-LD Örnekleri

#### Ürün Sayfası JSON-LD Örneği

```json
{
    "@context": "https://schema.org",
    "@type": "Product",
    "name": "Samsung Galaxy S24 Ultra 256GB",
    "description": "Samsung'un en yeni amiral gemisi telefonu, S Pen desteği ve yapay zeka özellikleriyle.",
    "image": [
        "https://cdn.trtradehub.com/products/samsung-s24-ultra-1.jpg",
        "https://cdn.trtradehub.com/products/samsung-s24-ultra-2.jpg",
        "https://cdn.trtradehub.com/products/samsung-s24-ultra-3.jpg"
    ],
    "sku": "SM-S928BZKGTUR",
    "mpn": "SM-S928BZKGTUR",
    "gtin13": "8806095351230",
    "brand": {
        "@type": "Brand",
        "name": "Samsung"
    },
    "category": "Elektronik > Cep Telefonu > Android Telefonlar",
    "offers": {
        "@type": "AggregateOffer",
        "lowPrice": "54999.00",
        "highPrice": "59999.00",
        "priceCurrency": "TRY",
        "offerCount": "12",
        "availability": "https://schema.org/InStock",
        "priceValidUntil": "2026-12-31",
        "seller": {
            "@type": "Organization",
            "name": "TR TradeHub",
            "url": "https://trtradehub.com"
        }
    },
    "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": "4.7",
        "reviewCount": "342",
        "bestRating": "5",
        "worstRating": "1"
    },
    "review": [
        {
            "@type": "Review",
            "author": {
                "@type": "Person",
                "name": "Ahmet Y."
            },
            "datePublished": "2026-01-15",
            "reviewBody": "Mükemmel bir telefon, kamera kalitesi muhteşem.",
            "reviewRating": {
                "@type": "Rating",
                "ratingValue": "5"
            }
        }
    ],
    "additionalProperty": [
        {
            "@type": "PropertyValue",
            "name": "Dahili Hafıza",
            "value": "256GB"
        },
        {
            "@type": "PropertyValue",
            "name": "RAM",
            "value": "12GB"
        },
        {
            "@type": "PropertyValue",
            "name": "Ekran Boyutu",
            "value": "6.8 inç"
        }
    ]
}
```

#### Kategori Sayfası JSON-LD Örneği

```json
{
    "@context": "https://schema.org",
    "@type": "ItemList",
    "name": "Android Telefonlar",
    "description": "En yeni Android telefonlar, karşılaştırmalar ve en iyi fiyatlar TR TradeHub'da.",
    "url": "https://trtradehub.com/kategori/cep-telefonu/android-telefonlar",
    "numberOfItems": 1250,
    "itemListElement": [
        {
            "@type": "ListItem",
            "position": 1,
            "url": "https://trtradehub.com/urun/samsung-galaxy-s24-ultra",
            "name": "Samsung Galaxy S24 Ultra"
        },
        {
            "@type": "ListItem",
            "position": 2,
            "url": "https://trtradehub.com/urun/xiaomi-14-pro",
            "name": "Xiaomi 14 Pro"
        },
        {
            "@type": "ListItem",
            "position": 3,
            "url": "https://trtradehub.com/urun/google-pixel-8-pro",
            "name": "Google Pixel 8 Pro"
        }
    ]
}
```

#### Breadcrumb JSON-LD Örneği

```json
{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {
            "@type": "ListItem",
            "position": 1,
            "name": "Ana Sayfa",
            "item": "https://trtradehub.com"
        },
        {
            "@type": "ListItem",
            "position": 2,
            "name": "Elektronik",
            "item": "https://trtradehub.com/kategori/elektronik"
        },
        {
            "@type": "ListItem",
            "position": 3,
            "name": "Cep Telefonu",
            "item": "https://trtradehub.com/kategori/elektronik/cep-telefonu"
        },
        {
            "@type": "ListItem",
            "position": 4,
            "name": "Android Telefonlar",
            "item": "https://trtradehub.com/kategori/elektronik/cep-telefonu/android-telefonlar"
        }
    ]
}
```

#### Satıcı Mağaza JSON-LD Örneği

```json
{
    "@context": "https://schema.org",
    "@type": "Store",
    "name": "TechStore İstanbul",
    "description": "Elektronik ürünler, bilgisayar ve aksesuarları.",
    "url": "https://trtradehub.com/magaza/techstore-istanbul",
    "logo": "https://cdn.trtradehub.com/stores/techstore-logo.png",
    "image": "https://cdn.trtradehub.com/stores/techstore-banner.jpg",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "İstoç Ticaret Merkezi B Blok No:123",
        "addressLocality": "Bağcılar",
        "addressRegion": "İstanbul",
        "postalCode": "34218",
        "addressCountry": "TR"
    },
    "geo": {
        "@type": "GeoCoordinates",
        "latitude": "41.0534",
        "longitude": "28.8175"
    },
    "telephone": "+90-212-555-1234",
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "09:00",
            "closes": "19:00"
        }
    ],
    "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": "4.5",
        "reviewCount": "1250"
    },
    "priceRange": "₺₺"
}
```

---

### 5. PWA Manifest Örneği

```json
{
    "name": "TR TradeHub - B2B Pazaryeri",
    "short_name": "TradeHub",
    "description": "Türkiye'nin en büyük B2B ticaret platformu. Toptan ve perakende alım-satım.",
    "start_url": "/?source=pwa",
    "display": "standalone",
    "orientation": "portrait",
    "theme_color": "#1976d2",
    "background_color": "#ffffff",
    "lang": "tr",
    "dir": "ltr",
    "categories": ["shopping", "business", "productivity"],
    "icons": [
        {
            "src": "/assets/icons/icon-72x72.png",
            "sizes": "72x72",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-96x96.png",
            "sizes": "96x96",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-128x128.png",
            "sizes": "128x128",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-144x144.png",
            "sizes": "144x144",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-152x152.png",
            "sizes": "152x152",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-192x192.png",
            "sizes": "192x192",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-384x384.png",
            "sizes": "384x384",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-512x512.png",
            "sizes": "512x512",
            "type": "image/png",
            "purpose": "any"
        },
        {
            "src": "/assets/icons/icon-maskable-512x512.png",
            "sizes": "512x512",
            "type": "image/png",
            "purpose": "maskable"
        }
    ],
    "screenshots": [
        {
            "src": "/assets/screenshots/home-wide.png",
            "sizes": "1280x720",
            "type": "image/png",
            "form_factor": "wide",
            "label": "Ana Sayfa"
        },
        {
            "src": "/assets/screenshots/home-narrow.png",
            "sizes": "750x1334",
            "type": "image/png",
            "form_factor": "narrow",
            "label": "Ana Sayfa - Mobil"
        },
        {
            "src": "/assets/screenshots/product-narrow.png",
            "sizes": "750x1334",
            "type": "image/png",
            "form_factor": "narrow",
            "label": "Ürün Detay"
        }
    ],
    "shortcuts": [
        {
            "name": "Ürün Ara",
            "short_name": "Ara",
            "description": "Ürün arama sayfasına git",
            "url": "/ara",
            "icons": [
                {
                    "src": "/assets/icons/search-96x96.png",
                    "sizes": "96x96"
                }
            ]
        },
        {
            "name": "Siparişlerim",
            "short_name": "Siparişler",
            "description": "Sipariş geçmişini görüntüle",
            "url": "/hesabim/siparislerim",
            "icons": [
                {
                    "src": "/assets/icons/orders-96x96.png",
                    "sizes": "96x96"
                }
            ]
        },
        {
            "name": "Sepetim",
            "short_name": "Sepet",
            "description": "Alışveriş sepetini görüntüle",
            "url": "/sepet",
            "icons": [
                {
                    "src": "/assets/icons/cart-96x96.png",
                    "sizes": "96x96"
                }
            ]
        },
        {
            "name": "Favorilerim",
            "short_name": "Favoriler",
            "description": "Favori ürünleri görüntüle",
            "url": "/hesabim/favorilerim",
            "icons": [
                {
                    "src": "/assets/icons/favorites-96x96.png",
                    "sizes": "96x96"
                }
            ]
        }
    ],
    "share_target": {
        "action": "/share-target",
        "method": "POST",
        "enctype": "multipart/form-data",
        "params": {
            "title": "title",
            "text": "text",
            "url": "url",
            "files": [
                {
                    "name": "image",
                    "accept": ["image/*"]
                }
            ]
        }
    },
    "protocol_handlers": [
        {
            "protocol": "web+trtradehub",
            "url": "/protocol-handler?url=%s"
        }
    ],
    "related_applications": [
        {
            "platform": "play",
            "url": "https://play.google.com/store/apps/details?id=com.trtradehub.app",
            "id": "com.trtradehub.app"
        },
        {
            "platform": "itunes",
            "url": "https://apps.apple.com/tr/app/tr-tradehub/id123456789"
        }
    ],
    "prefer_related_applications": false
}
```

---

### 6. UI Mockup'lar (ASCII)

#### Ürün Listeleme Sayfası

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  🏠 > Elektronik > Cep Telefonu > Android Telefonlar                                │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ┌─────────────────────┐    ┌───────────────────────────────────────────────────┐  │
│  │     FİLTRELER       │    │  1.250 ürün bulundu            Sırala: [Önerilen▼] │  │
│  ├─────────────────────┤    ├───────────────────────────────────────────────────┤  │
│  │                     │    │                                                    │  │
│  │  Marka          [-] │    │  ┌────────────┐ ┌────────────┐ ┌────────────┐     │  │
│  │  ☑ Samsung    (342) │    │  │   ┌────┐   │ │   ┌────┐   │ │   ┌────┐   │     │  │
│  │  ☑ Apple      (287) │    │  │   │    │   │ │   │    │   │ │   │    │   │     │  │
│  │  ☐ Xiaomi     (198) │    │  │   │ 📱 │   │ │   │ 📱 │   │ │   │ 📱 │   │     │  │
│  │  ☐ Huawei     (156) │    │  │   │    │   │ │   │    │   │ │   │    │   │     │  │
│  │  ☐ OnePlus     (89) │    │  │   └────┘   │ │   └────┘   │ │   └────┘   │     │  │
│  │  [Daha fazla...]    │    │  │            │ │            │ │            │     │  │
│  │                     │    │  │ Samsung    │ │ iPhone 15  │ │ Xiaomi 14  │     │  │
│  │  Fiyat          [-] │    │  │ Galaxy S24 │ │ Pro Max    │ │ Pro        │     │  │
│  │  ├──●────────────┤  │    │  │            │ │            │ │            │     │  │
│  │  ₺0       ₺100.000  │    │  │ ★★★★★ 4.8  │ │ ★★★★★ 4.9  │ │ ★★★★☆ 4.5  │     │  │
│  │                     │    │  │            │ │            │ │            │     │  │
│  │  Dahili Hafıza  [-] │    │  │ ₺54.999    │ │ ₺89.999    │ │ ₺29.999    │     │  │
│  │  ☐ 64GB         (45)│    │  │ 12 satıcı  │ │ 8 satıcı   │ │ 15 satıcı  │     │  │
│  │  ☑ 128GB       (320)│    │  └────────────┘ └────────────┘ └────────────┘     │  │
│  │  ☑ 256GB       (445)│    │                                                    │  │
│  │  ☐ 512GB       (180)│    │  ┌────────────┐ ┌────────────┐ ┌────────────┐     │  │
│  │  ☐ 1TB         (42) │    │  │   ┌────┐   │ │   ┌────┐   │ │   ┌────┐   │     │  │
│  │                     │    │  │   │    │   │ │   │    │   │ │   │    │   │     │  │
│  │  RAM            [+] │    │  │   │ 📱 │   │ │   │ 📱 │   │ │   │ 📱 │   │     │  │
│  │                     │    │  │   │    │   │ │   │    │   │ │   │    │   │     │  │
│  │  Özellikler     [+] │    │  │   └────┘   │ │   └────┘   │ │   └────┘   │     │  │
│  │  ☐ 5G Destekli      │    │  │            │ │            │ │            │     │  │
│  │  ☐ Kablosuz Şarj    │    │  │ OnePlus 12 │ │ Google     │ │ Huawei     │     │  │
│  │  ☐ Su Geçirmez      │    │  │            │ │ Pixel 8    │ │ P60 Pro    │     │  │
│  │                     │    │  │ ★★★★☆ 4.6  │ │ ★★★★★ 4.7  │ │ ★★★★☆ 4.4  │     │  │
│  │  Kargo           [+]│    │  │            │ │            │ │            │     │  │
│  │  ☐ Ücretsiz Kargo   │    │  │ ₺42.999    │ │ ₺35.999    │ │ ₺38.999    │     │  │
│  │                     │    │  │ 6 satıcı   │ │ 9 satıcı   │ │ 5 satıcı   │     │  │
│  │  [Filtreleri Temizle]│   │  └────────────┘ └────────────┘ └────────────┘     │  │
│  │                     │    │                                                    │  │
│  └─────────────────────┘    │  ────────────── Sayfa 1 / 52 ──────────────────    │  │
│                             │  [◀ Önceki]  [1] [2] [3] ... [52]  [Sonraki ▶]     │  │
│                             └───────────────────────────────────────────────────┘  │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

#### Ürün Detay Sayfası

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  🏠 > Elektronik > Cep Telefonu > Samsung Galaxy S24 Ultra                          │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ┌─────────────────────────────────┐  ┌──────────────────────────────────────────┐ │
│  │                                 │  │  SAMSUNG                                  │ │
│  │      ┌───────────────────┐      │  │                                          │ │
│  │      │                   │      │  │  Samsung Galaxy S24 Ultra 256GB          │ │
│  │      │                   │      │  │  Titanium Siyah                          │ │
│  │      │                   │      │  │                                          │ │
│  │      │    📱             │      │  │  ★★★★★ 4.8 (342 değerlendirme)           │ │
│  │      │                   │      │  │                                          │ │
│  │      │                   │      │  │  ─────────────────────────────────────   │ │
│  │      │                   │      │  │                                          │ │
│  │      └───────────────────┘      │  │  Fiyat: ₺54.999 - ₺59.999                │ │
│  │                                 │  │  12 satıcıdan teklifler                  │ │
│  │  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐│  │                                          │ │
│  │  │     │ │     │ │     │ │     ││  │  ┌─────────────────────────────────────┐ │ │
│  │  │  1  │ │  2  │ │  3  │ │  4  ││  │  │ 🏆 BuyBox Kazananı: TechStore       │ │ │
│  │  │     │ │     │ │     │ │     ││  │  │                                     │ │ │
│  │  └─────┘ └─────┘ └─────┘ └─────┘│  │  │    ₺54.999                          │ │ │
│  │                                 │  │  │    ✓ Ücretsiz Kargo                 │ │ │
│  │                                 │  │  │    ✓ Yarın Teslim                   │ │ │
│  └─────────────────────────────────┘  │  │                                     │ │ │
│                                       │  │  [  SEPETE EKLE  ] [♡ Favorilere]   │ │ │
│                                       │  │                                     │ │ │
│                                       │  └─────────────────────────────────────┘ │ │
│                                       │                                          │ │
│                                       │  [Diğer 11 Satıcıyı Gör ▼]               │ │
│                                       │                                          │ │
│                                       │  ─────────────────────────────────────   │ │
│                                       │                                          │ │
│                                       │  ÖZELLİKLER                              │ │
│                                       │  • Ekran: 6.8" Dynamic AMOLED 2X        │ │
│                                       │  • İşlemci: Snapdragon 8 Gen 3          │ │
│                                       │  • RAM: 12GB                            │ │
│                                       │  • Dahili Hafıza: 256GB                 │ │
│                                       │  • Kamera: 200MP + 12MP + 50MP + 10MP   │ │
│                                       │  • Batarya: 5000mAh                     │ │
│                                       └──────────────────────────────────────────┘ │
│                                                                                     │
├─────────────────────────────────────────────────────────────────────────────────────┤
│  [📋 Ürün Açıklaması] [📊 Teknik Özellikler] [⭐ Değerlendirmeler] [❓ S.S.S]       │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ÜRÜN AÇIKLAMASI                                                                    │
│                                                                                     │
│  Samsung Galaxy S24 Ultra, Galaxy AI ile geleceği bugünden yaşatıyor.              │
│  200MP kamera sensörü, S Pen desteği ve titanyum çerçevesi ile premium             │
│  deneyim sunuyor...                                                                │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

#### Satıcı Mağaza Sayfası

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐   │
│  │  ████████████████████████  TECHSTORE İSTANBUL  ████████████████████████████  │   │
│  │                           Elektronik & Teknoloji                             │   │
│  └─────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  ┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐     │
│  │        ┌────┐        │  │                      │  │                      │     │
│  │        │    │        │  │  ★★★★★ 4.5           │  │  📍 İstanbul, Bağcılar│     │
│  │        │LOGO│        │  │  1.250 değerlendirme │  │                      │     │
│  │        │    │        │  │                      │  │  📦 3.542 ürün       │     │
│  │        └────┘        │  │  ✓ Doğrulanmış Satıcı│  │                      │     │
│  │                      │  │  ✓ Premium Üye       │  │  ⏱ Ortalama Kargo:   │     │
│  │                      │  │                      │  │    1.2 gün           │     │
│  └──────────────────────┘  └──────────────────────┘  └──────────────────────┘     │
│                                                                                     │
│  [🏪 Tüm Ürünler] [📱 Cep Telefonu] [💻 Bilgisayar] [🎧 Aksesuar] [📞 İletişim]    │
│                                                                                     │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  ÖNE ÇIKAN ÜRÜNLER                                           [Tümünü Gör ▶]       │
│                                                                                     │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐       │
│  │   ┌────┐   │ │   ┌────┐   │ │   ┌────┐   │ │   ┌────┐   │ │   ┌────┐   │       │
│  │   │ 📱 │   │ │   │ 💻 │   │ │   │ 🎧 │   │ │   │ ⌚ │   │ │   │ 📷 │   │       │
│  │   └────┘   │ │   └────┘   │ │   └────┘   │ │   └────┘   │ │   └────┘   │       │
│  │            │ │            │ │            │ │            │ │            │       │
│  │ Galaxy S24 │ │ MacBook    │ │ AirPods    │ │ Apple      │ │ Canon      │       │
│  │ Ultra      │ │ Pro 14"    │ │ Pro 2      │ │ Watch S9   │ │ EOS R6     │       │
│  │            │ │            │ │            │ │            │ │            │       │
│  │ ₺54.999    │ │ ₺89.999    │ │ ₺8.999     │ │ ₺19.999    │ │ ₺75.999    │       │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘ └────────────┘       │
│                                                                                     │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│  SATIŞ İSTATİSTİKLERİ                                                              │
│                                                                                     │
│  ┌─────────────────────────┐  ┌─────────────────────────┐  ┌─────────────────────┐ │
│  │  Toplam Satış           │  │  Sipariş Karşılama      │  │  İade Oranı         │ │
│  │  ████████████░░         │  │  █████████████████      │  │  ██░░░░░░░░░░░      │ │
│  │  15.234 sipariş         │  │  %98.5                  │  │  %2.1               │ │
│  └─────────────────────────┘  └─────────────────────────┘  └─────────────────────┘ │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

#### Filtre Paneli - Mobil Görünüm

```
┌─────────────────────────────┐
│  ◀ Filtreler         [✓ Uygula] │
├─────────────────────────────┤
│                             │
│  ┌─────────────────────────┐│
│  │ Seçili Filtreler:       ││
│  │ [Samsung ✕] [Apple ✕]   ││
│  │ [128GB ✕] [256GB ✕]     ││
│  │         [Temizle]       ││
│  └─────────────────────────┘│
│                             │
│  ▼ Marka                    │
│  ├─────────────────────────┤│
│  │ 🔍 Marka ara...         ││
│  │                         ││
│  │ ☑ Samsung         (342) ││
│  │ ☑ Apple           (287) ││
│  │ ☐ Xiaomi          (198) ││
│  │ ☐ Huawei          (156) ││
│  │ ☐ OnePlus          (89) ││
│  │ ☐ Google           (67) ││
│  │ ☐ Oppo             (54) ││
│  │ ☐ Realme           (43) ││
│  │                         ││
│  │ [+ 12 marka daha]       ││
│  └─────────────────────────┘│
│                             │
│  ▼ Fiyat Aralığı           │
│  ├─────────────────────────┤│
│  │                         ││
│  │   ₺0    ───●───    ₺100K││
│  │                         ││
│  │  Min: [₺ 5.000 ]        ││
│  │  Max: [₺ 60.000]        ││
│  │                         ││
│  └─────────────────────────┘│
│                             │
│  ▶ Dahili Hafıza      (5)  │
│  ▶ RAM                (4)  │
│  ▶ Ekran Boyutu       (6)  │
│  ▶ Kamera             (5)  │
│  ▶ Batarya            (3)  │
│  ▶ Renk               (12) │
│                             │
│  ┌─────────────────────────┐│
│  │                         ││
│  │  [  FİLTRELERİ UYGULA  ]││
│  │                         ││
│  │     789 ürün bulundu    ││
│  │                         ││
│  └─────────────────────────┘│
│                             │
└─────────────────────────────┘
```

---

### 7. Responsive Tasarım Kuralları

```python
# tr_tradehub/frontend/responsive_config.py
"""
Responsive tasarım breakpoint'leri ve kuralları.
"""

BREAKPOINTS = {
    "xs": 0,       # < 576px  - Mobil (portrait)
    "sm": 576,     # >= 576px - Mobil (landscape)
    "md": 768,     # >= 768px - Tablet
    "lg": 992,     # >= 992px - Desktop
    "xl": 1200,    # >= 1200px - Large desktop
    "xxl": 1400    # >= 1400px - Extra large desktop
}

GRID_CONFIG = {
    "products_per_row": {
        "xs": 1,   # 1 ürün/satır
        "sm": 2,   # 2 ürün/satır
        "md": 3,   # 3 ürün/satır
        "lg": 4,   # 4 ürün/satır
        "xl": 5,   # 5 ürün/satır
        "xxl": 6   # 6 ürün/satır
    },
    "sidebar_visible": {
        "xs": False,  # Gizli - Bottom sheet olarak göster
        "sm": False,
        "md": False,
        "lg": True,   # Görünür
        "xl": True,
        "xxl": True
    },
    "filter_panel_width": {
        "lg": "280px",
        "xl": "300px",
        "xxl": "320px"
    }
}

IMAGE_SIZES = {
    "thumbnail": {
        "width": 150,
        "height": 150,
        "quality": 80
    },
    "card": {
        "width": 300,
        "height": 300,
        "quality": 85
    },
    "detail": {
        "width": 800,
        "height": 800,
        "quality": 90
    },
    "zoom": {
        "width": 1600,
        "height": 1600,
        "quality": 95
    }
}

# CSS Media Query örneği
MEDIA_QUERIES_CSS = """
/* Mobil (xs) */
@media (max-width: 575.98px) {
    .product-grid {
        grid-template-columns: 1fr;
    }
    .filter-sidebar {
        display: none;
    }
    .filter-button-mobile {
        display: block;
    }
}

/* Tablet (md) */
@media (min-width: 768px) and (max-width: 991.98px) {
    .product-grid {
        grid-template-columns: repeat(3, 1fr);
    }
    .filter-sidebar {
        display: none;
    }
}

/* Desktop (lg+) */
@media (min-width: 992px) {
    .product-grid {
        grid-template-columns: repeat(4, 1fr);
    }
    .filter-sidebar {
        display: block;
        width: 280px;
    }
    .filter-button-mobile {
        display: none;
    }
}
"""
```

---

### 8. Scheduled Jobs (Zamanlanmış Görevler)

```python
# tr_tradehub/hooks.py (excerpt)

scheduler_events = {
    "hourly": [
        # SEO sitemap güncelleme
        "tr_tradehub.frontend.seo.update_sitemap",

        # Filtre cache yenileme
        "tr_tradehub.frontend.filters.refresh_popular_filter_caches"
    ],
    "daily": [
        # PWA önbellek versiyonu güncelleme
        "tr_tradehub.frontend.pwa.update_cache_version",

        # SEO meta tag eksiklerini kontrol et
        "tr_tradehub.frontend.seo.check_missing_meta_tags",

        # Kullanılmayan görsel temizliği
        "tr_tradehub.frontend.assets.cleanup_orphan_images"
    ],
    "weekly": [
        # Segment performans raporu
        "tr_tradehub.frontend.segments.generate_segment_report",

        # UI kullanım analitiği
        "tr_tradehub.frontend.analytics.generate_ui_usage_report"
    ],
    "cron": {
        # Her 15 dakikada - trend ürün listelerini güncelle
        "*/15 * * * *": [
            "tr_tradehub.frontend.lists.update_trending_products"
        ],

        # Her gece 03:00 - ürün görseli optimizasyonu
        "0 3 * * *": [
            "tr_tradehub.frontend.assets.optimize_product_images"
        ]
    }
}


# Scheduled job implementations
def update_sitemap():
    """
    XML sitemap'i güncelle.
    """
    from tr_tradehub.frontend.seo import SitemapGenerator

    generator = SitemapGenerator()
    generator.generate()

    frappe.db.commit()
    return "Sitemap updated successfully"


def refresh_popular_filter_caches():
    """
    Popüler kategorilerin filtre cache'lerini yenile.
    """
    # En çok ziyaret edilen 50 kategori
    popular_categories = frappe.db.sql("""
        SELECT category, COUNT(*) as visits
        FROM `tabPage View Log`
        WHERE page_type = 'Category'
        AND creation > DATE_SUB(NOW(), INTERVAL 24 HOUR)
        GROUP BY category
        ORDER BY visits DESC
        LIMIT 50
    """, as_dict=True)

    for cat in popular_categories:
        try:
            engine = FilterGeneratorEngine(cat.category)
            engine.get_filters(include_counts=True)
        except Exception as e:
            frappe.log_error(f"Filter cache refresh error for {cat.category}: {str(e)}")

    return f"Refreshed {len(popular_categories)} category filter caches"
```

---

## Kabul Kriterleri

### Fonksiyonel Gereksinimler

| # | Kriter | Test Yöntemi | Beklenen Sonuç |
|---|--------|--------------|----------------|
| 1 | Filter Config oluşturulabilmeli | Form testi | Kategori bazlı filtre tanımı yapılabilmeli |
| 2 | Filtre seçenekleri dinamik yüklenmeli | API testi | Seçenekler ve sayılar doğru gelmeli |
| 3 | Segment bazlı filtre görünürlüğü çalışmalı | Manuel test | Farklı segmentlere farklı filtreler |
| 4 | SEO meta tagları render edilmeli | HTML kontrolü | Title, description, OG tagları mevcut |
| 5 | JSON-LD yapısal veri doğru olmalı | Google Rich Results Test | Geçerli yapısal veri |
| 6 | PWA manifest erişilebilir olmalı | /manifest.json | Geçerli manifest dosyası |
| 7 | Service Worker kayıt olmalı | DevTools SW paneli | SW aktif ve çalışır durumda |
| 8 | DocType Guide gösterilmeli | Form açma | İlgili kılavuz görüntülenmeli |
| 9 | JSON Field Widget çalışmalı | Form testi | JSON editör düzgün çalışmalı |
| 10 | Liste şablonu uygulanmalı | List View açma | Özelleştirilmiş görünüm |
| 11 | Offline sayfa çalışmalı | Çevrimdışı test | Offline.html gösterilmeli |
| 12 | Push bildirim alınabilmeli | Bildirim testi | Bildirim başarıyla alınmalı |

### Teknik Gereksinimler

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Tüm 9 DocType oluşturulmalı | `bench --site [site] list-doctypes tr_tradehub` |
| 2 | Filter cache süresi konfigüre edilebilmeli | Cache ayarları kontrolü |
| 3 | Lighthouse SEO skoru >= 90 olmalı | Lighthouse audit |
| 4 | PWA skoru >= 90 olmalı | Lighthouse PWA audit |
| 5 | Core Web Vitals karşılanmalı | PageSpeed Insights |
| 6 | Responsive breakpoint'ler çalışmalı | Farklı ekran boyutları |

### Performans Gereksinimleri

| # | Kriter | Test Yöntemi |
|---|--------|--------------|
| 1 | Filter API yanıt süresi < 200ms | Performance monitoring |
| 2 | Sayfa yüklenme süresi < 3 saniye | Lighthouse |
| 3 | First Contentful Paint < 1.5 saniye | Core Web Vitals |
| 4 | Largest Contentful Paint < 2.5 saniye | Core Web Vitals |
| 5 | Cumulative Layout Shift < 0.1 | Core Web Vitals |

---

## Notlar

### Entegrasyon Notları

1. **CDN Entegrasyonu**: Görsel ve statik varlıklar için Cloudflare veya benzeri CDN kullanılmalı.

2. **Analytics Entegrasyonu**: Google Analytics 4 ve/veya Plausible Analytics entegrasyonu.

3. **A/B Testing**: UI değişiklikleri için A/B test altyapısı planlanmalı.

### Performans Notları

1. **Görsel Optimizasyonu**: WebP formatı tercih edilmeli, lazy loading uygulanmalı.

2. **Bundle Splitting**: JavaScript dosyaları route bazlı ayrılmalı.

3. **Critical CSS**: Above-the-fold CSS inline edilmeli.

4. **Prefetch**: Olası sonraki sayfa kaynaklarını önceden yükle.

### Erişilebilirlik Notları

1. **WCAG 2.1 AA** standartlarına uyum sağlanmalı.

2. **Klavye Navigasyonu**: Tüm interaktif elementler klavye ile erişilebilir olmalı.

3. **Screen Reader Desteği**: ARIA etiketleri düzgün kullanılmalı.

4. **Renk Kontrastı**: Minimum 4.5:1 kontrast oranı sağlanmalı.

### Güvenlik Notları

1. **CSP Header**: Content Security Policy uygulanmalı.

2. **XSS Koruması**: Tüm kullanıcı girdileri sanitize edilmeli.

3. **HTTPS**: Tüm kaynaklar HTTPS üzerinden yüklenmeli.

---

## API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/api/method/tr_tradehub.frontend.filters.get_category_filters` | GET | Kategori filtrelerini getir |
| `/api/method/tr_tradehub.frontend.filters.apply_filters` | POST | Filtreleri uygula ve sonuçları getir |
| `/api/method/tr_tradehub.frontend.seo.get_seo_meta` | GET | Sayfa SEO meta bilgilerini getir |
| `/api/method/tr_tradehub.frontend.seo.get_json_ld` | GET | JSON-LD yapısal verisini getir |
| `/api/method/tr_tradehub.frontend.guides.get_doctype_guides` | GET | DocType kılavuzlarını getir |
| `/api/method/tr_tradehub.frontend.guides.mark_helpful` | POST | Kılavuzu faydalı işaretle |
| `/api/method/tr_tradehub.frontend.segments.get_user_segment` | GET | Kullanıcı segmentini getir |
| `/api/method/tr_tradehub.frontend.pwa.get_manifest` | GET | PWA manifest dosyasını getir |
| `/api/method/tr_tradehub.frontend.pwa.subscribe_push` | POST | Push bildirimlere abone ol |
| `/api/method/tr_tradehub.frontend.lists.get_list_template` | GET | Liste görünüm şablonunu getir |
| `/api/method/tr_tradehub.frontend.ui.get_theme_config` | GET | Tema yapılandırmasını getir |

---

*Döküman Versiyonu: 1.0*
*Son Güncelleme: 2026-02-01*
*Modül: Frontend & UX (020)*
