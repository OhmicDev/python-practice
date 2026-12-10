letter = input()

code = ord(letter)
before = chr(code - 1)
after = chr(code + 1)

print(f"{letter}'s code point is {code}")
print(f"before {letter} is {before}, code point {code - 1}")
print(f"after {letter} is {after}, code point {code + 1}")
