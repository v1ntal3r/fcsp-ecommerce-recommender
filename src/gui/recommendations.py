import tkinter as tk
from tkinter import ttk, messagebox

class Recommendations(ttk.Frame):
    """Shows product recommendations."""
    def __init__(self, parent,recommender):
        super().__init__(parent)
        self.recommender=recommender
        title = ttk.Label(self, text="Product Recommendations")
        title.grid(row=0, column=0, columnspan=2, pady=10)
        ttk.Label(self, text="Budget (€)").grid(row=1, column=0)

        self.budget = ttk.Entry(self)
        self.budget.grid(row=1, column=1)

        ttk.Label(self, text="Minimum rating").grid(row=2, column=0)
        self.rating = ttk.Entry(self)
        self.rating.grid(row=2, column=1)

        ttk.Label(self, text="Number of products").grid(row=3, column=0)
        self.amount = ttk.Entry(self)
        self.amount.grid(row=3, column=1)

        ttk.Button(self, text="Within Budget", command=self.show_budget).grid(row=4,column=0,pady=10)
        ttk.Button(self, text="Top Rated",command=self.show_top_rated).grid(row=4, column=1, pady=10)
        self.table = ttk.Treeview(self, columns=("name", "price", "rating"), show="headings")
        self.table.grid(row=5, column=0, columnspan=2, pady=10)
        self.table.heading("name", text="Product Name")
        self.table.heading("price", text="Price (€)")
        self.table.heading("rating", text="Rating")

    def show_budget(self):
        try:
            budget=float(self.budget.get())
            amount=int(self.amount.get())
            if budget < 0:
                messagebox.showerror("Invalid input", "Budget cannot be negative")
                return
            if amount<=0:
                messagebox.showerror("Invalid input", "Amount must be greater than 0")
                return
            products=self.recommender.within_budget(budget,amount)
            self.show_products(products)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter valid numbers")

    def show_products(self,products):
        rows=self.table.get_children()
        for row in rows:
            self.table.delete(row)
        for product in products:
           self.table.insert("","end",values=(product.name,product.price,product.rating))

    def show_top_rated(self):
        try:
            rating = float(self.rating.get())
            amount = int(self.amount.get())
            if rating < 0 or rating > 5:
                messagebox.showerror("Invalid input", "Please enter a rating between 0 and 5")
                return
            if amount<=0:
                messagebox.showerror("Invalid input", "Amount must be greater than 0")
                return
            products=self.recommender.top_rated(amount,rating)
            self.show_products(products)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter valid numbers")
