# This data will be given to the participants
dolls = [
    {"type": "Marionete", "corruption_level": 3, "string_count": 5, "evil_whispers": 7},
    {"type": "Wooden", "corruption_level": 0, "string_count": 5, "evil_whispers": 0},
    {"type": "Doll", "corruption_level": 4, "string_count": 1, "evil_whispers": 10},
    {"type": "Stuffed", "corruption_level": 2, "string_count": 3, "evil_whispers": 4},
    {"type": "Hard Plastic", "corruption_level": 6, "string_count": 2, "evil_whispers": 9}
]

# Theyll need to catagrose the dolls (Innocent, Voodoo, Possessed, Awakened) based on the evil score calulation
for doll in dolls:
    evil_score = doll["corruption_level"] * 2 + doll["evil_whispers"] - doll["string_count"]
    doll["evil_score"] = evil_score

    if doll["corruption_level"] == 0:
        doll["category"] = "Innocent"
    elif evil_score > 10:
        doll["category"] = "Awakened"
    elif evil_score > 4:
        doll["category"] = "Possessed"
    else:
        doll["category"] = "Voodoo"

# To find thomas, theyll need to identify the non-awakened doll with the lowest corruption level
non_awakened = []
for doll in dolls:
    if doll["category"] != "Awakened" and doll["corruption_level"] > 0:
        non_awakened.append(doll)

# Since there can be multiple non-awakened dolls with the score > 0, they need to do a loop comparison.
thomas = non_awakened[0]

for doll in non_awakened:
    if doll["corruption_level"] < thomas["corruption_level"]:
        thomas = doll

# They can display however they like. not nessesary to format it. They just need to find who thomas is. As long as they print thomas is the stuffed , they good.
print("=== Doll Analysis ===")
for doll in dolls:
    print(f"{doll['type']} | Score: {doll['evil_score']} | Category: {doll['category']}")

print("\n--- Thomas Found ---")
print(f"Thomas is {thomas['type']} (Corruption Level: {thomas['corruption_level']})")
