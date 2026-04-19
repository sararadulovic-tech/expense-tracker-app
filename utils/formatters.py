"""
Display formatting utilities.
"""

from datetime import datetime
from typing import Optional

from config import DATE_FORMAT, CURRENCY_SYMBOL


def format_currency(amount: float, symbol: Optional[str] = None) -> str:
    """
    Format amount as currency string.
    
    Args:
        amount: Numeric amount
        symbol: Currency symbol (default from config)
        
    Returns:
        Formatted string like "100.50 €"
    """
    if symbol is None:
        symbol = CURRENCY_SYMBOL
    return f"{amount:.2f} {symbol}"


def format_date_display(date_str: str) -> str:
    """
    Format date for display (DD.MM.YYYY).
    
    Args:
        date_str: Date in YYYY-MM-DD format
        
    Returns:
        Formatted date string
    """
    try:
        dt = datetime.strptime(date_str, DATE_FORMAT)
        return dt.strftime("%d.%m.%Y")
    except ValueError:
        return date_str


def get_today() -> str:
    """
    Get today's date in YYYY-MM-DD format.
    
    Returns:
        Today's date string
    """
    return datetime.now().strftime(DATE_FORMAT)