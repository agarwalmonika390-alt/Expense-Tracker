
# import math
# b = int(input("enter the 2 number"))

# add = num1+num2
# sub = num1-num2
# mult = num1*num2
# div = num1/num2 if num2!=0  else "undefined(divison by 0)"
# print("addition",add)
# print("subtraction",sub)

#swapping--

# print("before swapping: a=",a,"b=",b)
# a,b=b,a
# print ("after swapping: a=",a,"b=",b)

# circle , square

# radius = float(input("enter the radius"))
# area = math.pi*radius*radius
# print("AREA:",area)

# side = float(input("enter side of square"))
# area = side *side
# print ("Area:", area)

# length= float(input("enter length"))
# width= float(input("enter width"))
# area = length*width
# print("Area:",area)

# square cube root---

# square_root= math.sqrt(a)
# print("Square:",square_root)

# cube_root= a**(1/3)
# print(cube_root)
# simple compound--

# p=int(input("enter principle"))
# r=int(input("enter rate"))
# t=int(input("enter time"))
# SI= (p*r*t)/100
# CI= p*((1+r/100)**t)
# print (SI)
# print()
# print(CI)

# if num%2==0:
#     print("number is even")
# else:
#     print("odd number")
 
# reverse---

# num= input("enter number")
# reverse=num[::-1]
# print("reverse of",{num},{reverse})

#greatest---
# num1=float(input("enter 1 number"))
# num2=float(input("enter 2 number"))
# num3=float(input("enter 3 number"))

# if num1>num2 and num1>num3:
#     greatest = num1
# elif num2>num1 and num2>num3:
#     greatest =num2
# else:
#     greatest = num3 
#     print("grateast number", greatest)

# leap yaer
# year = int(input("enter the year"))
# if (year%4==0 and year%100!=0 )or(year%400==0):
#     print("leap ", year)

#GRADE---
# marks = float(input("enter marks (between 0to 100):"))

# if marks >=90 and marks <=100:
#     grade = "A+"

# elif marks >= 80:
#     garde = "B"
# elif marks >= 70:
#     grade = "C"
# elif marks >=0: 
#     grade = "FAIL"
# else:
#     grade ="undefined"

#     print("your grade is", grade)

# NATURAL 
# n = int(input("enter positive number"))
#print("the first",n, "natural number are:")
# print("the first",n, "natural number are:")
# for i in range(1,n+1):
#     print(i,end ="  ")

#SUM 

# sum = n*(n+1)//2
# print ("the sum of natural number are:",sum)

# FACTORIAL
# factorial =1
# if n<0:
#     print("factorial not for negative")
# elif n ==0:
#     print("factorial of o is 1")
# else:
#     for i in range(1,n+1):
#         factorial *=i
#         print(f"the fact of{n}is{factorial}")


# import tkinter as tk
# from tkinter import messagebox
# import matplotlib.pyplot as plt

# # store data in a dictionary
# expenses = {}

# def add_expense():
#     category = category_entry.get()
#     amount = amount_entry.get()
    
#     if not category or not amount:
#         messagebox.showerror("Error", "Please enter both category and amount!")
#         return

#     try:
#         amount = float(amount)
#     except ValueError:
#         messagebox.showerror("Error", "Amount must be a number!")
#         return

#     # add or update expense category
#     expenses[category] = expenses.get(category, 0) + amount

#     category_entry.delete(0, tk.END)
#     amount_entry.delete(0, tk.END)
#     messagebox.showinfo("Saved", f"Added ₹{amount} to {category}")

# def show_chart():
#     if not expenses:
#         messagebox.showinfo("No Data", "Add some expenses first!")
#         return

#     categories = list(expenses.keys())
#     amounts = list(expenses.values())

#     plt.bar(categories, amounts, color='skyblue')
#     plt.title("Your Expense Chart")
#     plt.xlabel("Categories")
#     plt.ylabel("Amount (₹)")
#     plt.show()

# # ---------------- GUI ----------------
# root = tk.Tk()
# root.title("Expense Tracker")
# root.geometry("350x250")
# root.config(bg="#f2f6f7")

# tk.Label(root, text="Expense Tracker", font=("Arial", 14, "bold"), bg="#f2f6f7").pack(pady=10)

