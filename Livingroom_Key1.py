# Livingroom_Key1

# Given and all players are supposed to include this in their code
picture =	[ [' ', ' ', ' ', ' ', ' '],
          [' ', chr(72) , ' ' , chr(72) , ' '],
          [' ', ' ', ' ', ' ', ' ']
        ]

# To create a 5x3 format as per the provided sample empty output
for row in picture:
    print("----" * len(row) + "-")
    print("|",end="")
    
    for treasure in row:
        print(" {} |".format(treasure),end="")
    print()

print("----" * len(picture[0]) + "-")