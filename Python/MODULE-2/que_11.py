# Print the title and price of every product, 
# sorted by price from low to high.

import requests, json

api = "https://dummyjson.com/products"

response = requests.get(api)

products = response.json()['products']
# print(type(products))
price_list = []

for product in products:
    # print(f"{product.get('title')} and {product.get('price')}")

    price_list.append({"price" : product.get('price'), "title" : product.get('title')})

# print(price_list)

def get_price(product):
    return product['price']

newlist = sorted(price_list, key=get_price)

print(newlist)