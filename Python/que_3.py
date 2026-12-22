import requests

api = "https://dummyjson.com/products"

response = requests.get(api)

# find most expensive & cheapest product

products = response.json()['products']
# print(products)

# list all products that are out of stock or low in stock

low_stock_items = []
stock_items = []

for product in products:
    # print(product["availabilityStatus"])

    if product["availabilityStatus"] == "Low Stock":
        low_stock_items.append({"product_name" : product["title"], "total_stock" : product['stock']})

    if product["availabilityStatus"] == "In Stock":
        stock_items.append({"product_name" : product["title"], "total_stock" : product['stock']})

print("low_stock_items", low_stock_items)
print("stock_items" , stock_items)
