# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Field Generators Module

Provides field-type specific generators for all Frappe fieldtypes with
Turkish locale support. These generators are used as fallbacks when AI
generation is unavailable or for specific field types that need deterministic
values (like TC Kimlik, barcodes, etc.)

Supported fieldtypes:
- Data, Int, Float, Currency, Percent
- Date, Datetime, Time, Duration
- Select, Link, Table, Table MultiSelect
- Check, Text, Small Text, Long Text, Text Editor
- Attach, Attach Image, Image
- Barcode, Color, Geolocation
- Phone, Rating, Signature, Code, Markdown Editor, HTML Editor
- Password, Read Only

Turkish locale support:
- Names (first names, last names)
- Cities (81 provinces)
- Phone numbers (+90 5XX XXX XX XX format)
- TC Kimlik (valid 11-digit national ID numbers)
- Addresses
"""

import random
import string
import uuid
from datetime import datetime, date, time, timedelta
from typing import Any, Dict, List, Optional, Union

import frappe
from frappe import _

# =============================================================================
# TURKISH LOCALE DATA
# =============================================================================

# Common Turkish first names (male and female)
TURKISH_FIRST_NAMES = [
    # Male names
    "Ahmet", "Mehmet", "Mustafa", "Ali", "Hasan", "Huseyin", "Ibrahim",
    "Ismail", "Osman", "Yusuf", "Murat", "Fatih", "Emre", "Burak", "Serkan",
    "Kemal", "Cemal", "Selim", "Erkan", "Volkan", "Tolga", "Baris", "Cem",
    "Deniz", "Kaan", "Arda", "Berkay", "Efe", "Yigit", "Omer", "Caner",
    "Onur", "Ugur", "Taner", "Hakan", "Sinan", "Erdem", "Koray", "Alp",
    # Female names
    "Fatma", "Ayse", "Emine", "Hatice", "Zeynep", "Elif", "Merve", "Busra",
    "Esra", "Seda", "Derya", "Gamze", "Ozge", "Ebru", "Pinar", "Tugba",
    "Ceren", "Eda", "Yasemin", "Gulsen", "Sibel", "Sevgi", "Melek", "Dilara",
    "Selin", "Irem", "Ecrin", "Defne", "Azra", "Ayla", "Nil", "Cansu",
    "Burcu", "Asli", "Beyza", "Duygu", "Naz", "Beren", "Ada", "Ela",
]

# Common Turkish last names
TURKISH_LAST_NAMES = [
    "Yilmaz", "Kaya", "Demir", "Celik", "Sahin", "Yildiz", "Yildirim",
    "Ozturk", "Aydin", "Ozdemir", "Arslan", "Dogan", "Kilic", "Aslan",
    "Cetin", "Kara", "Koc", "Kurt", "Ozkan", "Simsek", "Polat", "Korkmaz",
    "Tekin", "Cinar", "Erdogan", "Aksoy", "Acar", "Unal", "Gunes", "Koç",
    "Karaca", "Bulut", "Aktas", "Tas", "Sezer", "Kaplan", "Erdem", "Bozkurt",
    "Keskin", "Turan", "Oztürk", "Avci", "Sen", "Yalcin", "Candan", "Topal",
    "Yuksel", "Akbas", "Gul", "Bayrak", "Eren", "Turkmen", "Bakir", "Kose",
    "Altun", "Aksu", "Ekici", "Usta", "Bayram", "Karagoz", "Peker", "Ates",
]

# All 81 Turkish provinces (cities)
TURKISH_CITIES = [
    "Adana", "Adiyaman", "Afyonkarahisar", "Agri", "Aksaray", "Amasya",
    "Ankara", "Antalya", "Ardahan", "Artvin", "Aydin", "Balikesir",
    "Bartin", "Batman", "Bayburt", "Bilecik", "Bingol", "Bitlis", "Bolu",
    "Burdur", "Bursa", "Canakkale", "Cankiri", "Corum", "Denizli",
    "Diyarbakir", "Duzce", "Edirne", "Elazig", "Erzincan", "Erzurum",
    "Eskisehir", "Gaziantep", "Giresun", "Gumushane", "Hakkari", "Hatay",
    "Igdir", "Isparta", "Istanbul", "Izmir", "Kahramanmaras", "Karabuk",
    "Karaman", "Kars", "Kastamonu", "Kayseri", "Kilis", "Kirikkale",
    "Kirklareli", "Kirsehir", "Kocaeli", "Konya", "Kutahya", "Malatya",
    "Manisa", "Mardin", "Mersin", "Mugla", "Mus", "Nevsehir", "Nigde",
    "Ordu", "Osmaniye", "Rize", "Sakarya", "Samsun", "Sanliurfa", "Siirt",
    "Sinop", "Sirnak", "Sivas", "Tekirdag", "Tokat", "Trabzon", "Tunceli",
    "Usak", "Van", "Yalova", "Yozgat", "Zonguldak",
]

# Turkish districts (ilce) by major cities
TURKISH_DISTRICTS = {
    "Istanbul": [
        "Kadikoy", "Besiktas", "Sisli", "Uskudar", "Fatih", "Beyoglu",
        "Bakirkoy", "Maltepe", "Kartal", "Pendik", "Sariyer", "Atasehir",
        "Umraniye", "Bahcelievler", "Bayrampasa", "Zeytinburnu", "Eyup",
    ],
    "Ankara": [
        "Cankaya", "Kecioren", "Yenimahalle", "Mamak", "Etimesgut",
        "Sincan", "Altindag", "Pursaklar", "Golbasi", "Polatli",
    ],
    "Izmir": [
        "Konak", "Karsiyaka", "Bornova", "Buca", "Cigli", "Bayrakli",
        "Gaziemir", "Narlidere", "Balcova", "Cesme", "Urla",
    ],
}

# Turkish street name patterns
TURKISH_STREET_NAMES = [
    "Ataturk", "Cumhuriyet", "Istiklal", "Fevzi Cakmak", "Inonu",
    "Gazi Mustafa Kemal", "Barbaros", "Fatih Sultan Mehmet", "Kurtulus",
    "Zafer", "Birlik", "Guven", "Ozgurlik", "Baris", "Dostluk",
    "Yeni", "Eski", "Merkez", "Sahil", "Deniz", "Park", "Bahce",
]

TURKISH_STREET_TYPES = ["Caddesi", "Sokak", "Bulvari", "Yolu"]

# Common Turkish company name parts
TURKISH_COMPANY_PREFIXES = [
    "Anadolu", "Turkiye", "Akdeniz", "Ege", "Marmara", "Karadeniz",
    "Yildiz", "Guneş", "Ay", "Deniz", "Doga", "Yeşil", "Mavi", "Altin",
]

TURKISH_COMPANY_SUFFIXES = [
    "Holding", "Grup", "Sanayi", "Ticaret", "Insaat", "Gida", "Tekstil",
    "Otomotiv", "Enerji", "Teknoloji", "Danismanlik", "Turizm", "Lojistik",
]

TURKISH_COMPANY_TYPES = ["A.S.", "Ltd. Sti.", "Koll. Sti."]

# =============================================================================
# TC KIMLIK NUMBER GENERATION
# =============================================================================


def generate_tc_kimlik() -> str:
    """
    Generate a valid Turkish national ID number (TC Kimlik No).

    TC Kimlik is an 11-digit number with specific validation rules:
    - First digit cannot be 0
    - 10th digit = ((d1+d3+d5+d7+d9)*7 - (d2+d4+d6+d8)) mod 10
    - 11th digit = (d1+d2+d3+d4+d5+d6+d7+d8+d9+d10) mod 10

    Returns:
        str: A valid 11-digit TC Kimlik number
    """
    # Generate first 9 random digits (first cannot be 0)
    digits = [random.randint(1, 9)]  # First digit 1-9
    for _ in range(8):
        digits.append(random.randint(0, 9))

    # Calculate 10th digit
    odd_sum = digits[0] + digits[2] + digits[4] + digits[6] + digits[8]
    even_sum = digits[1] + digits[3] + digits[5] + digits[7]
    digit_10 = (odd_sum * 7 - even_sum) % 10
    digits.append(digit_10)

    # Calculate 11th digit
    digit_11 = sum(digits) % 10
    digits.append(digit_11)

    return "".join(str(d) for d in digits)


def validate_tc_kimlik(tc_no: str) -> bool:
    """
    Validate a TC Kimlik number.

    Args:
        tc_no: The TC Kimlik number to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not tc_no or len(tc_no) != 11:
        return False

    if not tc_no.isdigit():
        return False

    if tc_no[0] == "0":
        return False

    digits = [int(d) for d in tc_no]

    # Validate 10th digit
    odd_sum = digits[0] + digits[2] + digits[4] + digits[6] + digits[8]
    even_sum = digits[1] + digits[3] + digits[5] + digits[7]
    expected_10 = (odd_sum * 7 - even_sum) % 10

    if digits[9] != expected_10:
        return False

    # Validate 11th digit
    expected_11 = sum(digits[:10]) % 10

    if digits[10] != expected_11:
        return False

    return True


