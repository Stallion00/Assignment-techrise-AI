
# ============================================================
#  BUDGET VS REALITY — Lists, Tuples, Arithmetic & Conditions
# ============================================================

# Each expense is a TUPLE: (item, budgeted_amount, actual_amount)
# Amounts are in Nigerian Naira (₦)
# All 10 expenses are stored in a LIST so we can loop through them

expenses = [
    ("Groceries",          45000,  52300),
    ("Electricity Bill",   18000,  18000),
    ("Data Subscription",   5000,   7500),
    ("Transport",          12000,   9800),
    ("Eating Out",         10000,  17600),
    ("Gym Membership",      8000,   8000),
    ("Clothing",           20000,  34500),
    ("Fuel",               15000,  12400),
    ("Toiletries",          6000,   5200),
    ("Entertainment",       8000,  14200),
]


# ==============================================================
# TASK 1: Total Overspend & Total Underspend
# ==============================================================

# Strategy: loop through every expense, compare budgeted vs actual
# If actual > budgeted → overspend (spent MORE than planned)
# If actual < budgeted → underspend (spent LESS than planned)
# If actual == budgeted → exactly on budget

total_overspend  = 0   # running total of all overspends
total_underspend = 0   # running total of all underspends

for expense in expenses:
    budgeted = expense[1]   # expense[1] is the budgeted_amount
    actual   = expense[2]   # expense[2] is the actual_amount
    diff     = actual - budgeted   # positive = overspent, negative = underspent

    if diff > 0:
        total_overspend += diff    # add the overspend amount
    elif diff < 0:
        total_underspend += abs(diff)  # abs() converts negative to positive
        # e.g. diff = -2000 → abs(-2000) = 2000


# ==============================================================
# TASK 2: Worst Over-Budget Item (by percentage)
# ==============================================================

# Why percentage and not raw amount?
# Example: overspending ₦500 on a ₦1,000 item (50% over) is worse
# than overspending ₦500 on a ₦50,000 item (just 1% over)

# Formula: overspend_percentage = ((actual - budgeted) / budgeted) * 100

worst_item       = None   # will store the tuple of the worst item
worst_percentage = 0      # will store its overspend percentage

for expense in expenses:
    budgeted = expense[1]
    actual   = expense[2]

    # Only look at items where we overspent (actual > budgeted)
    if actual > budgeted:
        percentage = ((actual - budgeted) / budgeted) * 100

        # Is this worse than the current worst? Update if so
        if percentage > worst_percentage:
            worst_percentage = percentage
            worst_item       = expense


# ==============================================================
# TASK 3: Overall Budget Efficiency
# ==============================================================

# Budget efficiency = how close your total spending was to your total budget
# Formula: efficiency = (total_budgeted / total_actual) * 100
# 100% = perfectly on budget
# Below 100% = overspent overall
# Above 100% = underspent overall (you saved money!)

total_budgeted = 0
total_actual   = 0

for expense in expenses:
    total_budgeted += expense[1]
    total_actual   += expense[2]

# Guard against division by zero (good habit even if unlikely here)
if total_budgeted > 0:
    efficiency = (total_budgeted / total_actual) * 100
else:
    efficiency = 0


# ==============================================================
# PRINT THE FULL SPENDING REPORT
# ==============================================================


print("                    MONTHLY SPENDING REPORT")
print("                        (Amounts in ₦)")


# Column headers — formatted with fixed widths for neat alignment
# {:<20} = left-align in 20 characters
# {:>10} = right-align in 10 characters
print(f"{'ITEM':<22} {'BUDGETED':>10} {'ACTUAL':>10} {'DIFF':>10} {'STATUS':<14}")
print(f"  {'-'*22} {'-'*10} {'-'*10} {'-'*10} {'-'*14}")

for expense in expenses:
    item     = expense[0]
    budgeted = expense[1]
    actual   = expense[2]
    diff     = actual - budgeted

    # Determine status label using conditions
    if diff > 0:
        status = f"Over "       # overspent
        diff_display = f"+{diff:,}"    # show + sign for overspend
    elif diff < 0:
        status = f"Under "       # underspent
        diff_display = f"{diff:,}"     # negative sign shows automatically
    else:
        status = "On Budget "    # exactly on budget
        diff_display = "0"

    # {:,} formats numbers with commas e.g. 52300 → 52,300
    print(f"  {item:<22} {budgeted:>10,} {actual:>10,} {diff_display:>10} {status:<14}")


# Summary section
print(f"{'TOTALS':<22} {total_budgeted:>10,} {total_actual:>10,}")
print(f"Total Overspend   : ₦{total_overspend:,}")
print(f"Total Underspend  : ₦{total_underspend:,}")
print(f"Net Position      : ", end="")

# Net position = did you spend more or less overall?
net = total_actual - total_budgeted
if net > 0:
    print(f"₦{net:,} over budget")
elif net < 0:
    print(f"₦{abs(net):,} under budget")
else:
    print("Exactly on budget!")

# Worst over-budget item
print(f"WORST OVER-BUDGET ITEM (by percentage)")

if worst_item:
    over_amount = worst_item[2] - worst_item[1]
    print(f"Item      : {worst_item[0]}")
    print(f"Budgeted  : ₦{worst_item[1]:,}")
    print(f"Actual    : ₦{worst_item[2]:,}")
    print(f"Overspent : ₦{over_amount:,}  ({worst_percentage:.1f}% over budget)")
else:
    print("No items went over budget. Great job!")

# Budget efficiency
print(f"OVERALL BUDGET EFFICIENCY")
print(f"Total Budgeted : ₦{total_budgeted:,}")
print(f"Total Spent    : ₦{total_actual:,}")
print(f"Efficiency     : {efficiency:.1f}%")

# Give a performance rating using conditions
if efficiency >= 100:
    rating = "Excellent — you stayed within budget!"
elif efficiency >= 90:
    rating = "Good — slightly over, but manageable."
elif efficiency >= 75:
    rating = "Fair — noticeable overspend. Review your habits."
else:
    rating = "Poor — significantly over budget. Time to cut back."

print(f"Rating  : {rating}")

print("End of Report")
