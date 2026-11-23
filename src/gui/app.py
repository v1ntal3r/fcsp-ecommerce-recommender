"""Main tkinter window.

Owners: Danis + Vincent (screen split agreed on Wed 02/12).
Screens to come: login, product table, add/edit/delete form, search and
filter panel, sort panel, truth table view, recommendations, export,
performance plots.
"""

import tkinter as tk
from tkinter import messagebox


class App(tk.Tk):
    """Root window of the application."""

    def __init__(self) -> None:
        super().__init__()
        self.title("E-commerce Product Recommender")
        self.geometry("900x600")
        tk.Label(
            self,
            text="Skeleton is running. Screens are coming soon.",
            font=("Helvetica", 16),
        ).pack(expand=True)

    def report_callback_exception(self, exc_type, exc_value, exc_traceback) -> None:
        """Show any unexpected error from a button or menu as a message.

        tkinter calls this method whenever code triggered by the GUI raises an
        exception, so a bug shows a dialog instead of crashing the demo.
        """
        messagebox.showerror("Something went wrong", f"{exc_type.__name__}: {exc_value}")