# =============================================================================
# TURKISH PHONE NUMBER GENERATION
# =============================================================================


def generate_turkish_phone(formatted: bool = True) -> str:
    """
    Generate a valid Turkish mobile phone number.

    Turkish mobile numbers format: +90 5XX XXX XX XX
    Valid prefixes: 530-539, 540-549, 550-559, 560-569, 501-509

    Args:
        formatted: If True, return formatted with spaces

    Returns:
        str: Turkish phone number
    """
    # Valid Turkish mobile prefixes (after 5)
    valid_second_digits = [0, 1, 3, 4, 5, 6]
    second_digit = random.choice(valid_second_digits)
    third_digit = random.randint(0, 9)

    # Generate remaining 7 digits
    remaining = "".join(str(random.randint(0, 9)) for _ in range(7))

    phone = f"5{second_digit}{third_digit}{remaining}"

    if formatted:
        return f"+90 {phone[:3]} {phone[3:6]} {phone[6:8]} {phone[8:10]}"
    else:
        return f"+90{phone}"


# =============================================================================
# BARCODE GENERATION
# =============================================================================


def generate_ean13_barcode() -> str:
    """
    Generate a valid EAN-13 barcode with correct check digit.

    EAN-13 format: 12 digits + 1 check digit
    Check digit = (10 - ((sum of odd positions + 3 * sum of even positions) mod 10)) mod 10

    Returns:
        str: A valid 13-digit EAN-13 barcode
    """
    # Generate 12 random digits (first is country code, 869 for Turkey)
    digits = [8, 6, 9]  # Turkey country code
    for _ in range(9):
        digits.append(random.randint(0, 9))

    # Calculate check digit
    odd_sum = sum(digits[i] for i in range(0, 12, 2))
    even_sum = sum(digits[i] for i in range(1, 12, 2))
    check_digit = (10 - ((odd_sum + 3 * even_sum) % 10)) % 10
    digits.append(check_digit)

    return "".join(str(d) for d in digits)


