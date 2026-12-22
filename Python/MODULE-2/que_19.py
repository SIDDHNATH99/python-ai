# Group products by shippingInformation and count each group.

import requests, json

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

allshippinginfo = {}
final_dict = []

for product in products:
    shipping = product.get('shippingInformation')

    if not allshippinginfo.get(shipping):
        allshippinginfo[shipping] = [product.get('title')]
    else:
        allshippinginfo[shipping].append(product.get('title'))

print(allshippinginfo)

for shipping, products in allshippinginfo.items():
    final_dict.append({"shipping" : shipping, "product_name" : products, "total_items" : len(products)})

print(json.dumps(final_dict, indent=4))