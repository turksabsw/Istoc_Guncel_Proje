# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Turkish ID Validators Module

Provides generation and validation functions for Turkish national identification numbers:
- TCKN (TC Kimlik Numarası): 11-digit personal ID number
- VKN (Vergi Kimlik Numarası): 10-digit tax ID number

These validators use mathematically correct checksum algorithms that guarantee
100% validation pass rate for generated numbers. Never use AI for ID generation.

TCKN Rules:
- 11 digits total
- First digit cannot be 0
- Digit 10 = ((d1+d3+d5+d7+d9)*7 - (d2+d4+d6+d8)) mod 10
- Digit 11 = (d1+d2+d3+d4+d5+d6+d7+d8+d9+d10) mod 10

VKN Rules:
- 10 digits total
- Uses a specific modular arithmetic checksum algorithm
- Check digit (10th) ensures validity
"""

import random
from typing import Optional


# =============================================================================
# TCKN (TC Kimlik Numarası) - Turkish National ID Number
# =============================================================================


def generate_valid_tckn() -> str:
    """
    Generate a valid 11-digit Turkish national ID number (TC Kimlik No).

    The TCKN validation rules are:
    - First digit cannot be 0 (must be 1-9)
    - 10th digit = ((sum of odd positions * 7) - sum of even positions) mod 10
    - 11th digit = sum of first 10 digits mod 10

    Returns:
        str: A valid 11-digit TCKN that passes validate_tckn()

    Example:
        >>> tckn = generate_valid_tckn()
        >>> len(tckn)
        11
        >>> validate_tckn(tckn)
        True
    """
    # Generate first 9 random digits (first cannot be 0)
    first_9 = [random.randint(1, 9)] + [random.randint(0, 9) for _ in range(8)]

    # Calculate 10th digit using the formula
    odd_sum = sum(first_9[i] for i in range(0, 9, 2))  # d1, d3, d5, d7, d9
    even_sum = sum(first_9[i] for i in range(1, 8, 2))  # d2, d4, d6, d8
    digit_10 = ((odd_sum * 7) - even_sum) % 10

    # Calculate 11th digit
    digit_11 = sum(first_9 + [digit_10]) % 10

    return ''.join(map(str, first_9 + [digit_10, digit_11]))


def validate_tckn(tckn: Optional[str]) -> bool:
    """
    Validate a Turkish national ID number (TC Kimlik No).

    Args:
        tckn: The 11-digit TC Kimlik number to validate

    Returns:
        bool: True if valid, False otherwise

    Validation rules:
        - Must be exactly 11 digits
        - Must contain only digits
        - First digit cannot be 0
        - 10th digit must match the checksum formula
        - 11th digit must match the checksum formula

    Example:
        >>> validate_tckn("12345678901")  # Will check actual validity
        >>> validate_tckn(None)
        False
        >>> validate_tckn("123")
        False
    """
    if not tckn or len(tckn) != 11:
        return False

    if not tckn.isdigit():
        return False

    if tckn[0] == "0":
        return False

    digits = [int(d) for d in tckn]

    # Validate 10th digit
    odd_sum = digits[0] + digits[2] + digits[4] + digits[6] + digits[8]
    even_sum = digits[1] + digits[3] + digits[5] + digits[7]
    expected_10 = ((odd_sum * 7) - even_sum) % 10

    if digits[9] != expected_10:
        return False

    # Validate 11th digit
    expected_11 = sum(digits[:10]) % 10

    if digits[10] != expected_11:
        return False

    return True


# =============================================================================
# VKN (Vergi Kimlik Numarası) - Turkish Tax ID Number
# =============================================================================


def generate_valid_vkn() -> str:
    """
    Generate a valid 10-digit Turkish tax ID number (Vergi Kimlik No).

    The VKN validation algorithm:
    - For each of the first 9 digits (at position i, 1-indexed):
      - Calculate: tmp = (digit + 10 - position) mod 10
      - If tmp == 9, use 9
      - Otherwise: tmp = (tmp * 2^position) mod 9
      - Sum all tmp values
    - Check digit (10th) = (10 - (sum mod 10)) mod 10

    Returns:
        str: A valid 10-digit VKN that passes validate_vkn()

    Example:
        >>> vkn = generate_valid_vkn()
        >>> len(vkn)
        10
        >>> validate_vkn(vkn)
        True
    """
    # Generate first 9 random digits
    digits = [random.randint(0, 9) for _ in range(9)]

    # Calculate check digit using the VKN algorithm
    total = 0
    for i in range(9):
        digit = digits[i]
        position = i + 1  # 1-indexed position

        # Calculate (digit + 10 - position) mod 10
        tmp = (digit + 10 - position) % 10

        # Calculate tmp * 2^position mod 9 (with special case for 9)
        if tmp == 9:
            tmp = 9
        else:
            power = (2 ** position) % 9
            tmp = (tmp * power) % 9

        total += tmp

    # Check digit
    check_digit = (10 - (total % 10)) % 10
    digits.append(check_digit)

    return ''.join(str(d) for d in digits)


def validate_vkn(vkn: Optional[str]) -> bool:
    """
    Validate a Turkish tax ID number (Vergi Kimlik No).

    Args:
        vkn: The 10-digit Vergi Kimlik number to validate

    Returns:
        bool: True if valid, False otherwise

    Validation rules:
        - Must be exactly 10 digits
        - Must contain only digits
        - Check digit (10th) must match the calculated checksum

    Example:
        >>> validate_vkn("1234567890")  # Will check actual validity
        >>> validate_vkn(None)
        False
        >>> validate_vkn("123")
        False
    """
    if not vkn or len(vkn) != 10:
        return False

    if not vkn.isdigit():
        return False

    digits = [int(d) for d in vkn]

    # VKN validation algorithm
    total = 0
    for i in range(9):
        digit = digits[i]
        position = i + 1  # 1-indexed position

        # Calculate (digit + 10 - position) mod 10
        tmp = (digit + 10 - position) % 10

        # Calculate tmp * 2^position mod 9 (with special case for 9)
        if tmp == 9:
            tmp = 9
        else:
            power = (2 ** position) % 9
            tmp = (tmp * power) % 9

        total += tmp

    # Expected check digit
    expected_check = (10 - (total % 10)) % 10

    return digits[9] == expected_check


# =============================================================================
# CONVENIENCE ALIASES (for compatibility with existing code)
# =============================================================================


# Aliases for backward compatibility with field_generators.py naming
generate_tc_kimlik = generate_valid_tckn
validate_tc_kimlik = validate_tckn
generate_tax_id = generate_valid_vkn
validate_tax_id = validate_vkn