def generate_code128_barcode(length: int = 10) -> str:
    """
    Generate a Code 128 barcode value.

    Args:
        length: Length of the barcode value

    Returns:
        str: Alphanumeric barcode value
    """
    chars = string.ascii_uppercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))


# =============================================================================
# FIELDTYPE GENERATORS
# =============================================================================


def generate_data(
    field_info: Dict[str, Any],
    locale: str = "tr_TR",
    context: Optional[str] = None
) -> str:
    """
    Generate mock data for Data (text) fieldtype.

    Intelligently generates data based on field name patterns.

    Args:
        field_info: Field metadata dict
        locale: Locale code (tr_TR, en_US)
        context: Optional industry/business context

    Returns:
        str: Generated text value
    """
    fieldname = field_info.get("fieldname", "").lower()
    label = field_info.get("label", "").lower()
    length = field_info.get("length") or 140

    # Check for common patterns
    if any(x in fieldname for x in ["first_name", "firstname", "ad", "adi"]):
        return generate_turkish_first_name() if locale == "tr_TR" else generate_english_first_name()

    if any(x in fieldname for x in ["last_name", "lastname", "surname", "soyad", "soyadi"]):
        return generate_turkish_last_name() if locale == "tr_TR" else generate_english_last_name()

    if any(x in fieldname for x in ["full_name", "fullname", "name", "isim"]) and "company" not in fieldname:
        return generate_turkish_full_name() if locale == "tr_TR" else generate_english_full_name()

    if any(x in fieldname for x in ["email", "e_mail", "eposta"]):
        return generate_email(locale)

    if any(x in fieldname for x in ["phone", "mobile", "telefon", "tel", "gsm", "cep"]):
        return generate_turkish_phone() if locale == "tr_TR" else generate_phone(locale)

    if any(x in fieldname for x in ["tc_kimlik", "tckimlik", "tc_no", "kimlik_no", "identity"]):
        return generate_tc_kimlik()

    if any(x in fieldname for x in ["city", "sehir", "il"]):
        return random.choice(TURKISH_CITIES) if locale == "tr_TR" else generate_city(locale)

    if any(x in fieldname for x in ["district", "ilce"]):
        return generate_turkish_district()

    if any(x in fieldname for x in ["address", "adres"]):
        return generate_turkish_address() if locale == "tr_TR" else generate_address(locale)

    if any(x in fieldname for x in ["company", "firma", "sirket", "isletme"]):
        return generate_turkish_company_name() if locale == "tr_TR" else generate_company_name(locale)

    if any(x in fieldname for x in ["title", "baslik", "unvan"]):
        return generate_title(context)

    if any(x in fieldname for x in ["description", "aciklama", "desc"]):
        return generate_description(context, max_length=min(length, 200))

    if any(x in fieldname for x in ["code", "kod"]):
        return generate_code(length=min(10, length))

    if any(x in fieldname for x in ["sku", "stok_kodu", "urun_kodu"]):
        return generate_sku()

    if any(x in fieldname for x in ["barcode", "barkod"]):
        return generate_ean13_barcode()

    if any(x in fieldname for x in ["website", "url", "web"]):
        return generate_website()

    if any(x in fieldname for x in ["tax_id", "vergi_no", "vergi_numarasi"]):
        return generate_tax_id()

    # Default: generate random text
    return generate_random_text(min(50, length))


def generate_int(
    field_info: Dict[str, Any],
    min_val: int = 1,
    max_val: int = 1000
) -> int:
    """
    Generate mock data for Int fieldtype.

    Args:
        field_info: Field metadata dict
        min_val: Minimum value
        max_val: Maximum value

    Returns:
        int: Generated integer value
    """
    fieldname = field_info.get("fieldname", "").lower()

    # Context-aware ranges
    if any(x in fieldname for x in ["quantity", "qty", "miktar", "adet"]):
        return random.randint(1, 100)

    if any(x in fieldname for x in ["age", "yas"]):
        return random.randint(18, 80)

    if any(x in fieldname for x in ["year", "yil"]):
        return random.randint(2020, 2026)

    if any(x in fieldname for x in ["count", "sayi"]):
        return random.randint(0, 50)

    if any(x in fieldname for x in ["order", "sira", "priority", "oncelik"]):
        return random.randint(1, 10)

    return random.randint(min_val, max_val)


def generate_float(
    field_info: Dict[str, Any],
    min_val: float = 0.0,
    max_val: float = 1000.0,
    precision: int = 2
) -> float:
    """
    Generate mock data for Float fieldtype.

    Args:
        field_info: Field metadata dict
        min_val: Minimum value
        max_val: Maximum value
        precision: Decimal precision

    Returns:
        float: Generated float value
    """
    fieldname = field_info.get("fieldname", "").lower()

    # Context-aware ranges
    if any(x in fieldname for x in ["rate", "oran", "percentage", "yuzde"]):
        return round(random.uniform(0, 100), precision)

    if any(x in fieldname for x in ["weight", "agirlik", "kg"]):
        return round(random.uniform(0.1, 100), precision)

    if any(x in fieldname for x in ["height", "yukseklik", "width", "genislik", "length", "uzunluk"]):
        return round(random.uniform(1, 500), precision)

    if any(x in fieldname for x in ["latitude", "lat", "enlem"]):
        # Turkey latitude range: ~36 to ~42
        return round(random.uniform(36.0, 42.0), 6)

    if any(x in fieldname for x in ["longitude", "lng", "lon", "boylam"]):
        # Turkey longitude range: ~26 to ~45
        return round(random.uniform(26.0, 45.0), 6)

    return round(random.uniform(min_val, max_val), precision)


