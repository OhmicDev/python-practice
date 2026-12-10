number = int(input())

is_prime = True
divisor = 2

while divisor * divisor <= number:
    if number % divisor == 0:
        is_prime = False
        break
    divisor = divisor + 1

print(is_prime)
