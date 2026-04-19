"""
Input form frame for adding/editing expenses.
"""

import tkinter as tk
from tkinter import ttk
from typing import Callable

from config import CATEGORIES, COLOR_BACKGROUND, FONT_LABEL


class InputForm(ttk.Frame):
    """
    Form frame for expense input.
    """
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self._create_widgets()
    
    def _create_widgets(self):
        form_frame = ttk.LabelFrame(self, text="Add New Expense", padding="15")
        form_frame.grid(row=0, column=0, sticky="ew")
        
        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_columnconfigure(3, weight=1)
        form_frame.grid_columnconfigure(5, weight=1)
        form_frame.grid_columnconfigure(7, weight=1)
        
        labels = ["Name:", "Category:", "Amount:", "Date:"]
        
        for i, text in enumerate(labels):
            lbl = tk.Label(form_frame, text=text, font=FONT_LABEL, bg=COLOR_BACKGROUND)
            lbl.grid(row=0, column=i*2, sticky=tk.W, padx=(10, 5), pady=10)
        
        self.naziv_entry = tk.Entry(form_frame, font=FONT_LABEL, width=18)
        self.naziv_entry.grid(row=0, column=1, padx=5, pady=10, sticky=tk.W)
        
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(
            form_frame, 
            textvariable=self.category_var, 
            values=CATEGORIES, 
            state="readonly", 
            width=16
        )
        self.category_combo.grid(row=0, column=3, padx=5, pady=10, sticky=tk.W)
        self.category_combo.current(0)
        
        self.amount_entry = tk.Entry(form_frame, font=FONT_LABEL, width=18)
        self.amount_entry.grid(row=0, column=5, padx=5, pady=10, sticky=tk.W)
        
        self.date_entry = tk.Entry(form_frame, font=FONT_LABEL, width=18)
        self.date_entry.grid(row=0, column=7, padx=5, pady=10, sticky=tk.W)
        self.date_entry.insert(0, self._get_today())
    
    def _get_today(self):
        from utils import get_today
        return get_today()
    
    def get_values(self) -> tuple:
        """Get current form values."""
        return (
            self.naziv_entry.get().strip(),
            self.category_var.get(),
            self.amount_entry.get().strip(),
            self.date_entry.get().strip()
        )
    
    def set_values(self, naziv: str, kategorija: str, iznos: float, datum: str) -> None:
        """Set form values for editing."""
        self.naziv_entry.delete(0, tk.END)
        self.naziv_entry.insert(0, naziv)
        
        self.category_var.set(kategorija)
        
        self.amount_entry.delete(0, tk.END)
        self.amount_entry.insert(0, str(iznos))
        
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datum)
    
    def clear(self) -> None:
        """Clear form fields."""
        self.naziv_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, self._get_today())
        self.category_combo.current(0)
    
    def validate(self) -> tuple:
        """Validate form inputs."""
        from utils import validate_amount
        
        naziv, kategorija, iznos_str, datum = self.get_values()
        
        if not naziv:
            return (False, "", "", 0.0, "")
        
        valid, iznos = validate_amount(iznos_str)
        if not valid:
            return (False, "", "", 0.0, "")
        
        return (True, naziv, kategorija, iznos, datum)