def generate_currency(
    field_info: Dict[str, Any],
    min_val: float = 10.0,
    max_val: float = 10000.0
) -> float:
    """
    Generate mock data for Currency fieldtype.

    Args:
        field_info: Field metadata dict
        min_val: Minimum value
        max_val: Maximum value

    Returns:
        float: Generated currency value
    """
    fieldname = field_info.get("fieldname", "").lower()

    # Context-aware ranges
    if any(x in fieldname for x in ["price", "fiyat", "unit_price", "birim_fiyat"]):
        return round(random.uniform(10, 5000), 2)

    if any(x in fieldname for x in ["total", "toplam", "grand_total", "genel_toplam"]):
        return round(random.uniform(100, 50000), 2)

    if any(x in fieldname for x in ["tax", "vergi", "kdv"]):
        return round(random.uniform(10, 5000), 2)

    if any(x in fieldname for x in ["discount", "indirim"]):
        return round(random.uniform(0, 1000), 2)

    if any(x in fieldname for x in ["salary", "maas", "ucret"]):
        return round(random.uniform(15000, 100000), 2)

    return round(random.uniform(min_val, max_val), 2)


def generate_percent(
    field_info: Dict[str, Any],
    min_val: float = 0.0,
    max_val: float = 100.0
) -> float:
    """
    Generate mock data for Percent fieldtype.

    Args:
        field_info: Field metadata dict
        min_val: Minimum percentage
        max_val: Maximum percentage

    Returns:
        float: Generated percentage value
    """
    fieldname = field_info.get("fieldname", "").lower()

    # Context-aware ranges
    if any(x in fieldname for x in ["discount", "indirim"]):
        return round(random.uniform(0, 50), 2)

    if any(x in fieldname for x in ["tax", "vergi", "kdv"]):
        return round(random.choice([0, 1, 8, 10, 18, 20]), 2)

    if any(x in fieldname for x in ["progress", "ilerleme", "completion", "tamamlanma"]):
        return round(random.choice([0, 25, 50, 75, 100]), 2)

    if any(x in fieldname for x in ["margin", "kar"]):
        return round(random.uniform(5, 40), 2)

    return round(random.uniform(min_val, max_val), 2)


def generate_date(
    field_info: Dict[str, Any],
    date_range_type: str = "mixed",
    start_date: Optional[date] = None,
    end_date: Optional[date] = None
) -> str:
    """
    Generate mock data for Date fieldtype.

    Args:
        field_info: Field metadata dict
        date_range_type: "past", "present", "future", or "mixed"
        start_date: Optional specific start date
        end_date: Optional specific end date

    Returns:
        str: Generated date in YYYY-MM-DD format
    """
    today = date.today()

    if start_date and end_date:
        delta = (end_date - start_date).days
        random_days = random.randint(0, max(0, delta))
        result_date = start_date + timedelta(days=random_days)
    elif date_range_type == "past":
        random_days = random.randint(1, 365)
        result_date = today - timedelta(days=random_days)
    elif date_range_type == "future":
        random_days = random.randint(1, 365)
        result_date = today + timedelta(days=random_days)
    elif date_range_type == "present":
        random_days = random.randint(-30, 30)
        result_date = today + timedelta(days=random_days)
    else:  # mixed
        random_days = random.randint(-365, 365)
        result_date = today + timedelta(days=random_days)

    return result_date.strftime("%Y-%m-%d")


def generate_datetime(
    field_info: Dict[str, Any],
    date_range_type: str = "mixed"
) -> str:
    """
    Generate mock data for Datetime fieldtype.

    Args:
        field_info: Field metadata dict
        date_range_type: "past", "present", "future", or "mixed"

    Returns:
        str: Generated datetime in YYYY-MM-DD HH:MM:SS format
    """
    date_str = generate_date(field_info, date_range_type)
    time_str = generate_time(field_info)
    return f"{date_str} {time_str}"


