import requests

api = "https://dummyjson.com/products"

response = requests.get(api)

# find most expensive & cheapest product

products = response.json()['products']
# print(products)

expensive = {"price" : 0}
cheapest = {"price" : 10000}

for product in products:
    # print(product['price'])
    if product['price'] > expensive['price']:
        expensive['price'] = product['price']
        expensive['product'] = product['title']

    if product['price'] < cheapest['price']:
        cheapest['price'] = product['price']
        cheapest['product'] = product['title']
    
print(expensive)
print(cheapest)