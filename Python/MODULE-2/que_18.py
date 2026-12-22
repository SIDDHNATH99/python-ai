# Group products by warrantyInformation, 
# for example "1 year warranty" or "No warranty".

import requests

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

warrantyInformationlist = {}

for product in products:
    warrantyInformation = product.get('warrantyInformation')

    if not warrantyInformationlist.get(warrantyInformation):
        warrantyInformationlist[warrantyInformation] = [product.get('title')]
    else:
        warrantyInformationlist[warrantyInformation].append(product.get('title'))

print("warrantyInformationlist", warrantyInformationlist)