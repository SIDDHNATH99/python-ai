# Find every product whose title or description contains a given keyword. 
# Make the search case-insensitive.

import requests, json

keyword = 'phone'

api = f'https://dummyjson.com/products/search?q={keyword.lower()}'

response = requests.get(api)

# print(response.json())
products = response.json()['products']

for product in products:

    product_name = product.get('title')

    print(product_name)



