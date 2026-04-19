"""
Input validation utilities.
"""

from datetime import datetime
from typing import Tuple

from config import DATE_FORMAT


def validate_amount(value: str) -> Tuple[bool, float]:
    """
    Validate amount input.
    
    Args:
        value: String value to validate
        
    Returns:
        Tuple of (is_valid, amount_float)
    """
    if not value:
        return False, 0.0
    
    try:
        amount = float(value.replace(",", "."))
        if amount <= 0:
            return False, 0.0
        return True, amount
    except (ValueError, AttributeError):
        return False, 0.0


def validate_date(value: str) -> Tuple[bool, str]:
    """
    Validate date format.
    
    Args:
        value: Date string in YYYY-MM-DD format
        
    Returns:
        Tuple of (is_valid, date_string)
    """
    if not value:
        return False, ""
    
    try:
        dt = datetime.strptime(value, DATE_FORMAT)
        return True, dt.strftime(DATE_FORMAT)
    except ValueError:
        return False, ""


def validate_category(value: str, categories: list[str]) -> bool:
    """
    Validate category is in allowed list.
    
    Args:
        value: Category string
        categories: List of valid categories
        
    Returns:
        True if valid
    """
    return value in categories


def validate_name(value: str) -> bool:
    """
    Validate name is not empty.
    
    Args:
        value: Name string
        
    Returns:
        True if valid
    """
    return bool(value and value.strip())