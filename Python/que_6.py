import requests, json

api = "https://dummyjson.com/products"

response = requests.get(api)

# calculate average price & average rating for each category
products = response.json()['products']
# print(products)

category = {}

for product in products:
    # print(f"{product['category']} - {product['title']}")
    if product['category'] not in category:
        category[product['category']] = [{'price' : product['price'], 'rating' : product['rating']}]
    else:
        category[product['category']].append({'price' : product['price'], 'rating' : product['rating']})

# print("category", category)

final_dict = {}

for key, product in category.items():
    prices = []
    ratings = []

    for values in product:
        prices.append(values['price'])
        ratings.append(values['rating'])

    avg_price = sum(prices) / len(prices)
    avg_rating = sum(ratings) / len(ratings)

    # print("prices", avg_price)
    # print("ratings", avg_rating)

    final_dict[key] = {'rating' : avg_rating, 'price' : avg_price}

print(final_dict)