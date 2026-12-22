# List the top 5 products with the highest discountPercentage.
import requests

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

discount_list = []

for product in products:
    # print(product.get('discountPercentage'))

    discount_list.append({"product" : product.get('title'), "discount" : product.get('discountPercentage')})

def sort_discount(discount_list):
    return discount_list['discount']

top_five = sorted(discount_list, key=sort_discount)[:5]

print(top_five)