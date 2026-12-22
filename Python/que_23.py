# List all reviews posted in a given month, using reviews[].date.

import requests, json

api = "https://dummyjson.com/products"

response = requests.get(api)

products = response.json()['products']

review_list = {}

for product in products:
    # print(product.get('title'))
    reviews = product.get('reviews')
    # print(len(reviews))
    for review in reviews:
        # print(review.get('date'))
        if not review_list.get(review.get('date')):
            review_list[review.get('date')] = [{"rating" : review.get('rating'), "comment" : review.get('comment'), "name" : review.get('reviewerName'), "email" : review.get('reviewerEmail')}]
        else:
            review_list[review.get('date')].append({"rating" : review.get('rating'), "comment" : review.get('comment'), "name" : review.get('reviewerName'), "email" : review.get('reviewerEmail')})

print(json.dumps(review_list, indent=4))