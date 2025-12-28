def compute_tax(status, income):
    #Tax brackets for 2009
    brackets = [
        [8350, 33950, 82250, 171550, 372950],   # 0 - Single
        [16700, 67900, 137050, 208850, 372950], # 1 - Married jointly
        [8350, 33950, 68525, 104425, 186475],   # 2 - Married separately
        [11950, 45500, 117450, 190200, 372950], # 3 - Head of household
    ]

    rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]
    limits = brackets[status]

    tax = 0
    previous = 0

    for i in range(len(limits)):
        if income > limits[i]:
            tax += (limits[i] - previous) * rates[i]
            previous = limits[i]
        else:
            tax += (income - previous) * rates[i]
            return tax

    #income above top bracket
    tax += (income - limits[-1]) * rates[-1]
    return tax

# -------------- SAFE INPUT FUNCTIONS -----------

def get_status():
    while True:
        try:
            s = int(input("\nEnter filing status:\n"
                          " 0 - Single\n"
                          " 1 - Married filing jointly or qualifying widow(er)\n"
                          " 2 - Married filing separately\n"
                          " 3 - Head of household\n"
                          "Your choice: "))
            if s in [0, 1, 2, 3]:
                return s
            else:
                print("❌ Invalid choice. Enter only 0, 1, 2, or 3.")
        except ValueError:
            print("❌ Please enter a number only.")

def get_income():
    while True:
        try:
            inc = float(input("Enter your taxable income: $"))
            if inc >= 0:
                return inc
            else:
                print("❌ Income cannot be negative.")
        except ValueError:
            print("❌ Please enter a valid number (e.g., 50000).")

# ---------------- MAIN PROGRAM ----------------- #

print("\n=== U.S. Personal Income Tax Calculator (2009 Rates) ===")

status = get_status()
income = get_income()

tax = compute_tax(status, income)

print("\n----------------------------------------")
print(f" Filing Status: {status}")
print(f" Taxable Income: ${income:,.2f}")
print("----------------------------------------")
print(f" ➤ Total Tax Owed: ${tax:,.2f}")
print("----------------------------------------\n")

input("\nPress Enter to exit...")