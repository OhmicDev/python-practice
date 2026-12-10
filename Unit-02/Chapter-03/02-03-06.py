first = float(input())
second = float(input())
number = float(input())

low = min(first, second)
high = max(first, second)

if number >= low and number <= high:
    print("between")
else:
    print("not between")
