import requests

api = "https://dummyjson.com/products"

response = requests.get(api)

# Group product names by rating range 

products = response.json()['products']
# print(products)

top_rating = []
high_rating = []
medium_rating = []
low_rating = []

for product in products:
    # print(product)

    if 5.0 >= product["rating"] > 4.5:
        top_rating.append(product["title"])
    elif 4.5 >= product["rating"] > 4.0:
        high_rating.append(product["title"])
    elif 4.0 >= product["rating"] > 3.5:
        medium_rating.append(product["title"])
    else:
        low_rating.append(product["title"])

print("rating-1" , top_rating)
print("rating-2" , high_rating)
print("rating-3" , medium_rating)
print("rating-4" , low_rating)