# tk.Label(root, text="Category:", bg="#f2f6f7").pack()
# category_entry = tk.Entry(root)
# category_entry.pack(pady=5)

# tk.Label(root, text="Amount (₹):", bg="#f2f6f7").pack()
# amount_entry = tk.Entry(root)
# amount_entry.pack(pady=5)

# tk.Button(root, text="Add Expense", bg="#4caf50", fg="white", command=add_expense).pack(pady=5)
# tk.Button(root, text="Show Chart", bg="#6cb4ee", fg="white", command=show_chart).pack(pady=5)

# root.mainloop()


# import tkinter as tk
# from tkinter import messagebox
# import matplotlib.pyplot as plt

# # Lists to store data
# categories = []
# amounts = []

# # Function to add data
# def add_expense():
#     category = category_entry.get()
#     amount = amount_entry.get()

#     if category == "" or amount == "":
#         messagebox.showerror("Error", "Please fill all fields!")
#         return

#     try:
#         amount = float(amount)
#     except:
#         messagebox.showerror("Error", "Amount must be a number!")
#         return

#     categories.append(category)
#     amounts.append(amount)
#     category_entry.delete(0, tk.END)
#     amount_entry.delete(0, tk.END)

#     messagebox.showinfo("Added", f"Added ₹{amount} to {category}")

# # Function to show chart
# def show_chart():
#     if not categories:
#         messagebox.showinfo("No Data", "Add some expenses first!")
#         return

#     plt.bar(categories, amounts, color='lightcoral', edgecolor='black')
#     plt.title("Expense Chart")
#     plt.xlabel("Category")
#     plt.ylabel("Amount (₹)")
#     plt.show()

# # -------- GUI --------
# root = tk.Tk()
# root.title("Simple Expense Tracker")
# root.geometry("350x280")
# root.config(bg="#f9f9f9")

# tk.Label(root, text="💰 Expense Tracker", font=("Arial", 14, "bold"), bg="#f9f9f9").pack(pady=10)

# tk.Label(root, text="Category:", bg="#f9f9f9").pack()
# category_entry = tk.Entry(root)
# category_entry.pack(pady=5)

# tk.Label(root, text="Amount (₹):", bg="#f9f9f9").pack()
# amount_entry = tk.Entry(root)
# amount_entry.pack(pady=5)

# tk.Button(root, text="Add Expense", bg="#4CAF50", fg="white", command=add_expense).pack(pady=8)
# tk.Button(root, text="Show Chart", bg="#2196F3", fg="white", command=show_chart).pack(pady=5)

# tk.Label(root, text="Tip: Add your daily expenses & view chart!", bg="#f9f9f9", fg="gray").pack(pady=10)

# root.mainloop()

# import tkinter as tk
# from tkinter import messagebox
# import matplotlib.pyplot as plt

# # Lists to store data
# categories = []
# amounts = []

# # Function to add expenses
# def add_expense():
#     category = category_entry.get()
#     amount = amount_entry.get()

#     if category == "" or amount == "":
#         messagebox.showerror("Error", "Please enter both category and amount!")
#         return

#     try:
#         amount = float(amount)
#     except:
#         messagebox.showerror("Error", "Amount must be a number!")
#         return

#     # Add to lists
#     categories.append(category)
#     amounts.append(amount)

#     # Clear fields
#     category_entry.delete(0, tk.END)
#     amount_entry.delete(0, tk.END)

#     # Update total label
#     total_label.config(text=f"Total Expense: ₹{sum(amounts)}")

#     messagebox.showinfo("Added", f"Added ₹{amount} in {category}")

# # Function to show chart
# def show_chart():
#     if not categories:
#         messagebox.showinfo("No Data", "Please add some expenses first!")
#         return

#     # Create bar chart
#     plt.bar(categories, amounts, color=['#FF6F61', '#4CAF50', '#2196F3', '#FFC107', '#9C27B0'])
#     plt.title("Expense Chart")
#     plt.xlabel("Category")
#     plt.ylabel("Amount (₹)")
#     plt.show()

