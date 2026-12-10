again = "yes"

while again == "yes":
    first = int(input("Enter the first number: "))
    second = int(input("Enter the second number: "))

    print(f"{first} + {second} = {first + second}")

    again = input("Would you like to run the program again? (yes/no) ")

print("Goodbye!")
