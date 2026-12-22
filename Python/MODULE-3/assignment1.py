from functools import reduce

# # An online store wants to calculate the bill for items in a customer cart.
# # Use the dataset below for all five questions. Amounts are in INR.

cart = [
    {'name': 'Rice', 'price': 60, 'qty': 3},
    {'name': 'Milk', 'price': 30, 'qty': 2},
    {'name': 'Oil', 'price': 150, 'qty': 1},
    {'name': 'Bread', 'price': 40, 'qty': 2}
]

# Return a list of product names from the cart.

def names(cart):
    return cart['name']

names = list(map(names, cart))

print(names)


# Calculate each item subtotal using price multiplied by qty. Return a list of numbers.

def qty_price(cart):

    return cart['price'] * cart['qty']

numbers = list(map(qty_price, cart))

print(numbers)

# Return the full records of items with quantity greater than 1.
# Expected record order / identity: ['Rice', 'Milk', 'Bread'

def greater_items(cart):
    return cart['qty'] > 1

records = list(filter(greater_items, cart))
print(records)

# Calculate the total cart amount using price multiplied by qty.
# Expected output: 470

def calculate_value(previous, cart):    
    return previous + (cart['qty'] * cart['price'])

final_value = reduce(calculate_value, cart, 0)

print(final_value)


# Sort the full cart records by item subtotal, highest first.
# Expected record order / identity: ['Rice', 'Oil', 'Bread', 'Milk']
# Return the original complete dictionary record(s).

def calculate_sub(cart):
    return cart['price'] * cart['qty']

subtotal = sorted(cart, key=calculate_sub, reverse=True)

print("subtotal", subtotal)
