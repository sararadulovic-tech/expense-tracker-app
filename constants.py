"""
Application constants and configuration.
"""

CSV_PATH = "expenses.csv"
DATE_FORMAT = "%Y-%m-%d"
CURRENCY_SYMBOL = "€"

CATEGORIES = [
    "Food",
    "Transport",
    "Entertainment",
    "Utilities",
    "Shopping",
    "Health",
    "Other"
]

CSV_COLUMNS = ["id", "naziv", "kategorija", "iznos", "datum"]

APP_TITLE = "Expense Tracker"
APP_WIDTH = 900
APP_HEIGHT = 700

COLOR_PRIMARY = "#2c3e50"
COLOR_SECONDARY = "#3498db"
COLOR_SUCCESS = "#27ae60"
COLOR_DANGER = "#e74c3c"
COLOR_WARNING = "#f39c12"
COLOR_BACKGROUND = "#f0f0f0"
COLOR_TEXT = "#333333"

FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_LABEL = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 10, "bold")
FONT_TREE = ("Segoe UI", 9)