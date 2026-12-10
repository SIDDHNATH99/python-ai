# Count the total number of products 
# and the total stock across all products.

import requests, json

api = "https://dummyjson.com/products"

response = requests.get(api)

products = response.json()['products']

# print(products)

total_products = 0
total_stock = []

for product in products:
    if product.get('title'):
        total_products += 1
        total_stock.append({'product_name' : product.get('title'), 'stock' : product.get('stock')})

print(total_products)
print(total_stock)