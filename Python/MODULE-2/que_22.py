# Find every review written by the same reviewerName across different products. 
# Who reviewed the most products?

import requests, json

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

reviewer_list = {}

for product in products:
    reviews = product['reviews']

    for reviewerName in reviews:
        # print("reviewerName", reviewerName.get('reviewerName'))
        name = reviewerName.get('reviewerName')
        # print(name)
        if not reviewer_list.get(name):
            reviewer_list[name] = 1
        else:
            reviewer_list[name] = reviewer_list[name] + 1

print("reviewer_list", json.dumps(reviewer_list, indent=4))