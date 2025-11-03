

import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# Lists to store data
categories = []
amounts = []

# Function to add expense
def add_expense():
    category = category_entry.get().strip()
    amount = amount_entry.get().strip()

    if category == "" or amount == "":
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Amount must be a number!")
        return

    categories.append(category)
    amounts.append(amount)

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    total_label.config(text=f"💰 Total: ₹{sum(amounts):.2f}")
    messagebox.showinfo("Added", f"Added ₹{amount} in {category}")

# Function to show chart
def show_chart():
    if not categories:
        messagebox.showinfo("No Data", "Please add some expenses first!")
        return

    colors = ['#FF9999', '#66B2FF', '#99FF99', '#FFD700', '#BA55D3', '#FFA07A']
    plt.figure(figsize=(6, 4))
    plt.bar(categories, amounts, color=colors[:len(categories)], edgecolor="black", linewidth=1.2)
    plt.title("💸 Expense Analysis", fontsize=14, fontweight="bold", color="#333")
    plt.xlabel("Category", fontsize=11)
    plt.ylabel("Amount (₹)", fontsize=11)
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("420x400")
root.config(bg="#F0FFF0")

# Header Title
tk.Label(root, text="💰 Smart Expense Tracker 💰", 
         font=("Arial Rounded MT Bold", 16), bg="#2E7D32", fg="white", pady=10).pack(fill="x")

# Entry Frame
frame = tk.Frame(root, bg="#F0FFF0")
frame.pack(pady=25)

# Category Entry
tk.Label(frame, text="Category:", font=("Arial", 11, "bold"), bg="#F0FFF0").grid(row=0, column=0, padx=10, pady=8, sticky="e")
category_entry = tk.Entry(frame, width=25, font=("Arial", 11), highlightbackground="#4CAF50", highlightcolor="#388E3C", highlightthickness=2, bd=0)
category_entry.grid(row=0, column=1, pady=8)

# Amount Entry
tk.Label(frame, text="Amount (₹):", font=("Arial", 11, "bold"), bg="#F0FFF0").grid(row=1, column=0, padx=10, pady=8, sticky="e")
amount_entry = tk.Entry(frame, width=25, font=("Arial", 11), highlightbackground="#4CAF50", highlightcolor="#388E3C", highlightthickness=2, bd=0)
amount_entry.grid(row=1, column=1, pady=8)

# Buttons
tk.Button(root, text="➕ Add Expense", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white",
          activebackground="#2E7D32", relief="flat", command=add_expense).pack(pady=8, ipadx=10, ipady=5)

tk.Button(root, text="📊 Show Chart", font=("Arial", 11, "bold"), bg="#2196F3", fg="white",
          activebackground="#1565C0", relief="flat", command=show_chart).pack(pady=5, ipadx=10, ipady=5)

# Total Label
total_label = tk.Label(root, text="💰 Total: ₹0.00", font=("Arial", 12, "bold"),
                       bg="#F0FFF0", fg="#1B5E20")
total_label.pack(pady=15)

# Tip Line (Now highlighted & visible)
tk.Label(root, text="💡 Tip: Add your daily expenses & view your spending chart!",
         bg="#C8E6C9", fg="#1B5E20", font=("Arial", 10, "bold"), pady=5).pack(fill="x", pady=10)

root.mainloop()
