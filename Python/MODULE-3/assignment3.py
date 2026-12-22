from functools import reduce

products = [
    {'name': 'Cement', 'stock': 8, 'price': 350},
    {'name': 'Paint', 'stock': 20, 'price': 500},
    {'name': 'Tiles', 'stock': 0, 'price': 60},
    {'name': 'Pipe', 'stock': 12, 'price': 100}
]

# Q1 - Return full records for products with stock below 10, including zero stock.

def calculate_low_records(products):
    return products['stock'] < 10

low_records = list(filter(calculate_low_records, products))
print(low_records)

# Q2 - Create a list of dictionaries containing only name and value, where value is stock multiplied by price

def create_dict(products):
    return {"name" : products['name'], "value": products['stock'] * 2}

new_dict = list(map(create_dict, products))
print(new_dict)

# Q3 - Calculate the combined value of all inventory.
def count_total_value(start, products):
    return start + products['stock'] * products['price']

final_value = reduce(count_total_value, products, 0)
print(final_value)

# Q4 - Sort product records by stock quantity, highest first.
def sort_quantity(products):
    return products['stock']

quantities = sorted(products, key=sort_quantity, reverse=True)
print(quantities)

# Q5 - Return the names of products that are available (stock greater than zero).
def valid_products(products):
    return products['stock'] > 0

valid_names = list(filter(valid_products , products))

def get_names(valid_names):
    return valid_names['name']

names = list(map(get_names, valid_names))
print(names)