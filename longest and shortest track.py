
# ============================================================
#  FAVOURITE SONGS — Tuples, Lists, Sets, Loops & Conditions
# ============================================================

# Each song is stored as a TUPLE: (title, artist, duration_seconds, genre)
# Tuples are used here because song data doesn't need to change (immutable).

songs = [
    ("Blinding Lights",       "The Weeknd",       200, "Pop"),
    ("God's Plan",            "Drake",             198, "Hip-Hop"),
    ("HUMBLE.",               "Kendrick Lamar",    177, "Hip-Hop"),
    ("Shape of You",          "Ed Sheeran",        234, "Pop"),
    ("Bohemian Rhapsody",     "Queen",             354, "Rock"),
    ("Hotel California",      "Eagles",            391, "Rock"),
    ("Lose Yourself",         "Eminem",            326, "Hip-Hop"),
    ("Afro Nation",           "Burna Boy",         214, "Afrobeats"),
    ("Essence",               "Wizkid",            244, "Afrobeats"),
    ("One Dance",             "Drake",             174, "Afrobeats"),
]

 #TASK 1: Total Duration in hh:mm:ss#

# Step 1 — Add up all the duration_seconds values (index 2 in each tuple)
total_seconds = 0
for song in songs:
    total_seconds += song[2]   # song[2] is the duration_seconds field

# Step 2 — Convert total seconds into hours, minutes, and remaining seconds
hours   = total_seconds // 3600          # how many complete hours
minutes = (total_seconds % 3600) // 60  # remaining minutes after removing hours
seconds = total_seconds % 60            # remaining seconds after removing minutes

# Step 3 — Format nicely as hh:mm:ss using zero-padding (e.g. 02:05:09)
total_duration = f"{hours:02}:{minutes:02}:{seconds:02}"

print("TASK 1: Total Duration")
print(f"  Total seconds : {total_seconds}")
print(f"  Formatted     : {total_duration}")


# TASK 2: All Unique Genres (using a SET)


# A SET automatically removes duplicates — perfect for finding unique genres.
# We loop through all songs and collect the genre (index 3) into the set.

genres = set()
for song in songs:
    genres.add(song[3])   # song[3] is the genre field

print("TASK 2: Unique Genres")
print(f"  Genres found  : {genres}")

# TASK 3: Longest and Shortest Track

# Start by assuming the first song is both the longest and shortest.
# Then loop through the rest and update when we find a longer or shorter one.

longest  = songs[0]   # assume first song is longest
shortest = songs[0]   # assume first song is shortest

for song in songs:
    if song[2] > longest[2]:    # found a longer song?
        longest = song
    if song[2] < shortest[2]:   # found a shorter song?
        shortest = song

print("TASK 3: Longest & Shortest Track")
print(f"  Longest  : {longest[0]} by {longest[1]} ({longest[2]}s)")
print(f"  Shortest : {shortest[0]} by {shortest[1]} ({shortest[2]}s)")

# TASK 4: Songs Over 3 Minutes (180 seconds)

# 3 minutes = 3 × 60 = 180 seconds
# We use a condition inside the loop to filter qualifying songs.

print("TASK 4: Songs Over 3 Minutes")

over_3_minutes = []   # empty list to collect matching songs

for song in songs:
    if song[2] > 180:           # condition: duration > 180 seconds
        over_3_minutes.append(song)

# Print each qualifying song with its duration converted to mm:ss
for song in over_3_minutes:
    mins = song[2] // 60
    secs = song[2] % 60
    print(f"  {song[0]} — {song[1]} ({mins}:{secs:02})")

print(f"  Total: {len(over_3_minutes)} songs")


# TASK 5: How Many Songs Each Artist Appears In

# We use a DICTIONARY to count songs per artist.
# Keys = artist names, Values = count of their songs.

artist_count = {}   # start with an empty dictionary

for song in songs:
    artist = song[1]   # song[1] is the artist field

    if artist in artist_count:
        artist_count[artist] += 1    # artist already seen — increment count
    else:
        artist_count[artist] = 1     # first time seeing this artist — start at 1

print("TASK 5: Songs Per Artist")

for artist, count in artist_count.items():
    # Use correct grammar: "song" vs "songs"
    label = "song" if count == 1 else "songs"
    print(f"  {artist:<20} → {count} {label}")

print("Done!")