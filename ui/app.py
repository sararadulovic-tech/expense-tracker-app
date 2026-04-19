"""
Main application window for Expense Tracker.

This module implements the main Tkinter application with
separation of concerns using the Model-View-Controller pattern.
"""

import tkinter as tk
from tkinter import ttk
from typing import Optional

from config import (
    APP_TITLE,
    APP_WIDTH,
    APP_HEIGHT,
    COLOR_BACKGROUND,
    COLOR_SUCCESS,
    COLOR_DANGER,
    COLOR_WARNING,
    COLOR_SECONDARY,
    FONT_TITLE
)
from models import Expense, CSVManager
from hooks import (
    calculate_total,
    format_total,
    trigger_hook,
    HookEvent,
    set_total_update_callback,
    setup_default_hooks
)
from ui.frames import InputForm, ExpenseTable, Summary


class ExpenseTrackerApp:
    """
    Main application controller.
    
    Manages UI state and coordinates between views,
    models, and hooks.
    """
    
    def __init__(self, root: tk.Tk) -> None:
        """
        Initialize the application.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title(APP_TITLE)
        self.root.configure(bg=COLOR_BACKGROUND)
        
        self._center_window()
        self._configure_styles()
        
        CSVManager.init_csv()
        setup_default_hooks()
        set_total_update_callback(self._on_total_updated)
        
        self._create_ui()
        self._load_data()
    
    def _center_window(self) -> None:
        """Center window on screen."""
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - APP_WIDTH) // 2
        y = (sh - APP_HEIGHT) // 2
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}+{x}+{y}")
    
    def _configure_styles(self) -> None:
        """Configure ttk styles."""
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", background=COLOR_BACKGROUND)
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=25)
    
    def _create_ui(self) -> None:
        """Create main UI layout using grid."""
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        container = tk.Frame(self.root, bg=COLOR_BACKGROUND)
        container.grid(row=0, column=0, sticky="nsew", padx=30, pady=30)
        
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)
        container.grid_columnconfigure(2, weight=1)
        
        container.grid_rowconfigure(0, weight=0)
        container.grid_rowconfigure(1, weight=0)
        container.grid_rowconfigure(2, weight=0)
        container.grid_rowconfigure(3, weight=1)
        container.grid_rowconfigure(4, weight=0)
        
        self._create_title(container)
        self._create_input_section(container)
        self._create_buttons(container)
        self._create_table(container)
        self._create_summary(container)
    
    def _create_title(self, container: tk.Frame) -> None:
        """Create title label."""
        title = tk.Label(
            container,
            text=APP_TITLE,
            font=FONT_TITLE,
            bg=COLOR_BACKGROUND,
            fg="#2c3e50"
        )
        title.grid(row=0, column=0, columnspan=3, pady=(0, 20), sticky="ew")
    
    def _create_input_section(self, container: tk.Frame) -> None:
        """Create input form section."""
        self.input_form = InputForm(container, padding="10")
        self.input_form.grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 10))
    
    def _create_buttons(self, container: tk.Frame) -> None:
        """Create action buttons."""
        btn_frame = tk.Frame(container, bg=COLOR_BACKGROUND)
        btn_frame.grid(row=2, column=0, columnspan=3, pady=10)
        
        btn_frame.grid_columnconfigure(0, weight=1)
        btn_frame.grid_columnconfigure(1, weight=1)
        btn_frame.grid_columnconfigure(2, weight=1)
        btn_frame.grid_columnconfigure(3, weight=1)
        
        buttons = [
            ("ADD", COLOR_SUCCESS, self._on_add_clicked),
            ("UPDATE", COLOR_SECONDARY, self._on_update_clicked),
            ("DELETE", COLOR_DANGER, self._on_delete_clicked),
            ("TOTAL", COLOR_WARNING, self._on_total_clicked),
        ]
        
        for i, (text, color, command) in enumerate(buttons):
            btn = tk.Button(
                btn_frame,
                text=text,
                bg=color,
                fg="white",
                font=("Segoe UI", 10, "bold"),
                width=12,
                command=command
            )
            btn.grid(row=0, column=i, padx=5, sticky="ew")
    
    def _create_table(self, container: tk.Frame) -> None:
        """Create expense table."""
        self.table = ExpenseTable(container)
        self.table.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=10)
    
    def _create_summary(self, container: tk.Frame) -> None:
        """Create summary section."""
        self.summary = Summary(container)
        self.summary.grid(row=4, column=0, columnspan=3, sticky="ew")
    
    def _load_data(self) -> None:
        """Load expenses from CSV."""
        expenses = CSVManager.read_all()
        self.table.load_expenses(expenses)
        
        total = calculate_total()
        self.summary.set_total(total)
    
    def _on_add_clicked(self) -> None:
        """Handle add button click."""
        valid, naziv, kategorija, iznos, datum = self.input_form.validate()
        
        if not valid:
            self._show_message("Please enter valid name and amount", is_error=True)
            return
        
        next_id = CSVManager.get_next_id()
        expense = Expense(next_id, naziv, kategorija, iznos, datum)
        
        trigger_hook(HookEvent.BEFORE_ADD, expense)
        CSVManager.create(expense)
        trigger_hook(HookEvent.AFTER_ADD, expense)
        
        self.input_form.clear()
        self._load_data()
        self._show_message("Expense added!")
    
    def _on_update_clicked(self) -> None:
        """Handle update button click."""
        expense_id = self.table.get_selected_id()
        
        if expense_id is None:
            self._show_message("Select an expense to update", is_error=True)
            return
        
        valid, naziv, kategorija, iznos, datum = self.input_form.validate()
        
        if not valid:
            self._show_message("Please enter valid name and amount", is_error=True)
            return
        
        expense = Expense(expense_id, naziv, kategorija, iznos, datum)
        CSVManager.update(expense)
        
        self._load_data()
        self._show_message("Expense updated!")
    
    def _on_delete_clicked(self) -> None:
        """Handle delete button click."""
        expense_id = self.table.get_selected_id()
        
        if expense_id is None:
            self._show_message("Select an expense to delete", is_error=True)
            return
        
        trigger_hook(HookEvent.BEFORE_DELETE, expense_id)
        CSVManager.delete(expense_id)
        trigger_hook(HookEvent.AFTER_DELETE, expense_id)
        
        self._load_data()
        self._show_message("Expense deleted!")
    
    def _on_total_clicked(self) -> None:
        """Handle total button click."""
        total = calculate_total()
        self.summary.set_total(total)
        self._show_message(f"Total: {format_total(total)}")
    
    def _on_total_updated(self, total: float) -> None:
        """Callback for total updates from hooks."""
        self.summary.set_total(total)
    
    def _show_message(self, message: str, is_error: bool = False) -> None:
        """Show message popup."""
        popup = tk.Toplevel(self.root)
        popup.title("Error" if is_error else "Success")
        popup.configure(bg=COLOR_BACKGROUND)
        popup.geometry("250x90")
        popup.transient(self.root)
        popup.resizable(False, False)
        
        popup.grid_columnconfigure(0, weight=1)
        popup.grid_rowconfigure(0, weight=1)
        popup.grid_rowconfigure(1, weight=1)
        
        color = COLOR_DANGER if is_error else COLOR_SUCCESS
        tk.Label(
            popup,
            text=message,
            font=("Segoe UI", 10),
            bg=COLOR_BACKGROUND,
            fg=color
        ).grid(row=0, column=0, pady=15)
        
        tk.Button(
            popup,
            text="OK",
            bg=color,
            fg="white",
            font=("Segoe UI", 9, "bold"),
            command=popup.destroy
        ).grid(row=1, column=0, pady=(0, 10))
    
    def run(self) -> None:
        """Start the application."""
        self.root.mainloop()


def create_app() -> ExpenseTrackerApp:
    """Factory function to create app."""
    root = tk.Tk()
    return ExpenseTrackerApp(root)


if __name__ == "__main__":
    app = create_app()
    app.run()