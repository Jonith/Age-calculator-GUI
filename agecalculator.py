import tkinter as tk
from tkinter import messagebox
from datetime import date


def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        birth_date = date(year, month, day)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid date in numerical form.")
        return

    today = date.today()
    age_years = today.year - birth_date.year
    age_months = today.month - birth_date.month
    age_days = today.day - birth_date.day

    if age_days < 0:
        age_months -= 1
        previous_month = today.month - 1 or 12
        previous_month_year = today.year if today.month != 1 else today.year - 1
        days_in_previous_month = (date(previous_month_year, previous_month % 12 + 1, 1) - date(previous_month_year, previous_month, 1)).days
        age_days += days_in_previous_month

    if age_months < 0:
        age_years -= 1
        age_months += 12

    if birth_date > today:
        messagebox.showerror("Invalid Date", "Date of birth cannot be in the future.")
        return

    result_text = f"Age: {age_years} years, {age_months} months, {age_days} days"
    result_label.config(text=result_text)


root = tk.Tk()
root.title("Age Calculator")
root.geometry("350x230")
root.resizable(False, False)

header_label = tk.Label(root, text="Enter your date of birth", font=("Helvetica", 14, "bold"))
header_label.pack(pady=10)

input_frame = tk.Frame(root)
input_frame.pack(pady=5)

# Day
day_label = tk.Label(input_frame, text="Day")
day_label.grid(row=0, column=0, padx=5, pady=5)
day_entry = tk.Entry(input_frame, width=5)
day_entry.grid(row=1, column=0, padx=5, pady=5)

# Month
month_label = tk.Label(input_frame, text="Month")
month_label.grid(row=0, column=1, padx=5, pady=5)
month_entry = tk.Entry(input_frame, width=5)
month_entry.grid(row=1, column=1, padx=5, pady=5)

# Year
year_label = tk.Label(input_frame, text="Year")
year_label.grid(row=0, column=2, padx=5, pady=5)
year_entry = tk.Entry(input_frame, width=8)
year_entry.grid(row=1, column=2, padx=5, pady=5)

calculate_button = tk.Button(root, text="Calculate Age", command=calculate_age, width=20, bg="#4CAF50", fg="white")
calculate_button.pack(pady=15)

result_label = tk.Label(root, text="Age: ", font=("Helvetica", 12))
result_label.pack(pady=5)

root.mainloop()
