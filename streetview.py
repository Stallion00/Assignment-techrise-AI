
# ============================================================
#  MY STREET — Lists, Tuples, Sets & Loops
# ============================================================

# Each building is a TUPLE: (building_name, type, year_built)
# Tuples are used because a building's core info doesn't change (immutable)
# All 8 buildings are stored in a LIST so we can loop through them

import datetime  # we need this to get the current year for age calculation

# Get the current year dynamically (so the code works in any year)
CURRENT_YEAR = datetime.datetime.now().year

# Our street: Aba Road, Port Harcourt
buildings = [
    ("Rumuola Health Centre",    "Hospital",       1985),
    ("Rumuola Primary School",   "School",         1972),
    ("Access Bank Rumuola",      "Bank",           2005),
    ("Chicken Republic Outlet",  "Restaurant",     2011),
    ("Rumuola Police Station",   "Government",     1968),
    ("Sunrise Filling Station",  "Fuel Station",   2003),
    ("Graceland Apartments",     "Residential",    2018),
    ("City Mall Port Harcourt",  "Shopping Mall",  2022),
]


# ==============================================================
# TASK 1: Oldest Building
# ==============================================================

# Strategy: "running champion" pattern
# Assume the first building is the oldest, then loop through the rest.
# If we find one with an earlier (smaller) year → it becomes the new oldest.

oldest = buildings[0]   # start by assuming the first building is the oldest

for building in buildings:
    if building[2] < oldest[2]:    # building[2] is the year_built field
        oldest = building          # found an older one — update our champion

print("=" * 55)
print("STREET REPORT — ABA ROAD, PORT HARCOURT")
print("=" * 55)

print("TASK 1: Oldest Building")
print("-" * 55)
# Calculate how old it is
age = CURRENT_YEAR - oldest[2]
print(f"Name  : {oldest[0]}")
print(f"Type  : {oldest[1]}")
print(f"Built : {oldest[2]}  ({age} years ago)")


# ==============================================================
# TASK 2: All Unique Building Types
# ==============================================================

# A SET automatically removes duplicates — perfect for unique types.
# We loop through every building and add its type (index 1) to the set.

building_types = set()

for building in buildings:
    building_types.add(building[1])   # building[1] is the type field

print("TASK 2: Unique Building Types on This Street")
print("-" * 55)
print(f"{len(building_types)} types found:")
for b_type in building_types:
    print(f"•{b_type}")


# ==============================================================
# TASK 3: Buildings Built After 2000
# ==============================================================

# Use a loop + condition to filter only buildings where year_built > 2000
# Collect matching buildings into a new list

modern_buildings = []   # empty list to store results

for building in buildings:
    if building[2] > 2000:              # condition: year must be after 2000
        modern_buildings.append(building)

print("TASK 3: Buildings Built After 2000")
print("-" * 55)
print(f"{len(modern_buildings)} out of {len(buildings)} buildings are modern:")

for building in modern_buildings:
    age = CURRENT_YEAR - building[2]
    print(f"• {building[0]} ({building[1]}) — built {building[2]}, {age} yrs old")


# ==============================================================
# TASK 4: Average Age of All Buildings
# ==============================================================

# Step 1 — Add up the age of every building
total_age = 0

for building in buildings:
    age = CURRENT_YEAR - building[2]   # calculate this building's age
    total_age += age                   # add it to the running total

# Step 2 — Divide total age by number of buildings to get the average
average_age = total_age / len(buildings)

print("TASK 4: Average Building Age")
print("-" * 55)
print(f"Total age of all buildings : {total_age} years")
print(f"Number of buildings        : {len(buildings)}")
print(f"Average age                : {average_age:.1f} years")
#  :.1f means "show 1 decimal place" — e.g. 32.5 instead of 32.4999999


# ==============================================================
# FULL REPORT: All Buildings on the Street
# ==============================================================

print("FULL STREET DIRECTORY")
print("-" * 55)
print(f"  {'#':<4} {'Building':<32} {'Type':<15} {'Built':<6} {'Age'}")
print(f"  {'-'*4} {'-'*32} {'-'*15} {'-'*6} {'-'*6}")

for index, building in enumerate(buildings, start=1):
    # enumerate() gives us a counter (index) alongside each item
    name  = building[0]
    btype = building[1]
    year  = building[2]
    age   = CURRENT_YEAR - year

    print(f"{index:<4} {name:<32} {btype:<15} {year:<6} {age} yrs")

print("=" * 55)
print("End of Report")
print("=" * 55)