# # ---------------- GUI ----------------
# root = tk.Tk()
# root.title("Smart Expense Tracker")
# root.geometry("400x350")
# root.config(bg="#E8F5E9")

# # Title
# tk.Label(root, text="💰 Smart Expense Tracker 💰", font=("Arial", 16, "bold"),
#          bg="#388E3C", fg="white").pack(fill="x", pady=5)

# # Category Entry
# tk.Label(root, text="Category:", font=("Arial", 11), bg="#E8F5E9").pack(pady=5)
# category_entry = tk.Entry(root, width=25, font=("Arial", 11))
# category_entry.pack(pady=5)

# # Amount Entry
# tk.Label(root, text="Amount (₹):", font=("Arial", 11), bg="#E8F5E9").pack(pady=5)
# amount_entry = tk.Entry(root, width=25, font=("Arial", 11))
# amount_entry.pack(pady=5)

# # Buttons
# tk.Button(root, text="➕ Add Expense", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white",
#           relief="flat", command=add_expense).pack(pady=8, ipadx=10, ipady=3)

# tk.Button(root, text="📊 Show Chart", font=("Arial", 11, "bold"), bg="#2196F3", fg="white",
#           relief="flat", command=show_chart).pack(pady=5, ipadx=10, ipady=3)

# # Total label
# total_label = tk.Label(root, text="Total Expense: ₹0", font=("Arial", 12, "bold"),
#                        bg="#E8F5E9", fg="#2E7D32")
# total_label.pack(pady=15)

# # Tip
# tk.Label(root, text="Tip: Add daily expenses and view chart!", bg="#E8F5E9",
#          fg="gray", font=("Arial", 9, "italic")).pack(pady=5)

# root.mainloop()

# import tkinter as tk
# from tkinter import messagebox
# import matplotlib.pyplot as plt

# # Lists to store data
# categories = []
# amounts = []

# # Function to add expense
# def add_expense():
#     category = category_entry.get().strip()
#     amount = amount_entry.get().strip()

#     if category == "" or amount == "":
#         messagebox.showerror("Error", "Please fill all fields!")
#         return

#     try:
#         amount = float(amount)
#     except:
#         messagebox.showerror("Error", "Amount must be a number!")
#         return

#     categories.append(category)
#     amounts.append(amount)

#     category_entry.delete(0, tk.END)
#     amount_entry.delete(0, tk.END)

#     total_label.config(text=f"💰 Total: ₹{sum(amounts):.2f}")
#     messagebox.showinfo("Added", f"Added ₹{amount} in {category}")

# # Function to show chart
# def show_chart():
#     if not categories:
#         messagebox.showinfo("No Data", "Please add some expenses first!")
#         return

#     colors = ['#FF9999', '#66B2FF', '#99FF99', '#FFD700', '#BA55D3', '#FFA07A']
#     plt.figure(figsize=(6,4))
#     plt.bar(categories, amounts, color=colors[:len(categories)], edgecolor="black", linewidth=1.2)
#     plt.title("💸 Expense Analysis", fontsize=14, fontweight="bold", color="#333")
#     plt.xlabel("Category", fontsize=11)
#     plt.ylabel("Amount (₹)", fontsize=11)
#     plt.grid(axis="y", linestyle="--", alpha=0.6)
#     plt.tight_layout()
#     plt.show()

# # ---------------- GUI ----------------
# root = tk.Tk()
# root.title("Stylish Expense Tracker")
# root.geometry("420x380")
# root.config(bg="#f0fdf4")

# # Title label
# tk.Label(root, text="💰 Stylish Expense Tracker 💰",
#          font=("Arial Rounded MT Bold", 16), bg="#43a047", fg="white").pack(fill="x", pady=5)

# # Frame for entries
# frame = tk.Frame(root, bg="#f0fdf4")
# frame.pack(pady=20)

# tk.Label(frame, text="Category:", font=("Arial", 11, "bold"), bg="#f0fdf4").grid(row=0, column=0, padx=10, pady=8)
# category_entry = tk.Entry(frame, width=25, font=("Arial", 11))
# category_entry.grid(row=0, column=1, pady=8)

