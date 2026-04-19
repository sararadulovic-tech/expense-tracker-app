"""
Expense data model representing a single expense entry.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Expense:
    """
    Represents a single expense entry.
    
    Attributes:
        id: Unique identifier
        naziv: Name/description of expense
        kategorija: Category (Food, Transport, etc.)
        iznos: Amount in currency
        datum: Date in YYYY-MM-DD format
    """
    id: int
    naziv: str
    kategorija: str
    iznos: float
    datum: str

    @classmethod
    def from_dict(cls, data: dict) -> "Expense":
        """Create Expense from dictionary."""
        return cls(
            id=int(data.get("id", 0)),
            naziv=data.get("naziv", ""),
            kategorija=data.get("kategorija", ""),
            iznos=float(data.get("iznos", 0.0)),
            datum=data.get("datum", "")
        )

    def to_dict(self) -> dict:
        """Convert Expense to dictionary."""
        return {
            "id": self.id,
            "naziv": self.naziv,
            "kategorija": self.kategorija,
            "iznos": self.iznos,
            "datum": self.datum
        }

    def __repr__(self) -> str:
        return f"Expense(id={self.id}, naziv='{self.naziv}', iznos={self.iznos})"