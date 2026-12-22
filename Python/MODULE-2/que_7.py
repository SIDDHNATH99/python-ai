# Group products by brand, putting any product without a brand under "Unknown"

import requests, json

api = "https://dummyjson.com/products"

response = requests.get(api)

# calculate average price & average rating for each category
products = response.json()['products']

brands = {}

for product in products:
    # print(json.dumps(product, indent=4))
        
    brand = 'unknown' if not product.get('brand') else product.get('brand')

    # print("brand-name-for-this-loop", brand)

    if not brands.get(brand):
        brands[brand] = [product['title']]
    else:
        brands[brand].append(product['title'])


print(json.dumps(brands, indent=2))