for number in range(2, 501):
    is_prime = True
    divisor = 2

    while divisor * divisor <= number:
        if number % divisor == 0:
            is_prime = False
            break
        divisor = divisor + 1

    if is_prime:
        print(number)
