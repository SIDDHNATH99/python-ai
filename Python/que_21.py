# For each product, compare its average review rating 
# (the mean of reviews[].rating) with its overall rating. 
# List products where the two differ by more than 1.

import requests

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

final_list = []

for product in products:

    # print(product.get('title'))

    parent_rating = product.get('rating')
    reviews = product.get('reviews')
    child_rating_total = 0

    for review in reviews:
        # print("review-" , review.get('rating'))
        child_rating_total += review.get('rating')

    child_rating_avg = child_rating_total / len(reviews)
    # print("child_rating_avg", child_rating_avg)
    # print("parent_rating", parent_rating)

    if child_rating_avg - parent_rating > 1:
        print(product.get('title'))
        final_list.append(product.get('title'))

print(final_list)



    