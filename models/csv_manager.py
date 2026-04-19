"""
CSV data manager for expense CRUD operations.
"""

import csv
import os
from typing import List, Optional, Callable

from config import CSV_PATH, CSV_COLUMNS
from models.expense import Expense


class CSVManager:
    """
    Handles all CSV database operations for expenses.
    
    Provides create, read, update, delete (CRUD) operations
    with hook callbacks for integration.
    """
    
    _on_create_callback: Optional[Callable] = None
    _on_delete_callback: Optional[Callable] = None
    _on_update_callback: Optional[Callable] = None

    @staticmethod
    def set_create_callback(callback: Callable) -> None:
        """Set callback to run after expense creation."""
        CSVManager._on_create_callback = callback

    @staticmethod
    def set_delete_callback(callback: Callable) -> None:
        """Set callback to run after expense deletion."""
        CSVManager._on_delete_callback = callback

    @staticmethod
    def set_update_callback(callback: Callable) -> None:
        """Set callback to run after expense update."""
        CSVManager._on_update_callback = callback

    @staticmethod
    def init_csv() -> None:
        """Initialize CSV file with headers if not exists."""
        if not os.path.exists(CSV_PATH):
            with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
                writer.writeheader()

    @staticmethod
    def get_next_id() -> int:
        """Get next available ID."""
        try:
            with open(CSV_PATH, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                if rows:
                    return max(int(row["id"]) for row in rows) + 1
                return 1
        except FileNotFoundError:
            return 1

    @staticmethod
    def create(expense: Expense) -> bool:
        """Create new expense. Returns True on success."""
        try:
            with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
                writer.writerow(expense.to_dict())

            if CSVManager._on_create_callback:
                CSVManager._on_create_callback(expense)
            return True
        except Exception:
            return False

    @staticmethod
    def read_all() -> List[Expense]:
        """Read all expenses from CSV."""
        expenses = []
        try:
            with open(CSV_PATH, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    expenses.append(Expense.from_dict(row))
        except FileNotFoundError:
            pass
        return expenses

    @staticmethod
    def update(expense: Expense) -> bool:
        """Update existing expense. Returns True on success."""
        try:
            rows = CSVManager.read_all()
            for i, row in enumerate(rows):
                if row.id == expense.id:
                    rows[i] = expense
                    break

            with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
                writer.writeheader()
                for row in rows:
                    writer.writerow(row.to_dict())

            if CSVManager._on_update_callback:
                CSVManager._on_update_callback(expense)
            return True
        except Exception:
            return False

    @staticmethod
    def delete(expense_id: int) -> bool:
        """Delete expense by ID. Returns True on success."""
        try:
            rows = CSVManager.read_all()
            rows = [row for row in rows if row.id != expense_id]

            with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
                writer.writeheader()
                for row in rows:
                    writer.writerow(row.to_dict())

            if CSVManager._on_delete_callback:
                CSVManager._on_delete_callback(expense_id)
            return True
        except Exception:
            return False

    @staticmethod
    def get_by_id(expense_id: int) -> Optional[Expense]:
        """Get expense by ID."""
        rows = CSVManager.read_all()
        for row in rows:
            if row.id == expense_id:
                return row
        return None