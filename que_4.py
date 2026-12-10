import requests

api = "https://dummyjson.com/products"

response = requests.get(api)

# list all unique categories, then count how many products in each category

products = response.json()['products']
# print(products)

categories = {}

for product in products:
    # print("product", product)

    if not product["category"] in categories:
        categories[product["category"]] = [product["title"]]
    else:
        categories[product["category"]].append(product["title"])

print(categories)
