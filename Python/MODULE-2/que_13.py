# List all products whose price is between 50 and 200.

import requests, json

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']
products_list = []

for product in products:
    # print(product.get('price'))
    price = int(product.get('price'))

    if 50 <= price <= 200:
        products_list.append({'product_name' : product.get('title'), 'price' : product.get('price')})
    # else:
    #     print(f"product {product.get('title')} price is {product.get('price')}")

print(products_list)