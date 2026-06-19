
# ============================================================
#  MOVIE WATCHLIST — Sets, Lists & Conditions
# ============================================================

# STEP 1: Define each person's movie list (8 movies each)
# We start with LISTS because that's the natural way to write a collection

my_movies = [
    "Inception",
    "Interstellar",
    "The Dark Knight",
    "Parasite",
    "Get Out",
    "Dune",
    "Everything Everywhere All at Once",
    "Oppenheimer",
]

friend1_movies = [
    "Inception",
    "The Dark Knight",
    "Avengers: Endgame",
    "Parasite",
    "Spider-Man: No Way Home",
    "Dune",
    "Black Panther",
    "Joker",
]

friend2_movies = [
    "Inception",
    "Interstellar",
    "Parasite",
    "The Lion King",
    "Joker",
    "Dune",
    "Soul",
    "Get Out",
]

# STEP 2: Convert each list to a SET
# Sets allow us to use special comparison operations (intersection, difference, etc.)
# They also automatically remove duplicates

me      = set(my_movies)
friend1 = set(friend1_movies)
friend2 = set(friend2_movies)


# ==============================================================
# TASK 1: Movies ALL THREE agree on
# ==============================================================

# The & operator finds the INTERSECTION — items that exist in ALL sets
# A & B & C means: "only keep items that appear in every single set"

all_three = me & friend1 & friend2

print("=" * 55)
print("TASK 1: Movies ALL THREE of us want to watch")
print("=" * 55)

# Condition: check if the set is empty before printing
if len(all_three) == 0:
    print("  No movies all three agree on.")
else:
    for movie in all_three:
        print(f"  ✔ {movie}")


# ==============================================================
# TASK 2: Movies ONLY I want
# ==============================================================

# The - operator finds the DIFFERENCE — remove anything the others also have
# me - friend1 - friend2 means:
# "start with my set, remove anything friend1 wants, remove anything friend2 wants"
# What's left = movies only I want

only_me = me - friend1 - friend2

print("TASK 2: Movies ONLY I want to watch")

if len(only_me) == 0:
    print("  All my movies are wanted by at least one friend too.")
else:
    for movie in only_me:
        print(f"  ✔ {movie}")


# ==============================================================
# TASK 3: Movies only TWO people want (and which two)
# ==============================================================

# For each PAIR, we:
# Step A — find what the two share using &  (intersection)
# Step B — subtract the third person using - (difference)
#           so we don't include movies all 3 agree on

# Pair 1: Me + Friend 1 (but NOT Friend 2)
me_and_f1 = (me & friend1) - friend2

# Pair 2: Me + Friend 2 (but NOT Friend 1)
me_and_f2 = (me & friend2) - friend1

# Pair 3: Friend 1 + Friend 2 (but NOT Me)
f1_and_f2 = (friend1 & friend2) - me

print( "=" * 55)
print("TASK 3: Movies only TWO people want")
print("=" * 55)

# We store pairs in a list of tuples so we can loop through them neatly
pairs = [
    ("Me & Friend 1",       me_and_f1),
    ("Me & Friend 2",       me_and_f2),
    ("Friend 1 & Friend 2", f1_and_f2),
]

for pair_name, pair_movies in pairs:
    print(f"\n  {pair_name}:")
    # Condition: check if this pair shares any exclusive movies
    if len(pair_movies) == 0:
        print("    No exclusive shared movies.")
    else:
        for movie in pair_movies:
            print(f"    ✔ {movie}")


# ==============================================================
# TASK 4: Best "Compromise Pick" — ranked by most agreed-upon
# ==============================================================

# Step 1 — Combine ALL movies from everyone into one big set
# The | operator is UNION — it merges sets (still no duplicates)
all_movies = me | friend1 | friend2

# Step 2 — For each movie, count how many people's sets it appears in
# We use a DICTIONARY: { movie_title: count }

tally = {}

for movie in all_movies:
    count = 0   # start count at 0 for each movie

    # Check each person's set with a condition
    if movie in me:
        count += 1
    if movie in friend1:
        count += 1
    if movie in friend2:
        count += 1

    tally[movie] = count   # store the final count

# Step 3 — Sort the dictionary by count, highest first
# tally.items() gives us (movie, count) pairs
# key=lambda x: x[1] means "sort by the count (second item in the pair)"
# reverse=True means highest count comes first

ranked = sorted(tally.items(), key=lambda x: x[1], reverse=True)

print("=" * 55)
print("TASK 4: Best Compromise Picks (most agreed-upon first)")
print("=" * 55)

for movie, count in ranked:
    # Build a label based on the count using conditions
    if count == 3:
        label = "⭐ All 3 agree"
    elif count == 2:
        label = "✔ 2 people agree"
    else:
        label = "  1 person only"

    print(f"  {label}  →  {movie}")

print("=" * 55)
print("Done!")
print("=" * 55)