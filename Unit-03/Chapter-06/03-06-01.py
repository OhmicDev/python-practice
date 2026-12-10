message = input()
key = int(input())

encrypted = ""

for letter in message:
    if letter == " ":
        encrypted = encrypted + " "
    else:
        position = ord(letter) - ord("A")
        new_position = (position + key) % 26
        encrypted = encrypted + chr(new_position + ord("A"))

print(encrypted)
