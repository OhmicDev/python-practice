height = int(input())

for row in range(height):
    peak = height - row
    line = " " * (row * 2)

    for number in range(1, peak + 1):
        line = line + str(number) + " "

    for number in range(peak - 1, 0, -1):
        line = line + str(number) + " "

    print(line.rstrip())
