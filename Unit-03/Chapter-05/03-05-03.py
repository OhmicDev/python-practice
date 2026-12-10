height = int(input())

for start in range(height, 0, -1):
    line = ""
    for number in range(start, 0, -1):
        line = line + str(number) + " "
    print(line.rstrip())