def generate_time(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Time fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Generated time in HH:MM:SS format
    """
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    return f"{hour:02d}:{minute:02d}:{second:02d}"


def generate_duration(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Duration fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Generated duration in Frappe format (seconds as float)
    """
    # Generate duration in seconds (0 to 8 hours)
    hours = random.randint(0, 8)
    minutes = random.randint(0, 59)
    seconds = random.randint(0, 59)

    total_seconds = hours * 3600 + minutes * 60 + seconds
    return str(float(total_seconds))


def generate_select(
    field_info: Dict[str, Any],
    options: Optional[List[str]] = None
) -> str:
    """
    Generate mock data for Select fieldtype.

    Args:
        field_info: Field metadata dict containing select_options
        options: Override options list

    Returns:
        str: Selected option value
    """
    if options:
        select_options = options
    else:
        select_options = field_info.get("select_options", [])

    if not select_options:
        # Try to parse from options string
        options_str = field_info.get("options", "")
        if options_str:
            select_options = [opt.strip() for opt in options_str.split("\n") if opt.strip()]

    if select_options:
        return random.choice(select_options)

    return ""


def generate_link(
    field_info: Dict[str, Any],
    existing_values: Optional[List[str]] = None
) -> Optional[str]:
    """
    Generate mock data for Link fieldtype.

    If existing_values is provided, returns a random value from that list.
    Otherwise, attempts to fetch existing records from the linked DocType.

    Args:
        field_info: Field metadata dict
        existing_values: List of existing document names to choose from

    Returns:
        str: Selected document name, or None if no values available
    """
    if existing_values:
        return random.choice(existing_values)

    linked_doctype = field_info.get("options") or field_info.get("link_doctype")

    if not linked_doctype:
        return None

    try:
        # Fetch some existing records
        records = frappe.get_all(
            linked_doctype,
            limit=100,
            pluck="name"
        )

        if records:
            return random.choice(records)
    except Exception:
        pass

    return None


def generate_check(field_info: Dict[str, Any]) -> int:
    """
    Generate mock data for Check (boolean) fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        int: 0 or 1
    """
    # 70% chance of being checked for positive fields
    fieldname = field_info.get("fieldname", "").lower()

    if any(x in fieldname for x in ["enabled", "active", "is_active", "aktif"]):
        return 1 if random.random() < 0.8 else 0

    if any(x in fieldname for x in ["disabled", "pasif", "is_disabled"]):
        return 0 if random.random() < 0.8 else 1

    return random.choice([0, 1])


def generate_text(
    field_info: Dict[str, Any],
    max_length: int = 500
) -> str:
    """
    Generate mock data for Text/Small Text fieldtype.

    Args:
        field_info: Field metadata dict
        max_length: Maximum text length

    Returns:
        str: Generated text
    """
    fieldname = field_info.get("fieldname", "").lower()

    if any(x in fieldname for x in ["description", "aciklama"]):
        return generate_description(max_length=max_length)

    if any(x in fieldname for x in ["note", "not", "notes", "notlar"]):
        return generate_note()

    if any(x in fieldname for x in ["comment", "yorum"]):
        return generate_comment()

    if any(x in fieldname for x in ["address", "adres"]):
        return generate_turkish_address()

    return generate_random_text(max_length)


def generate_long_text(
    field_info: Dict[str, Any],
    max_length: int = 2000
) -> str:
    """
    Generate mock data for Long Text fieldtype.

    Args:
        field_info: Field metadata dict
        max_length: Maximum text length

    Returns:
        str: Generated long text
    """
    return generate_text(field_info, max_length)


def generate_text_editor(
    field_info: Dict[str, Any],
    include_html: bool = True
) -> str:
    """
    Generate mock data for Text Editor (HTML) fieldtype.

    Args:
        field_info: Field metadata dict
        include_html: Whether to include HTML tags

    Returns:
        str: Generated HTML content
    """
    paragraphs = []
    for _ in range(random.randint(2, 4)):
        text = generate_random_text(random.randint(100, 200))
        if include_html:
            paragraphs.append(f"<p>{text}</p>")
        else:
            paragraphs.append(text)

    if include_html:
        return "\n".join(paragraphs)
    else:
        return "\n\n".join(paragraphs)


def generate_markdown(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Markdown Editor fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Generated Markdown content
    """
    sections = []

    # Add a heading
    sections.append(f"# {generate_title()}")
    sections.append("")

    # Add paragraphs
    for i in range(random.randint(2, 3)):
        if i > 0:
            sections.append(f"## {generate_title()}")
        sections.append(generate_random_text(random.randint(100, 200)))
        sections.append("")

    # Maybe add a list
    if random.random() < 0.5:
        sections.append("### Items")
        for _ in range(random.randint(3, 5)):
            sections.append(f"- {generate_random_text(20)}")
        sections.append("")

    return "\n".join(sections)


def generate_code(
    field_info: Optional[Dict[str, Any]] = None,
    language: str = "python",
    length: int = 10
) -> str:
    """
    Generate mock data for Code fieldtype or code strings.

    Args:
        field_info: Field metadata dict
        language: Programming language
        length: Length for simple codes

    Returns:
        str: Generated code
    """
    if field_info:
        fieldname = field_info.get("fieldname", "").lower()

        # Check if it's a simple code field (SKU, product code, etc.)
        if any(x in fieldname for x in ["sku", "code", "kod", "ref"]):
            prefix = random.choice(["PRD", "SKU", "ITM", "REF"])
            return f"{prefix}-{random.randint(10000, 99999)}"

    # Generate simple alphanumeric code
    chars = string.ascii_uppercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def generate_color(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Color fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Hex color code
    """
    # Common colors with their hex values
    colors = [
        "#FF5733", "#33FF57", "#3357FF", "#FF33F5", "#33FFF5",
        "#F5FF33", "#FF8C33", "#8C33FF", "#33FF8C", "#FF3333",
        "#3333FF", "#33FF33", "#FFFF33", "#FF33FF", "#33FFFF",
        "#000000", "#FFFFFF", "#808080", "#C0C0C0", "#800000",
    ]
    return random.choice(colors)


def generate_geolocation(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Geolocation fieldtype.

    Generates coordinates within Turkey's boundaries.

    Args:
        field_info: Field metadata dict

    Returns:
        str: JSON string with lat/lng coordinates
    """
    import json

    # Turkey bounding box
    lat = round(random.uniform(36.0, 42.0), 6)
    lng = round(random.uniform(26.0, 45.0), 6)

    return json.dumps({
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "properties": {},
            "geometry": {
                "type": "Point",
                "coordinates": [lng, lat]
            }
        }]
    })


def generate_rating(field_info: Dict[str, Any]) -> float:
    """
    Generate mock data for Rating fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        float: Rating value (0-1 scale, where 1 = 5 stars)
    """
    # Frappe uses 0-1 scale (divide by 5 for display)
    # Bias towards higher ratings
    weights = [0.05, 0.1, 0.15, 0.30, 0.40]  # 1-5 stars probabilities
    rating = random.choices([1, 2, 3, 4, 5], weights=weights)[0]
    return rating / 5.0


def generate_attach(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Attach fieldtype.

    Returns a placeholder file path. Actual file should be created separately.

    Args:
        field_info: Field metadata dict

    Returns:
        str: File path placeholder
    """
    extensions = [".pdf", ".docx", ".xlsx", ".txt"]
    filename = f"document_{uuid.uuid4().hex[:8]}{random.choice(extensions)}"
    return f"/files/{filename}"


def generate_attach_image(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Attach Image fieldtype.

    Returns a placeholder image path. Actual image should be created separately.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Image path placeholder
    """
    extensions = [".jpg", ".png", ".jpeg"]
    filename = f"image_{uuid.uuid4().hex[:8]}{random.choice(extensions)}"
    return f"/files/{filename}"


def generate_signature(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Signature fieldtype.

    Returns a placeholder for signature image.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Signature placeholder
    """
    # Signature is typically stored as base64 data URL or file path
    return ""  # Empty for now, would need actual signature image


def generate_password(field_info: Dict[str, Any]) -> str:
    """
    Generate mock data for Password fieldtype.

    Args:
        field_info: Field metadata dict

    Returns:
        str: Generated password
    """
    # Generate a secure-looking password
    chars = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(chars) for _ in range(12))


# =============================================================================
# HELPER GENERATORS FOR TURKISH LOCALE
# =============================================================================


def generate_turkish_first_name() -> str:
    """Generate a random Turkish first name."""
    return random.choice(TURKISH_FIRST_NAMES)


def generate_turkish_last_name() -> str:
    """Generate a random Turkish last name."""
    return random.choice(TURKISH_LAST_NAMES)


def generate_turkish_full_name() -> str:
    """Generate a random Turkish full name."""
    return f"{generate_turkish_first_name()} {generate_turkish_last_name()}"


def generate_turkish_district() -> str:
    """Generate a random Turkish district name."""
    city = random.choice(list(TURKISH_DISTRICTS.keys()))
    return random.choice(TURKISH_DISTRICTS[city])


def generate_turkish_address() -> str:
    """Generate a random Turkish address."""
    street_name = random.choice(TURKISH_STREET_NAMES)
    street_type = random.choice(TURKISH_STREET_TYPES)
    building_no = random.randint(1, 150)
    apartment = random.randint(1, 20)
    city = random.choice(TURKISH_CITIES)

    district = ""
    if city in TURKISH_DISTRICTS:
        district = random.choice(TURKISH_DISTRICTS[city]) + ", "

    return f"{street_name} {street_type} No: {building_no} Daire: {apartment}, {district}{city}"


def generate_turkish_company_name() -> str:
    """Generate a random Turkish company name."""
    prefix = random.choice(TURKISH_COMPANY_PREFIXES)
    suffix = random.choice(TURKISH_COMPANY_SUFFIXES)
    company_type = random.choice(TURKISH_COMPANY_TYPES)
    return f"{prefix} {suffix} {company_type}"


# =============================================================================
# HELPER GENERATORS FOR ENGLISH LOCALE
# =============================================================================


def generate_english_first_name() -> str:
    """Generate a random English first name."""
    names = [
        "James", "John", "Robert", "Michael", "William", "David", "Richard",
        "Joseph", "Thomas", "Charles", "Mary", "Patricia", "Jennifer", "Linda",
        "Elizabeth", "Barbara", "Susan", "Jessica", "Sarah", "Karen", "Emma",
        "Olivia", "Ava", "Sophia", "Isabella", "Mia", "Charlotte", "Amelia",
    ]
    return random.choice(names)


def generate_english_last_name() -> str:
    """Generate a random English last name."""
    names = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
        "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
        "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
    ]
    return random.choice(names)


def generate_english_full_name() -> str:
    """Generate a random English full name."""
    return f"{generate_english_first_name()} {generate_english_last_name()}"


# =============================================================================
# GENERIC HELPER GENERATORS
# =============================================================================


def generate_email(locale: str = "tr_TR") -> str:
    """Generate a random email address."""
    if locale == "tr_TR":
        first = generate_turkish_first_name().lower()
        last = generate_turkish_last_name().lower()
        domains = ["gmail.com", "hotmail.com", "outlook.com", "yahoo.com", "yandex.com.tr"]
    else:
        first = generate_english_first_name().lower()
        last = generate_english_last_name().lower()
        domains = ["gmail.com", "hotmail.com", "outlook.com", "yahoo.com"]

    # Replace Turkish characters
    replacements = {
        "ş": "s", "ğ": "g", "ü": "u", "ö": "o", "ç": "c", "ı": "i",
        "Ş": "S", "Ğ": "G", "Ü": "U", "Ö": "O", "Ç": "C", "İ": "I"
    }
    for old, new in replacements.items():
        first = first.replace(old, new)
        last = last.replace(old, new)

    domain = random.choice(domains)
    separator = random.choice([".", "_", ""])
    number = random.randint(1, 99) if random.random() < 0.3 else ""

    return f"{first}{separator}{last}{number}@{domain}"


def generate_phone(locale: str = "en_US") -> str:
    """Generate a phone number for non-Turkish locales."""
    if locale == "tr_TR":
        return generate_turkish_phone()

    # US format
    area_code = random.randint(200, 999)
    exchange = random.randint(200, 999)
    subscriber = random.randint(1000, 9999)
    return f"+1 ({area_code}) {exchange}-{subscriber}"


def generate_city(locale: str = "en_US") -> str:
    """Generate a city name for non-Turkish locales."""
    if locale == "tr_TR":
        return random.choice(TURKISH_CITIES)

    us_cities = [
        "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
        "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose",
        "Austin", "Jacksonville", "Fort Worth", "Columbus", "Charlotte",
    ]
    return random.choice(us_cities)


def generate_address(locale: str = "en_US") -> str:
    """Generate an address for non-Turkish locales."""
    if locale == "tr_TR":
        return generate_turkish_address()

    street_num = random.randint(1, 9999)
    street_names = ["Main", "Oak", "Maple", "Cedar", "Pine", "Elm", "Washington", "Lake", "Hill"]
    street_types = ["Street", "Avenue", "Boulevard", "Drive", "Lane", "Road"]

    street = random.choice(street_names)
    street_type = random.choice(street_types)
    city = generate_city(locale)

    return f"{street_num} {street} {street_type}, {city}"


def generate_company_name(locale: str = "en_US") -> str:
    """Generate a company name for non-Turkish locales."""
    if locale == "tr_TR":
        return generate_turkish_company_name()

    prefixes = ["Global", "United", "National", "American", "Pacific", "Atlantic"]
    industries = ["Tech", "Solutions", "Industries", "Services", "Systems", "Group"]
    suffixes = ["Inc.", "LLC", "Corp.", "Ltd."]

    return f"{random.choice(prefixes)} {random.choice(industries)} {random.choice(suffixes)}"


def generate_title(context: Optional[str] = None) -> str:
    """Generate a title based on context."""
    if context:
        context_lower = context.lower()
        if "restoran" in context_lower or "restaurant" in context_lower:
            titles = ["Gunun Menusu", "Chef's Special", "Yeni Lezzet", "Ozel Tarif"]
        elif "giyim" in context_lower or "clothing" in context_lower:
            titles = ["Yeni Sezon", "Indirimli Urun", "Ozel Koleksiyon", "Limited Edition"]
        else:
            titles = ["Yeni Proje", "Onemli Guncelleme", "Haftalik Rapor", "Ozel Duyuru"]
        return random.choice(titles)

    titles = [
        "Proje Baslangici", "Yeni Kampanya", "Sistem Guncellemesi",
        "Haftalik Ozet", "Aylik Rapor", "Onemli Bilgilendirme",
    ]
    return random.choice(titles)


def generate_description(context: Optional[str] = None, max_length: int = 200) -> str:
    """Generate a description text."""
    descriptions = [
        "Bu urun/hizmet musterilerimiz icin ozenle hazirlanmistir.",
        "Kaliteli malzemeler ve profesyonel iscilik ile uretilmistir.",
        "Memnuniyet garantili, iade ve degisim hakki saklidir.",
        "Detayli bilgi icin musteri hizmetlerimizi arayabilirsiniz.",
        "En son teknoloji ve yontemler kullanilarak gelistirilmistir.",
    ]
    desc = random.choice(descriptions)
    return desc[:max_length] if len(desc) > max_length else desc


def generate_note() -> str:
    """Generate a note text."""
    notes = [
        "Bu kayit ile ilgili onemli bir not bulunmaktadir.",
        "Lutfen detaylari kontrol ediniz.",
        "Islem basariyla tamamlanmistir.",
        "Ek bilgi gerekebilir, takip edilmeli.",
        "Onay bekleyen islem mevcuttur.",
    ]
    return random.choice(notes)


def generate_comment() -> str:
    """Generate a comment text."""
    comments = [
        "Harika bir deneyim, tesekkurler!",
        "Hizli ve kaliteli hizmet.",
        "Beklentilerimi karsiladi.",
        "Gelisime acik noktalar mevcut.",
        "Genel olarak memnun kaldim.",
    ]
    return random.choice(comments)


def generate_random_text(max_length: int = 100) -> str:
    """Generate random text content."""
    words = [
        "lorem", "ipsum", "dolor", "sit", "amet", "consectetur", "adipiscing",
        "elit", "sed", "do", "eiusmod", "tempor", "incididunt", "ut", "labore",
        "et", "dolore", "magna", "aliqua", "enim", "ad", "minim", "veniam",
    ]

    result = []
    current_length = 0

    while current_length < max_length:
        word = random.choice(words)
        if current_length + len(word) + 1 > max_length:
            break
        result.append(word)
        current_length += len(word) + 1

    text = " ".join(result)
    if text:
        text = text[0].upper() + text[1:]

    return text


def generate_sku() -> str:
    """Generate a SKU (Stock Keeping Unit) code."""
    prefix = random.choice(["SKU", "PRD", "ITM", "ART"])
    middle = "".join(random.choices(string.ascii_uppercase, k=2))
    number = random.randint(10000, 99999)
    return f"{prefix}-{middle}{number}"


def generate_website() -> str:
    """Generate a website URL."""
    domains = ["example.com", "test.com", "demo.com", "sample.com"]
    prefixes = ["www.", "shop.", "store.", "app.", ""]
    return f"https://{random.choice(prefixes)}{random.choice(domains)}"


def generate_tax_id() -> str:
    """Generate a Turkish tax ID (Vergi Numarasi)."""
    # Turkish tax ID is 10 digits for companies
    return "".join(str(random.randint(0, 9)) for _ in range(10))


# =============================================================================
# MAIN GENERATOR DISPATCHER
# =============================================================================


FIELDTYPE_GENERATORS = {
    "Data": generate_data,
    "Int": generate_int,
    "Float": generate_float,
    "Currency": generate_currency,
    "Percent": generate_percent,
    "Date": generate_date,
    "Datetime": generate_datetime,
    "Time": generate_time,
    "Duration": generate_duration,
    "Select": generate_select,
    "Link": generate_link,
    "Check": generate_check,
    "Text": generate_text,
    "Small Text": generate_text,
    "Long Text": generate_long_text,
    "Text Editor": generate_text_editor,
    "Markdown Editor": generate_markdown,
    "Code": generate_code,
    "Color": generate_color,
    "Geolocation": generate_geolocation,
    "Rating": generate_rating,
    "Attach": generate_attach,
    "Attach Image": generate_attach_image,
    "Signature": generate_signature,
    "Password": generate_password,
    # Read-only types that don't need generation
    "Read Only": lambda fi: "",
    "HTML": lambda fi: "",
    "Heading": lambda fi: "",
    "Image": generate_attach_image,
    # Dynamic Link handled specially
    "Dynamic Link": lambda fi: "",
}


def generate_field_value(
    field_info: Dict[str, Any],
    locale: str = "tr_TR",
    context: Optional[str] = None,
    date_range_type: str = "mixed",
    existing_link_values: Optional[Dict[str, List[str]]] = None
) -> Any:
    """
    Generate a mock value for any Frappe field.

    This is the main entry point for field generation. It dispatches to the
    appropriate generator based on fieldtype and passes relevant context.

    Args:
        field_info: Field metadata dict with at least 'fieldname' and 'fieldtype'
        locale: Locale code (tr_TR, en_US)
        context: Industry/business context for more relevant data
        date_range_type: For date fields: "past", "present", "future", "mixed"
        existing_link_values: Dict mapping DocType names to lists of existing document names

    Returns:
        Generated value appropriate for the field type
    """
    fieldtype = field_info.get("fieldtype", "Data")
    generator = FIELDTYPE_GENERATORS.get(fieldtype)

    if not generator:
        # Fallback to Data type for unknown fieldtypes
        generator = generate_data

    # Handle special cases
    if fieldtype == "Data":
        return generator(field_info, locale, context)

    if fieldtype in ("Date", "Datetime"):
        return generator(field_info, date_range_type)

    if fieldtype == "Link":
        linked_doctype = field_info.get("options") or field_info.get("link_doctype")
        existing_values = None
        if existing_link_values and linked_doctype:
            existing_values = existing_link_values.get(linked_doctype)
        return generator(field_info, existing_values)

    if fieldtype in ("Text", "Small Text", "Long Text", "Text Editor"):
        return generator(field_info)

    if fieldtype in ("Int", "Float", "Currency", "Percent", "Check", "Rating", "Color"):
        return generator(field_info)

    if fieldtype == "Select":
        return generator(field_info)

    # Default call
    try:
        return generator(field_info)
    except TypeError:
        # Some generators don't take field_info
        return generator({})


def generate_document_data(
    doctype_name: str,
    fields: List[Dict[str, Any]],
    locale: str = "tr_TR",
    context: Optional[str] = None,
    date_range_type: str = "mixed",
    existing_link_values: Optional[Dict[str, List[str]]] = None,
    skip_readonly: bool = True
) -> Dict[str, Any]:
    """
    Generate mock data for an entire document.

    Args:
        doctype_name: Name of the DocType
        fields: List of field metadata dicts
        locale: Locale code
        context: Industry/business context
        date_range_type: For date fields
        existing_link_values: Dict of existing link values by DocType
        skip_readonly: Whether to skip read-only fields

    Returns:
        Dict with fieldname: value pairs
    """
    data = {}

    for field in fields:
        fieldname = field.get("fieldname")
        fieldtype = field.get("fieldtype")

        if not fieldname or not fieldtype:
            continue

        # Skip certain field types
        if fieldtype in ("Section Break", "Column Break", "Tab Break", "Fold", "Button"):
            continue

        # Skip read-only fields if requested
        if skip_readonly and field.get("read_only"):
            continue

        # Skip hidden fields (usually auto-calculated)
        if field.get("hidden"):
            continue

        # Generate value
        value = generate_field_value(
            field,
            locale=locale,
            context=context,
            date_range_type=date_range_type,
            existing_link_values=existing_link_values
        )

        if value is not None:
            data[fieldname] = value

    return data
