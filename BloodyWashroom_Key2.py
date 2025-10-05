# Function to reveal the mirror's message
def reveal_message(cursed_text):
    revealed = ""
    for ch in cursed_text:
        revealed = ch + revealed
    print("Mirror's message revealed:", revealed)

# Function to reply to the mirror
def reply_to_mirror(user_message):
    reversed_reply = ""
    for ch in user_message:
        reversed_reply = ch + reversed_reply
    print("Mirror reflects:", reversed_reply)


cursed_message = "desreveR eb tonnac ysolaelaj ni enod saw tahw"
reveal_message(cursed_message)


player_reply = input("Enter your message to the mirror: ")
reply_to_mirror(player_reply)
