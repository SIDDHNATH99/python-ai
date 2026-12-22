# List all unique tags and count how many products carry each tag. 
# Show the top 10 most common.

import requests

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

unique_tags = {}

for product in products:
    tags = product.get('tags')

    if tags:
        for item in tags:
            # print("unique_tags: ", unique_tags)

            if not unique_tags.get(item):
                unique_tags[item] = [product.get('title')]
            else:
                unique_tags[item].append(product.get('title'))
                
# print("unique_tags", unique_tags)

final_dict = []

for key, tags in unique_tags.items():
    # print(key, tags, len(tags))
    final_dict.append({"title" : key, "tags" : tags, "count" : len(tags)})    

def sort_list(products):
    return products['count']

# used to sort list in reverse order on the basis of count
print(sorted(final_dict, key=sort_list, reverse=True)[:10])