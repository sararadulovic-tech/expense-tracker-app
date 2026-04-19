"""
Event hook system for extensible functionality.
"""

from typing import Callable, Dict, List, Any, Optional

from models import Expense, CSVManager


class HookEvent:
    """Hook events enum."""
    BEFORE_ADD = "before_add"
    AFTER_ADD = "after_add"
    BEFORE_DELETE = "before_delete"
    AFTER_DELETE = "after_delete"
    BEFORE_UPDATE = "before_update"
    AFTER_UPDATE = "after_update"


_hooks: Dict[str, List[Callable]] = {
    HookEvent.BEFORE_ADD: [],
    HookEvent.AFTER_ADD: [],
    HookEvent.BEFORE_DELETE: [],
    HookEvent.AFTER_DELETE: [],
    HookEvent.BEFORE_UPDATE: [],
    HookEvent.AFTER_UPDATE: [],
}

_total_update_callback: Optional[Callable] = None


def register_hook(event: str, callback: Callable) -> None:
    """
    Register a hook callback for an event.
    
    Args:
        event: Event name
        callback: Function to call
    """
    if event in _hooks:
        _hooks[event].append(callback)


def trigger_hook(event: str, *args, **kwargs) -> None:
    """
    Trigger all callbacks for an event.
    
    Args:
        event: Event name
        *args: Positional arguments
        **kwargs: Keyword arguments
    """
    if event in _hooks:
        for callback in _hooks[event]:
            callback(*args, **kwargs)


def calculate_total() -> float:
    """
    Calculate total of all expenses.
    
    Returns:
        Total amount
    """
    expenses = CSVManager.read_all()
    return sum(exp.iznos for exp in expenses)


def format_total(total: float) -> str:
    """Format total with currency symbol."""
    from config import CURRENCY_SYMBOL
    return f"{total:.2f} {CURRENCY_SYMBOL}"


def set_total_update_callback(callback: Callable) -> None:
    """Set callback for total updates."""
    global _total_update_callback
    _total_update_callback = callback


def get_total_update_callback() -> Optional[Callable]:
    """Get total update callback."""
    return _total_update_callback


def on_before_add(expense: Expense) -> None:
    """Default hook: before add."""
    print(f"[BEFORE ADD] Adding: {expense.naziv} - {expense.iznos}")


def on_after_add(expense: Expense) -> None:
    """Default hook: after add."""
    total = calculate_total()
    print(f"[AFTER ADD] Added: {expense.naziv}")
    print(f"[TOTAL] New total: {format_total(total)}")
    if _total_update_callback:
        _total_update_callback(total)


def on_before_delete(expense_id: int) -> None:
    """Default hook: before delete."""
    expense = CSVManager.get_by_id(expense_id)
    if expense:
        print(f"[BEFORE DELETE] Deleting: {expense.naziv}")


def on_after_delete(expense_id: int) -> None:
    """Default hook: after delete."""
    total = calculate_total()
    print(f"[AFTER DELETE] Deleted ID: {expense_id}")
    print(f"[TOTAL] New total: {format_total(total)}")
    if _total_update_callback:
        _total_update_callback(total)


def setup_default_hooks() -> None:
    """Setup default system hooks."""
    CSVManager.set_create_callback(on_after_add)
    CSVManager.set_delete_callback(on_after_delete)

    register_hook(HookEvent.BEFORE_ADD, on_before_add)
    register_hook(HookEvent.AFTER_ADD, on_after_add)
    register_hook(HookEvent.BEFORE_DELETE, on_before_delete)
    register_hook(HookEvent.AFTER_DELETE, on_after_delete)