# tk.Label(frame, text="Amount (₹):", font=("Arial", 11, "bold"), bg="#f0fdf4").grid(row=1, column=0, padx=10, pady=8)
# amount_entry = tk.Entry(frame, width=25, font=("Arial", 11))
# amount_entry.grid(row=1, column=1, pady=8)

# # Buttons
# tk.Button(root, text="➕ Add Expense", font=("Arial", 11, "bold"),
#           bg="#4CAF50", fg="white", activebackground="#2E7D32",
#           relief="flat", command=add_expense).pack(pady=8, ipadx=10, ipady=4)

# tk.Button(root, text="📊 Show Chart", font=("Arial", 11, "bold"),
#           bg="#1E88E5", fg="white", activebackground="#1565C0",
#           relief="flat", command=show_chart).pack(pady=5, ipadx=10, ipady=4)

# # Total label
# total_label = tk.Label(root, text="💰 Total: ₹0.00",
#                        font=("Arial", 12, "bold"), bg="#f0fdf4", fg="#2E7D32")
# total_label.pack(pady=15)

# # Footer Tip
# tk.Label(root, text="Tip: Add your daily expenses & view summary chart!",
#          bg="#f0fdf4", fg="gray", font=("Arial", 9, "italic")).pack(pady=5)

# root.mainloop()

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

# import tkinter as tk
# from tkinter import messagebox
# import matplotlib.pyplot as plt

# # ---------------- DATA STORAGE ----------------
# categories = []
# amounts = []

# # ---------------- FUNCTIONS ----------------
# def add_expense():
#     category = category_entry.get().strip()
#     amount = amount_entry.get().strip()

#     if category == "" or amount == "":
#         messagebox.showerror("Input Error", "Please enter both Category and Amount!")
#         return

#     try:
#         amount = float(amount)
#     except:
#         messagebox.showerror("Type Error", "Amount must be a number!")
#         return

#     categories.append(category)
#     amounts.append(amount)

#     # Update total
#     total_label.config(text=f"💰 Total Budget Used: ₹{sum(amounts):.2f}")

#     # Clear inputs
#     category_entry.delete(0, tk.END)
#     amount_entry.delete(0, tk.END)

#     messagebox.showinfo("Added", f"Added ₹{amount:.2f} for {category}")

# def show_pie_chart():
#     if not categories:
#         messagebox.showinfo("No Data", "Please add some expenses first!")
#         return

#     plt.style.use("ggplot")
#     plt.figure(figsize=(6, 5))
#     plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=90,
#             colors=["#00ADB5", "#FF6F61", "#FFC107", "#8BC34A", "#9575CD", "#F06292"])
#     plt.title("Budget Distribution", fontsize=14, fontweight="bold")
#     plt.tight_layout()
#     plt.show()

# def clear_data():
#     categories.clear()
#     amounts.clear()
#     total_label.config(text="💰 Total Budget Used: ₹0.00")
#     messagebox.showinfo("Cleared", "All data has been cleared!")

# # ---------------- GUI DESIGN ----------------
# root = tk.Tk()
# root.title("Smart Budget Planner")
# root.geometry("450x400")
# root.config(bg="#1E1E1E")

# # Header
# tk.Label(root, text="💸 SMART BUDGET PLANNER 💸", font=("Arial Rounded MT Bold", 16),
#          bg="#00ADB5", fg="white", pady=10).pack(fill="x")

# # Input Frame
# frame = tk.Frame(root, bg="#1E1E1E")
# frame.pack(pady=25)

# # Category Input
# tk.Label(frame, text="Category:", font=("Arial", 11, "bold"), bg="#1E1E1E", fg="white").grid(row=0, column=0, padx=10, pady=8, sticky="e")
# category_entry = tk.Entry(frame, width=25, font=("Arial", 11), bg="#333333", fg="white", insertbackground="white", bd=2, relief="groove")
# category_entry.grid(row=0, column=1, pady=8)

# # Amount Input
# tk.Label(frame, text="Amount (₹):", font=("Arial", 11, "bold"), bg="#1E1E1E", fg="white").grid(row=1, column=0, padx=10, pady=8, sticky="e")
# amount_entry = tk.Entry(frame, width=25, font=("Arial", 11), bg="#333333", fg="white", insertbackground="white", bd=2, relief="groove")
# amount_entry.grid(row=1, column=1, pady=8)

