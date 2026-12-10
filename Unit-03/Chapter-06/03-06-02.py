message = input()
key1 = int(input())
key2 = int(input())
key3 = int(input())

encrypted = ""
letter_count = 0

for letter in message:
    if letter.isalpha():
        if letter_count % 3 == 0:
            key = key1
        elif letter_count % 3 == 1:
            key = key2
        else:
            key = key3

        if letter.isupper():
            start = ord("A")
        else:
            start = ord("a")

        position = ord(letter) - start
        new_position = (position + key) % 26
        encrypted = encrypted + chr(new_position + start)
        letter_count = letter_count + 1
    else:
        encrypted = encrypted + letter

print(encrypted)
