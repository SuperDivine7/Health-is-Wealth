# Create menu & Making Imports

import tkinter as tk
from tkinter import ttk

import pandas as pd
import matplotlib.pyplot as plt
from analysis import load_data, group_avg, sp_corr, plot_scatter

# Imports for input

import csv
from datetime import datetime
from tkinter import messagebox
from load_data import import_csv

# Load data
df = load_data()

# Colour palette
BG = "#FFF0F5"
PINK = "#F5C2D7"
HEADING = "#B84C79"
TEXT = "#873455"


# Create main window
root = tk.Tk()
root.title("Health-is-Wealth")
root.geometry("1000x800")
root.configure(bg=BG)

# Title
heading = tk.Label(
    root,
    text="♡‧₊˚ Health is Wealth ˚₊‧♡",
    font=("Segoe UI", 26, "bold"),
    bg=BG,
    fg=HEADING
)
heading.pack(pady=(20, 5))

# Subtitle
subtitle = tk.Label(
    root,
    text="My personal wellness",
    font=("Segoe UI", 12),
    bg=BG,
    fg=TEXT
)
subtitle.pack(pady=(0, 20))

def view_data():
    results.delete("1.0", tk.END)
    results.insert(tk.END, df.to_string(index=False))

def descriptive_stats():
    results.delete("1.0", tk.END)
    results.insert(tk.END, df.describe().round(2).to_string())

def correlation():
    col1 = feature1.get()
    col2 = feature2.get()

    results.delete("1.0", tk.END)

    if col1 == col2:
        results.insert(tk.END, "Please select two different features.")
        return

    corr = sp_corr(df, col1, col2, "pearson")

    results.insert(tk.END, f"Correlation between {col1} and {col2}:\n")
    results.insert(tk.END, f"Pearson correlation: {corr:.2f}")

def scatter_chart():
    col1 = feature1.get()
    col2 = feature2.get()

    if col1 == col2:
        results.delete("1.0", tk.END)
        results.insert(tk.END, "Please select two different features.")
        return

    plot_scatter(df, col1, col2)

def grouped_analysis():
    group_col = group_feature.get()
    value_col = feature2.get()

    results.delete("1.0", tk.END)

    if group_col == value_col:
        results.insert(tk.END, "Please select different features.")
        return

    result = group_avg(df, group_col, value_col)

    results.insert(tk.END, f"{value_col} grouped by {group_col}:\n\n")
    results.insert(tk.END, result.to_string())

def filter_data():
    col = feature1.get()

    results.delete("1.0", tk.END)

    try:
        minimum = float(filter_value.get())
    except ValueError:
        results.insert(tk.END, "Please enter a valid number.")
        return

    filtered = df[df[col] >= minimum]

    if filtered.empty:
        results.insert(tk.END, "No matching records found.")
    else:
        results.insert(tk.END, filtered.to_string(index=False))

def add_record():
    input_window = tk.Toplevel(root)
    input_window.title("Add New Record")
    input_window.geometry("400x550")
    input_window.configure(bg=BG)

    tk.Label(
        input_window,
        text="Add Daily Record",
        font=("Segoe UI", 18, "bold"),
        bg=BG,
        fg=HEADING
    ).pack(pady=15)

    fields = [
        "date", "time", "calories", "weight",
        "sleep_hrs", "activity_mins", "mood", "screen_time"
    ]

    entries = {}

    for field in fields:
        tk.Label(input_window, text=field,
                 bg=BG, fg=TEXT).pack()

        entry = tk.Entry(input_window)
        entry.pack(pady=3)

        entries[field] = entry

    entries["date"].insert(0, datetime.now().strftime("%Y-%m-%d"))
    entries["time"].insert(0, datetime.now().strftime("%H:%M"))

# Available numerical features
features = [
    "calories", "weight", "sleep_hrs",
    "activity_mins", "mood", "screen_time"
]

# First feature
tk.Label(root, text="Select first feature",
         bg=BG, fg=TEXT).pack()

feature1 = ttk.Combobox(
    root, values=features, state="readonly"
)
feature1.pack(pady=5)
feature1.set("sleep_hrs")

# Second feature
tk.Label(root, text="Select second feature",
         bg=BG, fg=TEXT).pack()

feature2 = ttk.Combobox(
    root, values=features, state="readonly"
)
feature2.pack(pady=5)
feature2.set("weight")

# Grouping categories
groups = ["mood", "activity_level", "day", "weekend"]

tk.Label(root, text="Group by",
         bg=BG, fg=TEXT).pack()

group_feature = ttk.Combobox(
    root, values=groups, state="readonly"
)

group_feature.pack(pady=5)
group_feature.set("mood")

# Filter input
tk.Label(root, text="Minimum value for first feature",
         bg=BG, fg=TEXT).pack()

filter_value = tk.Entry(root)
filter_value.pack(pady=5)

# Buttons

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=10)

view_button = tk.Button(
    button_frame,
    text="View My Data", command=view_data,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

view_button.grid(row=0, column=0, padx=5, pady=5)

stats_button = tk.Button(
    button_frame,
    text="Descriptive Statistics", command=descriptive_stats,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

stats_button.grid(row=0, column=1, padx=5, pady=5)

corr_button = tk.Button(
    button_frame,
    text="Correlation Analysis", command=correlation,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

corr_button.grid(row=0, column=2, padx=5, pady=5)

scatter_button = tk.Button(
    button_frame,
    text="Scatter Plot", command=scatter_chart,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

scatter_button.grid(row=1, column=0, padx=5, pady=5)

group_button = tk.Button(
    button_frame,
    text="Grouped Analysis", command=grouped_analysis,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

group_button.grid(row=1, column=1, padx=5, pady=5)

filter_button = tk.Button(
    button_frame,
    text="Filter Data", command=filter_data,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

filter_button.grid(row=1, column=2, padx=5, pady=5)

add_button = tk.Button(
    button_frame,
    text="Add New Record", command=add_record,
    bg=PINK,
    fg=TEXT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    width=22
)

add_button.grid(row=2, column=0, columnspan=3, pady=5)

# Results Box

results = tk.Text(
    root,
    height=18,
    width=110,
    bg="white",
    fg=TEXT,
    font=("Consolas", 10),
    relief="flat"
)

results.pack(padx=20, pady=15, fill="both", expand=True)


# Run application
root.mainloop()