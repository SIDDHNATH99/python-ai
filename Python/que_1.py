import requests

api = "https://dummyjson.com/products"

response = requests.get(api)

# print(response.json())

# Find the product with highest rating & lowest rating

products = response.json()['products']

highest_rating = {"rating" : 0}
lowest_rating = {"rating" : 999}

for product in products:
    # print(json.dumps(product, indent = 4))

    if product['rating'] > highest_rating["rating"]:
        highest_rating["rating"] = product['rating']
        highest_rating["product_name"] = product["title"]

    if product['rating'] < lowest_rating["rating"]:
        lowest_rating["rating"] = product['rating']
        lowest_rating["product_name"] = product["title"]


print(highest_rating)
print(lowest_rating)