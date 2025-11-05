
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
tk.Label(root, text=" Expense Tracker ", 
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

# import tkinter as tk
# from tkinter import ttk
# import random
# import time
# import matplotlib.pyplot as plt

# # -----------------------------
# # Sorting Algorithms
# # -----------------------------
# def bubble_sort(data, drawData, delay):
#     n = len(data)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             if data[j] > data[j+1]:
#                 data[j], data[j+1] = data[j+1], data[j]
#             drawData(data, ['red' if x == j or x == j+1 else 'skyblue' for x in range(len(data))])
#             time.sleep(delay)
#     drawData(data, ['green' for x in range(len(data))])

# def insertion_sort(data, drawData, delay):
#     for i in range(1, len(data)):
#         key = data[i]
#         j = i - 1
#         while j >= 0 and key < data[j]:
#             data[j + 1] = data[j]
#             j -= 1
#             drawData(data, ['red' if x == j or x == i else 'skyblue' for x in range(len(data))])
#             time.sleep(delay)
#         data[j + 1] = key
#     drawData(data, ['green' for x in range(len(data))])

# # -----------------------------
# # Main Functions
# # -----------------------------
# def drawData(data, colorArray):
#     canvas.delete("all")
#     c_height = 300
#     c_width = 600
#     x_width = c_width / (len(data) + 1)
#     offset = 30
#     spacing = 10
#     normalizedData = [i / max(data) for i in data]

#     for i, height in enumerate(normalizedData):
#         x0 = i * x_width + offset + spacing
#         y0 = c_height - height * 250
#         x1 = (i + 1) * x_width + offset
#         y1 = c_height
#         canvas.create_rectangle(x0, y0, x1, y1, fill=colorArray[i])
#         canvas.create_text(x0 + 2, y0, anchor=tk.SW, text=str(data[i]), font=("Arial", 8))

#     root.update_idletasks()

# def generate():
#     global data
#     data = [random.randint(10, 100) for _ in range(10)]
# #     drawData(data, ['skyblue' for x in range(len(data))])

# # def start_sort():
# #     global data
# #     if not data:
# #         return

# #     if algo_menu.get() == "Bubble Sort":
# #         bubble_sort(data, drawData, speed_scale.get())
# #     elif algo_menu.get() == "Insertion Sort":
# #         insertion_sort(data, drawData, speed_scale.get())

# # # -----------------------------
# # # GUI Setup
# # # -----------------------------
# # root = tk.Tk()
# # root.title("Sorting Algorithm Visualizer - MCA Project")
# # root.maxsize(900, 600)
# # root.config(bg="lightgray")

# # algo_name = tk.StringVar()
# # algo_menu = ttk.Combobox(root, textvariable=algo_name, values=['Bubble Sort', 'Insertion Sort'])
# # algo_menu.current(0)
# # algo_menu.grid(row=0, column=0, padx=5, pady=5)

# # speed_scale = tk.DoubleVar()
# # ttk.Scale(root, from_=0.01, to=0.3, length=200, orient='horizontal', variable=speed_scale).grid(row=0, column=1, padx=5, pady=5)

# # tk.Button(root, text="Generate Data", command=generate, bg="skyblue").grid(row=0, column=2, padx=5, pady=5)
# # tk.Button(root, text="Start Sorting", command=start_sort, bg="lightgreen").grid(row=0, column=3, padx=5, pady=5)

# # canvas = tk.Canvas(root, width=600, height=300, bg="white")
# # canvas.grid(row=1, column=0, columnspan=4, padx=10, pady=10)

# # root.mainloop()

# import tkinter as tk
# from tkinter import ttk, messagebox
# import heapq

# # ----------------------------
# # Dijkstra’s Algorithm Function
# # ----------------------------
# def dijkstra(graph, start):
#     distances = {node: float('inf') for node in graph}
#     distances[start] = 0
#     pq = [(0, start)]

#     while pq:
#         current_distance, current_node = heapq.heappop(pq)

#         if current_distance > distances[current_node]:
#             continue

#         for neighbor, weight in graph[current_node].items():
#             distance = current_distance + weight
#             if distance < distances[neighbor]:
#                 distances[neighbor] = distance
#                 heapq.heappush(pq, (distance, neighbor))

#     return distances

# # ----------------------------
# # GUI Functions
# # ----------------------------
# def find_shortest_path():
#     start = start_city.get()
#     if start == "":
#         messagebox.showwarning("Warning", "Please select a start city!")
#         return
#     distances = dijkstra(graph, start)
#     result_text = f"Shortest Distances from City {start}:\n\n"
#     for city, dist in distances.items():
#         result_text += f"{start} ➜ {city} : {dist} units\n"
#     result_label.config(text=result_text)

# # ----------------------------
# # Example Graph (Cities)
# # ----------------------------
# graph = {
#     'A': {'B': 4, 'C': 2},
#     'B': {'A': 4, 'C': 5, 'D': 10},
#     'C': {'A': 2, 'B': 5, 'D': 3, 'E': 4},
#     'D': {'B': 10, 'C': 3, 'E': 1},
#     'E': {'C': 4, 'D': 1}
# }

# # ----------------------------
# # Tkinter GUI
# # ----------------------------
# root = tk.Tk()
# root.title("Shortest Path Finder (Dijkstra’s Algorithm)")
# root.geometry("500x450")
# root.config(bg="#F0F8FF")

# tk.Label(root, text="Shortest Path Finder", font=("Arial", 18, "bold"), bg="#F0F8FF", fg="#003366").pack(pady=10)

# frame = tk.Frame(root, bg="#F0F8FF")
# frame.pack(pady=10)

# tk.Label(frame, text="Select Start City:", font=("Arial", 12), bg="#F0F8FF").grid(row=0, column=0, padx=10, pady=5)
# start_city = ttk.Combobox(frame, values=list(graph.keys()), font=("Arial", 12), width=5)
# start_city.grid(row=0, column=1, padx=10, pady=5)

# tk.Button(root, text="Find Shortest Path", command=find_shortest_path, bg="#4682B4", fg="white",
#           font=("Arial", 12, "bold"), relief="raised", padx=10, pady=5).pack(pady=10)

# result_label = tk.Label(root, text="", font=("Consolas", 12), bg="white", justify="left",
#                         anchor="nw", relief="sunken", width=45, height=10)
# result_label.pack(pady=10)

# tk.Label(root, text="(Uses Dijkstra’s Greedy Algorithm)", font=("Arial", 10, "italic"), bg="#F0F8FF", fg="gray").pack(pady=5)

# root.mainloop()



# import tkinter as tk
# import random
# import time

# root = tk.Tk()
# root.title("Sorting Visualizer (DAA Project)")
# root.config(bg="white")

# canvas = tk.Canvas(root, width=600, height=300, bg="white")
# canvas.pack(pady=20)

# # Generate random data
# data = [random.randint(10, 100) for _ in range(20)]

# # Draw bars
# def draw_data(data, color_array):
#     canvas.delete("all")
#     c_height = 300
#     c_width = 600
#     x_width = c_width / (len(data) + 1)
#     offset = 10
#     spacing = 5
#     normalized_data = [i / max(data) for i in data]

#     for i, height in enumerate(normalized_data):
#         x0 = i * x_width + offset + spacing
#         y0 = c_height - height * 250
#         x1 = (i + 1) * x_width + offset
#         y1 = c_height
#         canvas.create_rectangle(x0, y0, x1, y1, fill=color_array[i])
#     root.update_idletasks()

# # Bubble Sort Algorithm
# def bubble_sort():
#     for i in range(len(data) - 1):
#         for j in range(len(data) - i - 1):
#             if data[j] > data[j + 1]:
#                 data[j], data[j + 1] = data[j + 1], data[j]
#             draw_data(data, ["skyblue" if x != j and x != j+1 else "orange" for x in range(len(data))])
#             time.sleep(0.1)
#     draw_data(data, ["lightgreen" for _ in range(len(data))])

# # Buttons
# btn_frame = tk.Frame(root, bg="white")
# btn_frame.pack(pady=10)

# generate_btn = tk.Button(btn_frame, text="Generate New Data", command=lambda: regenerate(), bg="gray", fg="white", font=("Arial", 12))
# generate_btn.grid(row=0, column=0, padx=10)

# sort_btn = tk.Button(btn_frame, text="Start Bubble Sort", command=bubble_sort, bg="steelblue", fg="white", font=("Arial", 12))
# sort_btn.grid(row=0, column=1, padx=10)

# def regenerate():
#     global data
#     data = [random.randint(10, 100) for _ in range(20)]
#     draw_data(data, ["skyblue" for _ in range(len(data))])

# draw_data(data, ["skyblue" for _ in range(len(data))])
# root.mainloop()


# =====================================================================
# Project Title: Smart Path Finder using Dijkstra’s Algorithm
# Course: MCA 1st Year
# Student Name: Monika Agarwal
# UID: 25MCC20032
# Guided By: Ms. Deepali
# =====================================================================

# import heapq
# import networkx as nx
# import matplotlib.pyplot as plt

# # -------------------------------
# # Function: Dijkstra's Algorithm
# # -------------------------------
# def dijkstra(graph, start):
#     distances = {node: float('inf') for node in graph}
#     distances[start] = 0
#     pq = [(0, start)]  # Priority queue: (distance, node)

#     while pq:
#         current_distance, current_node = heapq.heappop(pq)

#         # If we already found a shorter path, skip
#         if current_distance > distances[current_node]:
#             continue

#         for neighbor, weight in graph[current_node].items():
#             distance = current_distance + weight

#             # Update if a shorter path is found
#             if distance < distances[neighbor]:
#                 distances[neighbor] = distance
#                 heapq.heappush(pq, (distance, neighbor))

#     return distances

# # --------------------------------
# # Function: Display Graph visually
# # --------------------------------
# def display_graph(graph, distances, start):
#     G = nx.Graph()

#     # Add edges
#     for node in graph:
#         for neighbor, weight in graph[node].items():
#             G.add_edge(node, neighbor, weight=weight)

#     pos = nx.spring_layout(G, seed=42)
#     labels = nx.get_edge_attributes(G, 'weight')

#     plt.figure(figsize=(7, 5))
#     nx.draw(G, pos, with_labels=True, node_color="skyblue",
#             node_size=2000, font_size=12, font_weight='bold', edge_color="gray")
#     nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

#     plt.title(f"Graph Visualization - Starting Node: {start}", fontsize=14, fontweight='bold')
#     plt.show()

# # -------------------------------
# # Main Program Execution
# # -------------------------------
# if __name__ == "__main__":
#     print("===== SMART PATH FINDER USING DIJKSTRA'S ALGORITHM =====\n")

#     # Example graph representation
#     graph = {
#         'A': {'B': 4, 'C': 2},
#         'B': {'A': 4, 'C': 1, 'D': 5},
#         'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
#         'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
#         'E': {'C': 10, 'D': 2, 'Z': 3},
#         'Z': {'D': 6, 'E': 3}
#     }

#     print("Available Nodes:", ', '.join(graph.keys()))
#     start_node = input("Enter the starting node: ").strip().upper()

#     if start_node not in graph:
#         print("Invalid node! Please restart and choose a valid node.")
#     else:
#         distances = dijkstra(graph, start_node)

#         print(f"\nShortest distances from node {start_node}:")
#         for node, distance in distances.items():
#             print(f" → {start_node} → {node}: {distance}")

#         # Visualize the graph
#         display_graph(graph, distances, start_node)

#         print("\n✅ Dijkstra’s Algorithm executed successfully!")
#         print("✅ Visualization displayed using NetworkX & Matplotlib.")


  # =====================================================================
# Project Title : Smart Path Finder using Dijkstra’s Algorithm
# Course        : MCA 1st Year
# Student Name  : Monika Agarwal
# UID           : 25MCC20032
# Guided By     : Ms. Deepali
# =====================================================================

# import heapq
# import networkx as nx
# import matplotlib.pyplot as plt

# # ---------------------------------------------------------------------
# # Function: Dijkstra's Algorithm Implementation
# # ---------------------------------------------------------------------
# def dijkstra(graph, start):
#     # Initialize all distances as infinity
#     distances = {node: float('inf') for node in graph}
#     distances[start] = 0  # Distance to start node is 0

#     # Priority queue to fetch the node with the smallest distance
#     pq = [(0, start)]  # (distance, node)

#     while pq:
#         current_distance, current_node = heapq.heappop(pq)

#         # Skip if we've already found a shorter path before
#         if current_distance > distances[current_node]:
#             continue

#         # Explore all connected neighbors
#         for neighbor, weight in graph[current_node].items():
#             distance = current_distance + weight

#             # Update if a shorter path is found
#             if distance < distances[neighbor]:
#                 distances[neighbor] = distance
#                 heapq.heappush(pq, (distance, neighbor))

#     return distances


# # ---------------------------------------------------------------------
# # Function: Display Graph visually using NetworkX
# # ---------------------------------------------------------------------
# def display_graph(graph, start, distances):
#     G = nx.Graph()

#     # Add weighted edges
#     for node in graph:
#         for neighbor, weight in graph[node].items():
#             G.add_edge(node, neighbor, weight=weight)

#     pos = nx.spring_layout(G, seed=42)
#     edge_labels = nx.get_edge_attributes(G, 'weight')

#     # Draw graph nodes and edges
#     plt.figure(figsize=(8, 6))
#     nx.draw(
#         G, pos, with_labels=True, node_color="#7FB3D5",
#         node_size=2000, font_size=12, font_weight='bold', edge_color="#566573"
#     )
#     nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')

#     plt.title(f"Graph Visualization (Start Node: {start})", fontsize=14, fontweight='bold')
#     plt.show()


# # ---------------------------------------------------------------------
# # Function: Nicely formatted output display
# # ---------------------------------------------------------------------
# def display_output(distances, start):
#     print("\n" + "="*70)
#     print(f"📍 SHORTEST DISTANCE FROM NODE {start}")
#     print("="*70)
#     print(f"{'Node':<10}{'Distance from Source':>25}")
#     print("-"*40)
#     for node, distance in distances.items():
#         print(f"{node:<10}{distance:>25}")
#     print("="*70)
#     print("✅ Dijkstra’s Algorithm executed successfully!\n")


# # ---------------------------------------------------------------------
# # Main Program
# # ---------------------------------------------------------------------
# if __name__ == "__main__":
#     print("\n🔹 SMART PATH FINDER USING DIJKSTRA’S ALGORITHM 🔹\n")

#     # Graph definition (Adjacency list representation)
#     graph = {
#         'A': {'B': 4, 'C': 2},
#         'B': {'A': 4, 'C': 1, 'D': 5},
#         'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
#         'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
#         'E': {'C': 10, 'D': 2, 'Z': 3},
#         'Z': {'D': 6, 'E': 3}
#     }

#     print("Available Nodes:", ", ".join(graph.keys()))
#     start_node = input("Enter the starting node: ").strip().upper()

#     if start_node not in graph:
#         print("❌ Invalid node! Please restart and choose from:", list(graph.keys()))
#     else:
#         # Run Dijkstra
#         distances = dijkstra(graph, start_node)

#         # Display results
#         display_output(distances, start_node)

#         # Visualize the graph
#         display_graph(graph, start_node, distances)

# =====================================================================
# Project Title : Smart Path Finder using Dijkstra’s Algorithm
# Course        : MCA 1st Year
# Student Name  : Monika Agarwal
# UID           : 25MCC20032
# Guided By     : Ms. Deepali
# =====================================================================

# import heapq
# import networkx as nx
# import matplotlib.pyplot as plt

# # ---------------------------------------------------------------------
# # Function: Dijkstra's Algorithm Implementation
# # ---------------------------------------------------------------------
# def dijkstra(graph, start):
#     # Initialize all distances and shortest paths
#     distances = {node: float('inf') for node in graph}
#     previous_nodes = {node: None for node in graph}
#     distances[start] = 0

#     # Priority queue (min-heap)
#     pq = [(0, start)]

#     while pq:
#         current_distance, current_node = heapq.heappop(pq)

#         # Skip outdated paths
#         if current_distance > distances[current_node]:
#             continue

#         for neighbor, weight in graph[current_node].items():
#             distance = current_distance + weight

#             if distance < distances[neighbor]:
#                 distances[neighbor] = distance
#                 previous_nodes[neighbor] = current_node
#                 heapq.heappush(pq, (distance, neighbor))

#     return distances, previous_nodes


# # ---------------------------------------------------------------------
# # Function: Reconstruct the shortest path to a given target node
# # ---------------------------------------------------------------------
# def get_path(previous_nodes, start, target):
#     path = []
#     current = target
#     while current is not None:
#         path.insert(0, current)
#         current = previous_nodes[current]
#     if path[0] == start:
#         return " → ".join(path)
#     else:
#         return "No path found"


# # ---------------------------------------------------------------------
# # Function: Display Graph visually using NetworkX
# # ---------------------------------------------------------------------
# def display_graph(graph, start):
#     G = nx.Graph()
#     for node in graph:
#         for neighbor, weight in graph[node].items():
#             G.add_edge(node, neighbor, weight=weight)

#     pos = nx.spring_layout(G, seed=42)
#     edge_labels = nx.get_edge_attributes(G, 'weight')

#     plt.figure(figsize=(8, 6))
#     nx.draw(G, pos, with_labels=True,
#             node_color="#82E0AA", node_size=2000,
#             font_size=12, font_weight='bold',
#             edge_color="#616A6B")
#     nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')

#     plt.title(f"Graph Visualization (Start Node: {start})", fontsize=14, fontweight='bold')
#     plt.show()


# # ---------------------------------------------------------------------
# # Function: Nicely formatted console output
# # ---------------------------------------------------------------------
# def display_output(distances, previous_nodes, start):
#     print("\n" + "="*70)
#     print(f"📍 SHORTEST DISTANCES FROM SOURCE NODE '{start}'")
#     print("="*70)
#     print(f"{'Target Node':<15}{'Distance':<15}{'Shortest Path'}")
#     print("-"*70)

#     for node in distances:
#         path = get_path(previous_nodes, start, node)
#         print(f"{node:<15}{distances[node]:<15}{path}")

#     print("="*70)
#     print("✅ Algorithm executed successfully!\n")


# # ---------------------------------------------------------------------
# # Main Program
# # ---------------------------------------------------------------------
# if __name__ == "__main__":
#     print("\n🔹 SMART PATH FINDER USING DIJKSTRA’S ALGORITHM 🔹\n")

#     # Example weighted graph
#     graph = {
#         'A': {'B': 4, 'C': 2},
#         'B': {'A': 4, 'C': 1, 'D': 5},
#         'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
#         'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
#         'E': {'C': 10, 'D': 2, 'Z': 3},
#         'Z': {'D': 6, 'E': 3}
#     }

#     print("Available Nodes:", ", ".join(graph.keys()))
#     start_node = input("Enter the starting node: ").strip().upper()

#     if start_node not in graph:
#         print("❌ Invalid node! Please restart and choose from:", list(graph.keys()))
#     else:
#         distances, previous_nodes = dijkstra(graph, start_node)
#         display_output(distances, previous_nodes, start_node)
#         display_graph(graph, start_node)

# =====================================================================
# Project Title : Smart Path Finder using Dijkstra’s Algorithm
# Course        : MCA 1st Year
# Student Name  : Monika Agarwal
# UID           : 25MCC20032
# Guided By     : Ms. Deepali
# # =====================================================================

# import heapq
# import networkx as nx
# import matplotlib.pyplot as plt

# # ---------------------------------------------------------------------
# # Function: Dijkstra's Algorithm Implementation
# # ---------------------------------------------------------------------
# def dijkstra(graph, start):
#     # Initialize all distances and shortest paths
#     distances = {node: float('inf') for node in graph}
#     previous_nodes = {node: None for node in graph}
#     distances[start] = 0

#     # Priority queue (min-heap)
#     pq = [(0, start)]

#     while pq:
#         current_distance, current_node = heapq.heappop(pq)

#         # Skip outdated paths
#         if current_distance > distances[current_node]:
#             continue

#         for neighbor, weight in graph[current_node].items():
#             distance = current_distance + weight

#             if distance < distances[neighbor]:
#                 distances[neighbor] = distance
#                 previous_nodes[neighbor] = current_node
#                 heapq.heappush(pq, (distance, neighbor))

#     return distances, previous_nodes


# # ---------------------------------------------------------------------
# # Function: Reconstruct the shortest path to a given target node
# # ---------------------------------------------------------------------
# def get_path(previous_nodes, start, target):
#     path = []
#     current = target
#     while current is not None:
#         path.insert(0, current)
#         current = previous_nodes[current]
#     if path[0] == start:
#         return " → ".join(path)
#     else:
#         return "No path found"


# # ---------------------------------------------------------------------
# # Function: Display Graph visually using NetworkX
# # ---------------------------------------------------------------------
# def display_graph(graph, start):
#     G = nx.Graph()
#     for node in graph:
#         for neighbor, weight in graph[node].items():
#             G.add_edge(node, neighbor, weight=weight)

#     pos = nx.spring_layout(G, seed=42)
#     edge_labels = nx.get_edge_attributes(G, 'weight')

#     plt.figure(figsize=(8, 6))
#     nx.draw(G, pos, with_labels=True,
#             node_color="#82E0AA", node_size=2000,
#             font_size=12, font_weight='bold',
#             edge_color="#616A6B")
#     nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')

#     plt.title(f"Graph Visualization (Start Node: {start})", fontsize=14, fontweight='bold')
#     plt.show()


# # ---------------------------------------------------------------------
# # Function: Nicely formatted console output
# # ---------------------------------------------------------------------
# def display_output(distances, previous_nodes, start):
#     print("\n" + "="*70)
#     print(f"📍 SHORTEST DISTANCES FROM SOURCE NODE '{start}'")
#     print("="*70)
#     print(f"{'Target Node':<15}{'Distance':<15}{'Shortest Path'}")
#     print("-"*70)

#     for node in distances:
#         path = get_path(previous_nodes, start, node)
#         print(f"{node:<15}{distances[node]:<15}{path}")

#     print("="*70)
#     print("✅ Algorithm executed successfully!\n")


# # ---------------------------------------------------------------------
# # Main Program
# # ---------------------------------------------------------------------
# if __name__ == "__main__":
#     print("\n🔹 SMART PATH FINDER USING DIJKSTRA’S ALGORITHM 🔹\n")

#     # Example weighted graph
#     graph = {
#         'A': {'B': 4, 'C': 2},
#         'B': {'A': 4, 'C': 1, 'D': 5},
#         'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
#         'D': {'B': 5, 'C': 8, 'E': 2, 'Z': 6},
#         'E': {'C': 10, 'D': 2, 'Z': 3},
#         'Z': {'D': 6, 'E': 3}
#     }

#     print("Available Nodes:", ", ".join(graph.keys()))
#     start_node = input("Enter the starting node: ").strip().upper()

#     if start_node not in graph:
#         print("❌ Invalid node! Please restart and choose from:", list(graph.keys()))
#     else:
#         distances, previous_nodes = dijkstra(graph, start_node)
#         display_output(distances, previous_nodes, start_node)
#         display_graph(graph, start_node)


# Simple Dijkstra's Algorithm in Python

# graph = {
#     'A': {'B': 1, 'C': 4},
#     'B': {'C': 2, 'D': 5},
#     'C': {'D': 1},
#     'D': {}
# }

# start = 'A'
# unvisited = list(graph.keys())
# distance = {node: float('inf') for node in graph}
# distance[start] = 0

# while unvisited:
#     # Find unvisited node with the smallest distance
#     min_node = None
#     for node in unvisited:
#         if min_node is None or distance[node] < distance[min_node]:
#             min_node = node

#     # Update distances to neighboring nodes
#     for neighbor, weight in graph[min_node].items():
#         new_distance = distance[min_node] + weight
#         if new_distance < distance[neighbor]:
#             distance[neighbor] = new_distance

#     # Mark node as visited
#     unvisited.remove(min_node)

# # Print the result
# print("Shortest distances from node", start)
# for node in distance:
#     print(node, ":", distance[node])


# Dijkstra's Algorithm (very simple version)

# graph = {
#     'A': {'B': 1, 'C': 4},
#     'B': {'C': 2, 'D': 5},
#     'C': {'D': 1},
#     'D': {}
# }

# start = 'A'
# visited = []
# distance = {node: float('inf') for node in graph}
# distance[start] = 0

# while len(visited) < len(graph):
#     # find unvisited node with smallest distance
#     min_node = None
#     for node in graph:
#         if node not in visited:
#             if min_node is None or distance[node] < distance[min_node]:
#                 min_node = node

#     # update distances for neighbors
#     for neighbor, weight in graph[min_node].items():
#         if distance[min_node] + weight < distance[neighbor]:
#             distance[neighbor] = distance[min_node] + weight

#     visited.append(min_node)

# # print results
# print("Shortest distances from", start)
# for node in distance:
#     print(node, ":", distance[node])

# # Warshall's Algorithm to find Transitive Closure of a Directed Graph

# # Adjacency matrix representation of the graph
# graph = [
#     [1, 1, 0, 0],
#     [0, 1, 1, 0],
#     [0, 0, 1, 1],
#     [0, 0, 0, 1]
# ]

# n = len(graph)

# # Warshall's Algorithm
# for k in range(n):
#     for i in range(n):
#         for j in range(n):
#             graph[i][j] = graph[i][j] or (graph[i][k] and graph[k][j])

# # Print Transitive Closure
# print("Transitive Closure of the given graph:")
# for row in graph:
#     print(row)
 

# import tkinter as tk

# running = False
# count = 0

# def process():
#     global count
#     if running:
#         count += 1
#         label.config(text=f"Process running... Count: {count}")
#         root.after(1000, process)  # run again after 1 second

# def start():
#     global running
#     if not running:
#         running = True
#         label.config(text="Process started...")
#         process()

# def stop():
#     global running
#     running = False
#     label.config(text="Process stopped.")

# # --- GUI setup ---
# root = tk.Tk()
# root.title("Process Control")
# root.geometry("300x200")

# tk.Label(root, text="Simple Process Control", font=("Arial", 14, "bold")).pack(pady=10)

# tk.Button(root, text="Start", command=start, bg="lightgreen", width=10).pack(pady=5)
# tk.Button(root, text="Stop", command=stop, bg="tomato", width=10).pack(pady=5)

# label = tk.Label(root, text="Process stopped.", font=("Arial", 12))
# label.pack(pady=10)

# root.mainloop()



#BAR PLOT

# import matplotlib.pyplot as plt

# # Data
# subjects = ['Math', 'Science', 'English', 'History', 'Art']
# scores = [85, 90, 78, 88, 76]

# # Create bar graph
# plt.bar(subjects, scores, color='skyblue')

# # Add labels and title
# plt.xlabel('Subjects')
# plt.ylabel('Scores')
# plt.title('Student Performance in Different Subjects')

# # Show the graph
# plt.show()

# PIE CHART

# import matplotlib.pyplot as plt

# # Data
# activities = ['Sleep', 'Work', 'Exercise', 'Leisure', 'Others']
# hours = [8, 9, 2, 3, 2]

# # Create pie chart
# plt.pie(hours, labels=activities, autopct='%1.1f%%', startangle=90, colors=['lightblue', 'lightgreen', 'pink', 'orange', 'violet'])

# # Add title
# plt.title('Daily Time Distribution')

# # Display chart
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# # Data
# x = np.linspace(-10, 10, 100)  # Generate 100 points between -10 and 10
# y = x**2  # Compute y = x^2

# # Plot
# plt.plot(x, y, color='purple', linewidth=2)

# # Add labels and title
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.title('Plot of y = x²')

# # Add grid for better readability
# plt.grid(True)

# # Show the plot
# plt.show()

