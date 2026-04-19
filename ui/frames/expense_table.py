"""
Expense table frame for displaying expense list.
"""

import tkinter as tk
from tkinter import ttk

from config import COLOR_BACKGROUND


class ExpenseTable(ttk.Frame):
    """
    Treeview table for displaying expenses.
    Uses grid with sticky='nsew' to fill available space.
    """
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self._create_widgets()
    
    def _create_widgets(self):
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        table_frame = tk.Frame(self, bg=COLOR_BACKGROUND)
        table_frame.grid(row=0, column=0, sticky="nsew")
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        columns = ("id", "naziv", "kategorija", "iznos", "datum")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("naziv", text="Name")
        self.tree.heading("kategorija", text="Category")
        self.tree.heading("iznos", text="Amount")
        self.tree.heading("datum", text="Date")
        
        self.tree.column("id", width=50, minwidth=40, anchor=tk.CENTER)
        self.tree.column("naziv", width=180, minwidth=120)
        self.tree.column("kategorija", width=120, minwidth=80)
        self.tree.column("iznos", width=100, minwidth=60, anchor=tk.CENTER)
        self.tree.column("datum", width=100, minwidth=80, anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
    
    def get_selected_id(self) -> int | None:
        """Get selected expense ID."""
        selected = self.tree.selection()
        if not selected:
            return None
        values = self.tree.item(selected[0], "values")
        return int(values[0])
    
    def load_expenses(self, expenses: list) -> None:
        """Load expenses into table."""
        self.clear()
        for exp in expenses:
            self.tree.insert("", tk.END, values=(exp.id, exp.naziv, exp.kategorija, exp.iznos, exp.datum))
    
    def clear(self) -> None:
        """Clear all rows."""
        for item in self.tree.get_children():
            self.tree.delete(item)
    
    def get_tree(self):
        """Get tree widget."""
        return self.tree