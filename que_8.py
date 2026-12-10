# Each product has a reviews list. 
# Find the product with the most reviews, 
# then list every review that has a rating of 1 or 2, 
# with the reviewer's name and comment.

import requests, json

api = "https://dummyjson.com/products"

response = requests.get(api)

# calculate average price & average rating for each category
products = response.json()['products']

most_reveiws = {"reviews" : 0}
low_reviews = []

all_reviews = {}

for product in products:

    all_reviews[product.get('title')] = product.get('reviews')

for key, values in all_reviews.items():
    # print("values", values)

    if len(values) > most_reveiws['reviews']:
        most_reveiws['title'] = key
        most_reveiws['reviews'] = len(values)

    for value in values:
        # print("value>>", value)
        if value.get('rating') <= 2:
            low_reviews.append({"review" : value.get('comment'), "reviewer_name" : value.get('reviewerName'), "reviewer_email" : value.get('reviewerEmail')})


print("most_reveiws", most_reveiws)
print("low_reviews", low_reviews)