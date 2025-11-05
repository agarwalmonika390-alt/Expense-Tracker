# import tkinter as tk

# root= tk.Tk()
# root.title("my window")
# root.geometry("400x300")

# label=tk.Label(root,text="hii tkinter",font=("arial",16),fg="red")
# label.pack(pady=10)

# def say_hello():
#     label.config(text="hello user")

# button=tk.Button(root,text="click me", command=say_hello)
# button.pack(pady=10)
# root.mainloop()

# import tkinter as tk
# root=tk.Tk()
# root.title=("my window")
# root.geometry=("400x300")

# label=tk.Label(root,text="status:waiting....",font=("arail",16), fg="red")
# label.pack(pady=20)

# def start_action():
#     label.config(text="status running",fg="green")

# def stop_action():
#     label.config(text="stop running",fg="blue")

# start_button=tk.Button(root,text="start", command=start_action)
# start_button.pack(pady=10)

# stop_button=tk.Button(root,text="stop",command=stop_action)
# stop_button.pack(pady=20)
# root.mainloop()


# from tkinter import * 
# from tkinter.ttk import * 
# from time import strftime

# root = Tk()
# root.title('Menu Demonstration')

# menubar = Menu(root)


# file = Menu(menubar, tearoff = 0)
# menubar.add_cascade(label ='File', menu = file)
# file.add_command(label ='New File', command = None)
# file.add_command(label ='Open...', command = None)
# file.add_command(label ='Save', command = None)
# file.add_separator()
# file.add_command(label ='Exit', command = root.destroy)


# edit = Menu(menubar, tearoff = 0)
# menubar.add_cascade(label ='Edit', menu = edit)
# edit.add_command(label ='Cut', command = None)
# edit.add_command(label ='Copy', command = None)
# edit.add_command(label ='Paste', command = None)
# edit.add_command(label ='Select All', command = None)
# edit.add_separator()
# edit.add_command(label ='Find...', command = None)
# edit.add_command(label ='Find again', command = None)

# # display Menu
# root.config(menu = menubar)
# mainloop()

# import tkinter as tk

# # Create main window
# root = tk.Tk()
# root.title("Left Click Binding Example")
# root.geometry("300x200")

# # Function to handle left click
# def on_left_click(event):
#     print(f"Left click at ({event.x}, {event.y})")
#     label.config(text=f"Clicked at ({event.x}, {event.y})")

# # Add a label
# label = tk.Label(root, text="Click anywhere in the window", font=("Arial", 12))
# label.pack(expand=True)

# # Bind left mouse click to window
# root.bind("<Button-1>", on_left_click)

# # Start the GUI event loop
# # root.mainloop()


# import tkinter as tk

# # Create main window
# root = tk.Tk()
# root.title("Mouse Enter and Leave Example")
# root.geometry("300x200")

# # Event handlers
# def on_enter(event):
#     label.config(text="Mouse is inside!", bg="lightgreen")

# def on_leave(event):
#     label.config(text="Mouse left the area", bg="lightcoral")

# # Create a label widget
# label = tk.Label(root, text="Hover over me", bg="lightgray", width=25, height=5, font=("Arial", 12))
# label.pack(pady=40)

# # Bind enter and leave events
# label.bind("<Enter>", on_enter)   # Mouse enters the widget
# label.bind("<Leave>", on_leave)   # Mouse leaves the widget

# # Run main loop
# root.mainloop()

import tkinter as tk

root = tk.Tk()
root.title("Using config() and configure()")
root.geometry("300x200")

def on_enter(event):
    # Using .config() to change properties
    label.config(text="Mouse entered!", bg="lightgreen", fg="black")

def on_leave(event):
    # Using .configure() (same as .config())
    label.configure(text="Mouse left!", bg="lightcoral", fg="white")

def on_click(event):
    label.config(text="Clicked!", bg="lightblue")

# Create a label widget
label = tk.Label(root, text="Hover or click me", bg="lightgray", width=25, height=5, font=("Arial", 12))
label.pack(pady=40)

# Bind mouse events
label.bind("<Enter>", on_enter)
label.bind("<Leave>", on_leave)
label.bind("<Button-1>", on_click)

root.mainloop()


