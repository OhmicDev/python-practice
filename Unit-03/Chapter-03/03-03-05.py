height = int(input())

for row in range(height):
    ones = height - row
    print(" " * row + "10" * (ones - 1) + "1")
