#----------------- COLORS -----------------
RESET = "\033[0m"
BOLD = "\033[1m"

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"

# --------------- TAX FUNCTION ----------------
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

# ---------------- HEADER ----------------
print(f"\n{CYAN}{'='*60}{RESET}")
print(f"{BOLD}{YELLOW}{'U.S. PERSONAL INCOME TAX CALCULATOR (2009)':^60}{RESET}")
print(f"{CYAN}{'='*60}{RESET}\n")

# ---------------- GET STATUS ---------------
print(f"{BLUE}Filing Status Options:{RESET}")
print(f"{BOLD}{YELLOW} 0{RESET} - Single")
print(f"{BOLD}{YELLOW} 1{RESET} - Married filing jointly")
print(f"{BOLD}{YELLOW} 2{RESET} - Married filing separately")
print(f"{BOLD}{YELLOW} 3{RESET} - Head of household\n")

status = int(input(f"{MAGENTA}Enter filing status (0-3): {RESET}"))

# ---------------- GET INCOME ----------------
income = float(input(f"{MAGENTA}Enter your taxable income: ${RESET}"))

# --------------- CALCULATE ----------------
tax = compute_tax(status, income)

# --------------- RESULT ----------------
print(f"\n{CYAN}{'-'*60}{RESET}")
print(f"{BOLD}{YELLOW}{' TAX SUMMARY ':^60}{RESET}")
print(f"{CYAN}{'-'*60}{RESET}")

print(f"{BLUE} Filing Status: {RESET}{status}")
print(f"{BLUE} Taxable Income: {RESET}${income:,.2f}")
print(f"{BLUE} Total Tax Owed: {RESET}{BOLD}{YELLOW}${tax:,.2f}{RESET}")

print(f"{BOLD}{BLUE}{'-'*60}{RESET}\n")

input("Press Enter to exit...")
