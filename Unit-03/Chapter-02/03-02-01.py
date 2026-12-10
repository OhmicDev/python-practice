import os

print("Scan your items. Leave the item name blank or enter a price of 0 to finish.")

names = ""
prices = ""
subtotal = 0

while True:
    name = input("Item name: ")

    if name == "":
        break

    price = float(input("Item price: "))

    if price == 0:
        break

    names = names + name + "\n"
    prices = prices + str(price) + "\n"
    subtotal = subtotal + price

taxes = subtotal * 0.13
total = subtotal + taxes

name_list = names.split("\n")
price_list = prices.split("\n")

receipt = os.path.join(os.path.dirname(__file__), 'receipt.txt')
with open(receipt, 'w') as f:
    f.write("--- Welcome to Wendy's ---\n")
    f.write("Wendy's Store # 12345\n")
    f.write("Server: Chicken\n")
    f.write("--------------------------\n")
    f.write(f"{'ITEM':<20}{'PRICE':>6}\n")

    position = 0
    while position < len(name_list) - 1:
        item_name = name_list[position]
        item_price = float(price_list[position])
        f.write(f"{item_name:<20}{item_price:>6.2f}\n")
        position = position + 1

    f.write("--------------------------\n")
    f.write(f"{'Subtotal':<20}{subtotal:>6.2f}\n")
    f.write(f"{'Taxes':<20}{taxes:>6.2f}\n")
    f.write(f"{'Total':<20}{total:>6.2f}\n")
    f.write("Thank you for shopping at\n")
    f.write("Wendy's, enjoy.\n")

print("Your receipt has been printed to receipt.txt")
