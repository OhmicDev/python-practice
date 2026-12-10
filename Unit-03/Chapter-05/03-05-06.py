height = int(input())
width = int(input())

for row in range(height):
    if row == 0 or row == height - 1:
        print("*" * width)
    else:
        print("*" + " " * (width - 2) + "*")
