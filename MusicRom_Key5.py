note_to_semitone = {
    "C": 12, 
    "DB": 1,
    "D": 2,
    "EB": 3,
    "E": 4,
    "F": 5,
    "GB": 6,
    "G": 7,
    "AB": 8,
    "A": 9,
    "BB": 10,
    "B": 11
}

# The lyric will be given
lyric = """
Silent footsteps echo through the hall,
A candle flickers, shadows rise and fall.
"""

# They have to clean the lyric by removing punctuation manually and spliting
clean_lyric = ""
for ch in lyric.upper():
    if ch.isalpha() or ch.isspace(): 
        clean_lyric += ch
words = clean_lyric.split()


# They have to write a function to extract the correct notes from a word
def extract_notes(word):
    notes = []
    i = 0
    while i < len(word):
        # here they find for the double char notes first
        if i + 1 < len(word) and word[i:i+2] in note_to_semitone:
            notes.append(word[i:i+2])
            i += 2
        elif word[i] in note_to_semitone:
            notes.append(word[i])
            i += 1
        else:
            i += 1
    return notes

# They have to write another function that totals the values
def word_total(notes):
    if not notes:
        return 0
    values = [note_to_semitone[n] for n in notes]
    total = values[0]
    for i in range(1, len(values)):
        if values[i] > values[i-1]:
            total += values[i]
        elif values[i] < values[i-1]:
            total -= values[i]
        else:
            total += values[i]
    return total

# Now they gotta loop through each word, extract notes, calculate total and store in a list
word_totals = []

for word in words:
    notes = extract_notes(word)
    total = word_total(notes)
    word_totals.append(total)

print(word_totals)
print (notes)