# # Buttons
# btn_style = {"font": ("Arial", 11, "bold"), "fg": "white", "relief": "flat", "width": 15, "height": 1}

# tk.Button(root, text="➕ Add Expense", bg="#00ADB5", activebackground="#0097A7", command=add_expense, **btn_style).pack(pady=8)
# tk.Button(root, text="📊 Show Chart", bg="#FF5722", activebackground="#E64A19", command=show_pie_chart, **btn_style).pack(pady=5)
# tk.Button(root, text="🗑 Clear All", bg="#9C27B0", activebackground="#6A1B9A", command=clear_data, **btn_style).pack(pady=5)

# # Total Label
# total_label = tk.Label(root, text="💰 Total Budget Used: ₹0.00", font=("Arial", 12, "bold"),
#                        bg="#1E1E1E", fg="#00FFB3")
# total_label.pack(pady=15)

# # Footer
# tk.Label(root, text="Plan smart. Spend wise. 💡", bg="#00ADB5", fg="white", font=("Arial", 10, "bold"), pady=6).pack(fill="x", pady=(10, 0))

# root.mainloop()



# import tkinter as tk
# from tkinter import messagebox
# import requests
# import matplotlib.pyplot as plt

# # To store last few searches
# cities = []
# temperatures = []

# def get_weather():
#     city = city_entry.get().strip()
#     if city == "":
#         messagebox.showerror("Error", "Please enter a city name!")
#         return

#     # OpenWeather API (you can use your own key if needed)
#     api_key = "https://wttr.in/" + city + "?format=j1"

#     try:
#         res = requests.get(api_key)
#         data = res.json()

#         # Extract data
#         area = data['nearest_area'][0]['areaName'][0]['value']
#         temp_c = data['current_condition'][0]['temp_C']
#         humidity = data['current_condition'][0]['humidity']
#         wind = data['current_condition'][0]['windspeedKmph']

#         # Update GUI
#         result_label.config(text=f"📍 City: {area}\n🌡 Temp: {temp_c}°C\n💧 Humidity: {humidity}%\n💨 Wind: {wind} km/h")
#         cities.append(area)
#         temperatures.append(int(temp_c))

#     except Exception as e:
#         messagebox.showerror("Error", "Could not fetch weather data! Check internet or city name.")

# def show_graph():
#     if not cities:
#         messagebox.showinfo("No Data", "Please check weather for at least one city first!")
#         return

#     plt.style.use('seaborn-v0_8-darkgrid')
#     plt.figure(figsize=(6, 4))
#     plt.bar(cities, temperatures, color=['#00ADB5', '#FF5722', '#4CAF50', '#FFC107', '#9C27B0'])
#     plt.title("Temperature Comparison", fontsize=14, fontweight="bold")
#     plt.xlabel("City")
#     plt.ylabel("Temperature (°C)")
#     plt.tight_layout()
#     plt.show()

# # --------------- GUI -----------------
# root = tk.Tk()
# root.title("🌤 Real-Time Weather Dashboard")
# root.geometry("440x420")
# root.config(bg="#1A1A1A")

# # Header
# tk.Label(root, text="🌦 WEATHER DASHBOARD 🌦", font=("Arial Rounded MT Bold", 16),
#          bg="#00ADB5", fg="white", pady=10).pack(fill="x")

# # City Input
# frame = tk.Frame(root, bg="#1A1A1A")
# frame.pack(pady=25)

# tk.Label(frame, text="Enter City:", font=("Arial", 11, "bold"), bg="#1A1A1A", fg="white").grid(row=0, column=0, padx=10)
# city_entry = tk.Entry(frame, width=25, font=("Arial", 11), bg="#222831", fg="white", insertbackground="white", bd=2, relief="groove")
# city_entry.grid(row=0, column=1, pady=8)

# # Buttons
# tk.Button(root, text="🌍 Get Weather", font=("Arial", 11, "bold"), bg="#00ADB5", fg="white",
#           activebackground="#0097A7", relief="flat", command=get_weather).pack(pady=8, ipadx=10, ipady=5)

