import math

number1 = int(input())
number2 = int(input())
number3 = int(input())
number4 = int(input())
number5 = int(input())

smallest = min(number1, number2, number3, number4, number5)
largest = max(number1, number2, number3, number4, number5)
average = (number1 + number2 + number3 + number4 + number5) / 5

print(smallest)
print(largest)
print(average)
print(smallest ** 3)
print(math.sqrt(abs(largest)))
