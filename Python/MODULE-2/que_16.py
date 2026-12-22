# List products with minimumOrderQuantity greater than 10.

import requests

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

product_qty = []

for product in products:
    quantity = product.get('minimumOrderQuantity')
    if quantity > 10:
        product_qty.append({"name" : product.get('title'), "qty" : quantity})

print(product_qty)