"""
Summary frame for displaying total expenses.
"""

import tkinter as tk
from tkinter import ttk

from config import COLOR_BACKGROUND, COLOR_SUCCESS


class Summary(ttk.Frame):
    """
    Summary frame showing total expenses.
    """
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self._create_widgets()
    
    def _create_widgets(self):
        summary_frame = ttk.LabelFrame(self, text="Summary", padding="15")
        summary_frame.grid(row=0, column=0, sticky="ew")
        
        summary_frame.grid_columnconfigure(0, weight=1)
        summary_frame.grid_columnconfigure(1, weight=1)
        
        tk.Label(
            summary_frame, 
            text="Total:", 
            font=("Segoe UI", 12, "bold"),
            bg=COLOR_BACKGROUND
        ).grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        
        self.total_label = tk.Label(
            summary_frame, 
            text="0.00 €", 
            font=("Segoe UI", 12, "bold"),
            bg=COLOR_BACKGROUND,
            fg=COLOR_SUCCESS
        )
        self.total_label.grid(row=0, column=1, sticky=tk.W)
    
    def set_total(self, total: float) -> None:
        """Update total display."""
        from utils import format_currency
        self.total_label.config(text=format_currency(total))
    
    def get_total_label(self):
        """Get label widget."""
        return self.total_label