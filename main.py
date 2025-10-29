import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
from database import init_db

init_db()

def add_train():
    conn = sqlite3.connect("railway.db")
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO Train (train_no, name, source, destination, seats_available) VALUES (?, ?, ?, ?, ?)",
                    (train_no_var.get(), train_name_var.get(), source_var.get(), dest_var.get(), seats_var.get()))
        conn.commit()
        messagebox.showinfo("Success", "Train added successfully!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Train number already exists!")
    conn.close()
    view_trains()

def book_ticket():
    conn = sqlite3.connect("railway.db")
    cur = conn.cursor()

    # Check seat availability
    cur.execute("SELECT seats_available FROM Train WHERE train_no=?", (train_no_res_var.get(),))
    train = cur.fetchone()
    if not train:
        messagebox.showerror("Error", "Train not found!")
        return
    seats = train[0]
    if seats <= 0:
        messagebox.showerror("Error", "No seats available!")
        return

    # Insert reservation
    cur.execute("INSERT INTO Reservation (passenger_name, train_no, age, gender, travel_date) VALUES (?, ?, ?, ?, ?)",
                (passenger_name_var.get(), train_no_res_var.get(), age_var.get(), gender_var.get(), date_var.get()))
    cur.execute("UPDATE Train SET seats_available = seats_available - 1 WHERE train_no=?", (train_no_res_var.get(),))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success", "Ticket booked successfully!")
    view_reservations()
    view_trains()

def view_trains():
    for row in train_tree.get_children():
        train_tree.delete(row)
    conn = sqlite3.connect("railway.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM Train")
    for row in cur.fetchall():
        train_tree.insert("", "end", values=row)
    conn.close()

def view_reservations():
    for row in res_tree.get_children():
        res_tree.delete(row)
    conn = sqlite3.connect("railway.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM Reservation")
    for row in cur.fetchall():
        res_tree.insert("", "end", values=row)
    conn.close()

# --- GUI ---
root = tk.Tk()
root.title("Railway Reservation System")
root.geometry("950x600")

notebook = ttk.Notebook(root)
frame_trains = ttk.Frame(notebook)
frame_res = ttk.Frame(notebook)
notebook.add(frame_trains, text="Train Management")
notebook.add(frame_res, text="Ticket Reservation")
notebook.pack(expand=True, fill="both")

# --- Train Management ---
train_no_var = tk.StringVar()
train_name_var = tk.StringVar()
source_var = tk.StringVar()
dest_var = tk.StringVar()
seats_var = tk.IntVar()

tk.Label(frame_trains, text="Train No").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(frame_trains, textvariable=train_no_var).grid(row=0, column=1)
tk.Label(frame_trains, text="Train Name").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(frame_trains, textvariable=train_name_var).grid(row=1, column=1)
tk.Label(frame_trains, text="Source").grid(row=2, column=0, padx=10, pady=5)
tk.Entry(frame_trains, textvariable=source_var).grid(row=2, column=1)
tk.Label(frame_trains, text="Destination").grid(row=3, column=0, padx=10, pady=5)
tk.Entry(frame_trains, textvariable=dest_var).grid(row=3, column=1)
tk.Label(frame_trains, text="Seats Available").grid(row=4, column=0, padx=10, pady=5)
tk.Entry(frame_trains, textvariable=seats_var).grid(row=4, column=1)

tk.Button(frame_trains, text="Add Train", command=add_train).grid(row=5, column=0, columnspan=2, pady=10)

cols = ("Train ID", "Train No", "Name", "Source", "Destination", "Seats Available")
train_tree = ttk.Treeview(frame_trains, columns=cols, show="headings", height=10)
for col in cols:
    train_tree.heading(col, text=col)
train_tree.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

# --- Reservation Management ---
passenger_name_var = tk.StringVar()
train_no_res_var = tk.StringVar()
age_var = tk.StringVar()
gender_var = tk.StringVar()
date_var = tk.StringVar()

tk.Label(frame_res, text="Passenger Name").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(frame_res, textvariable=passenger_name_var).grid(row=0, column=1)
tk.Label(frame_res, text="Train No").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(frame_res, textvariable=train_no_res_var).grid(row=1, column=1)
tk.Label(frame_res, text="Age").grid(row=2, column=0, padx=10, pady=5)
tk.Entry(frame_res, textvariable=age_var).grid(row=2, column=1)
tk.Label(frame_res, text="Gender").grid(row=3, column=0, padx=10, pady=5)
tk.Entry(frame_res, textvariable=gender_var).grid(row=3, column=1)
tk.Label(frame_res, text="Travel Date").grid(row=4, column=0, padx=10, pady=5)
tk.Entry(frame_res, textvariable=date_var).grid(row=4, column=1)

tk.Button(frame_res, text="Book Ticket", command=book_ticket).grid(row=5, column=0, columnspan=2, pady=10)

cols = ("Reservation ID", "Passenger Name", "Train No", "Age", "Gender", "Travel Date")
res_tree = ttk.Treeview(frame_res, columns=cols, show="headings", height=10)
for col in cols:
    res_tree.heading(col, text=col)
res_tree.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

view_trains()
view_reservations()
root.mainloop()