# tk.Button(root, text="📊 Show Graph", font=("Arial", 11, "bold"), bg="#FF5722", fg="white",
#           activebackground="#E64A19", relief="flat", command=show_graph).pack(pady=5, ipadx=10, ipady=5)

# # Result Display
# result_label = tk.Label(root, text="City Weather Details Will Appear Here 🌤", font=("Arial", 12, "bold"),
#                         bg="#1A1A1A", fg="#00FFB3", justify="center")
# result_label.pack(pady=20)

# # Footer
# tk.Label(root, text="Powered by Python + OpenWeather API", bg="#00ADB5", fg="white",
#          font=("Arial", 10, "bold"), pady=6).pack(fill="x", pady=(10, 0))

# root.mainloop()

#weather

# import tkinter as tk
# from tkinter import messagebox
# import requests
# import matplotlib.pyplot as plt

# # Data storage
# cities = []
# temperatures = []

# def get_weather():
#     city = city_entry.get().strip()
#     if not city:
#         messagebox.showwarning("Input Error", "Please enter a city name!")
#         return

#     try:
#         # simpler text API format
#         url = f"https://wttr.in/{city}?format=%l:+%C,+%t"
#         res = requests.get(url)
#         text = res.text.strip()

#         if "Unknown location" in text or len(text) < 5:
#             raise Exception("Invalid city")

#         # Display result
#         result_label.config(text=f"🌍 {text}")

#         # Extract temperature (get number from text)
#         temp_str = ''.join([c for c in text if c.isdigit() or c == '-' or c == '+'])
#         temp = int(temp_str) if temp_str else 0

#         cities.append(city.title())
#         temperatures.append(temp)

#     except Exception as e:
#         messagebox.showerror("Error", "Unable to fetch weather. Check internet or city name.")

# def show_graph():
#     if not cities:
#         messagebox.showinfo("No Data", "Please check weather for at least one city first!")
#         return

#     plt.style.use('seaborn-v0_8-darkgrid')
#     plt.figure(figsize=(6, 4))
#     plt.bar(cities, temperatures, color=['#00ADB5', '#FF5722', '#FFC107', '#8BC34A', '#9C27B0'])
#     plt.title("City Temperature Comparison", fontsize=14, fontweight="bold")
#     plt.xlabel("City")
#     plt.ylabel("Temperature (°C)")
#     plt.tight_layout()
#     plt.show()

# # GUI setup
# root = tk.Tk()
# root.title("🌤 Real-Time Weather Dashboard")
# root.geometry("460x420")
# root.config(bg="#1A1A1A")

# tk.Label(root, text="🌦 WEATHER DASHBOARD 🌦", font=("Arial Rounded MT Bold", 16),
#          bg="#00ADB5", fg="white", pady=10).pack(fill="x")

# frame = tk.Frame(root, bg="#1A1A1A")
# frame.pack(pady=25)

# tk.Label(frame, text="Enter City:", font=("Arial", 11, "bold"), bg="#1A1A1A", fg="white").grid(row=0, column=0, padx=10)
# city_entry = tk.Entry(frame, width=25, font=("Arial", 11), bg="#222831", fg="white", insertbackground="white", bd=2, relief="groove")
# city_entry.grid(row=0, column=1, pady=8)

# tk.Button(root, text="🌍 Get Weather", font=("Arial", 11, "bold"), bg="#00ADB5", fg="white",
#           activebackground="#0097A7", relief="flat", command=get_weather).pack(pady=8, ipadx=10, ipady=5)

# tk.Button(root, text="📊 Show Graph", font=("Arial", 11, "bold"), bg="#FF5722", fg="white",
#           activebackground="#E64A19", relief="flat", command=show_graph).pack(pady=5, ipadx=10, ipady=5)

# result_label = tk.Label(root, text="City weather details will appear here 🌤", font=("Arial", 12, "bold"),
#                         bg="#1A1A1A", fg="#00FFB3", justify="center")
# result_label.pack(pady=20)

# tk.Label(root, text="Powered by Python + wttr.in", bg="#00ADB5", fg="white",
#          font=("Arial", 10, "bold"), pady=6).pack(fill="x", pady=(10, 0))

# root.mainloop()






  