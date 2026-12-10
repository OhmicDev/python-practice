size = int(input())

for row in range(1, size + 1):
    line = ""
    for column in range(1, size + 1):
        line = line + str(row * column) + " "
    print(line.rstrip())
