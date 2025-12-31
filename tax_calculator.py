import tkinter as tk
from tkinter import messagebox

# ---------------- Tax Calculation Function ----------------
def calculate_tax():
    try:
        status = status_var.get()
        income = float(income_entry.get())

        if income < 0:
            raise ValueError

        if status == 0:  # Single
            brackets = [
                (8350, 0.10),
                (33950, 0.15),
                (82250, 0.25),
                (171550, 0.28),
                (372950, 0.33),
                (float('inf'), 0.35)
            ]

        elif status == 1:  # Married Filing Jointly
            brackets = [
                (16700, 0.10),
                (67900, 0.15),
                (137050, 0.25),
                (208850, 0.28),
                (372950, 0.33),
                (float('inf'), 0.35)
            ]

        elif status == 2:  # Married Filing Separately
            brackets = [
                (8350, 0.10),
                (33950, 0.15),
                (68525, 0.25),
                (104425, 0.28),
                (186475, 0.33),
                (float('inf'), 0.35)
            ]

        elif status == 3:  # Head of Household
            brackets = [
                (11950, 0.10),
                (45500, 0.15),
                (117450, 0.25),
                (190200, 0.28),
                (372950, 0.33),
                (float('inf'), 0.35)
            ]

        tax = 0
        previous = 0

        for limit, rate in brackets:
            if income > limit:
                tax += (limit - previous) * rate
                previous = limit
            else:
                tax += (income - previous) * rate
                break

        result_label.config(
            text=f"Total Tax Due: ${tax:,.2f}",
            fg="#C2185B"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid income amount")

# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("Income Tax Calculator")
root.geometry("420x420")
root.configure(bg="white")
root.resizable(False, False)

# Header
tk.Label(
    root,
    text="2009 US Income Tax Calculator",
    bg="#F8BBD0",
    fg="#880E4F",
    font=("Helvetica", 16, "bold"),
    pady=15
).pack(fill="x")

# Filing Status
tk.Label(
    root,
    text="Filing Status",
    bg="white",
    fg="#AD1457",
    font=("Helvetica", 12, "bold"),
    pady=10
).pack()

status_var = tk.IntVar(value=0)

statuses = [
    ("Single", 0),
    ("Married Filing Jointly / Qualifying Widow(er)", 1),
    ("Married Filing Separately", 2),
    ("Head of Household", 3)
]

for text, value in statuses:
    tk.Radiobutton(
        root,
        text=text,
        variable=status_var,
        value=value,
        bg="white",
        fg="#6A1B9A",
        selectcolor="#FCE4EC",
        font=("Helvetica", 10)
    ).pack(anchor="w", padx=60)

# Income Entry
tk.Label(
    root,
    text="Taxable Income ($)",
    bg="white",
    fg="#AD1457",
    font=("Helvetica", 12, "bold"),
    pady=10
).pack()

income_entry = tk.Entry(
    root,
    font=("Helvetica", 12),
    justify="center",
    width=20,
    relief="solid"
)
income_entry.pack(pady=5)

# Calculate Button
tk.Button(
    root,
    text="Calculate Tax",
    command=calculate_tax,
    bg="#EC407A",
    fg="white",
    font=("Helvetica", 12, "bold"),
    width=18,
    relief="flat"
).pack(pady=20)

# Result
result_label = tk.Label(
    root,
    text="",
    bg="white",
    font=("Helvetica", 14, "bold")
)
result_label.pack()

root.mainloop()