# Find the brand with the highest average rating, 
# counting only brands with 3 or more products.

import requests, json

api = 'https://dummyjson.com/products'
response = requests.get(api)

products = response.json()['products']
brands = {}

def avg_rating_cal(reviews):
    avg_rating = 0

    for rating in reviews:
        avg_rating += rating.get('rating')

    final_rating = avg_rating / len(reviews)
    # print("final_rating", final_rating)
    return final_rating

for product in products:
    # print(product.get('brand'))
    brand_name = product.get('brand')
    title = product.get('title')

    avg_rating = avg_rating_cal(product.get('reviews'))

    if not brands.get(brand_name) and brand_name != None:
        brands[brand_name] = [{"product_name" : title, "rating": avg_rating}]
    elif brand_name != None:
        brands[brand_name].append({"product_name" : title, "rating": avg_rating})

# print("brands", json.dumps(brands, indent=4))

def get_rating(ratings):
    # print(ratings)
    return ratings['avg_rating']

brand_list = []

for brand, value in brands.items():
    brand_avg = 0

    for rating in value:
        brand_avg += rating.get('rating')

    brand_list.append({"brand_name" : brand, "avg_rating" : brand_avg / len(value)})

print("brand_list", sorted(brand_list, key=get_rating, reverse=True))

