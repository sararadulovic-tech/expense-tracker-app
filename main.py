"""
Expense Tracker Application - Main Entry Point

This is the main entry point for the Expense Tracker application.
It initializes the Tkinter root window and starts the application.
"""

from ui import create_app


def main():
    """Start the Expense Tracker application."""
    app = create_app()
    app.run()


if __name__ == "__main__":
    main()