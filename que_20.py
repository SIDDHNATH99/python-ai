# Group products by returnPolicy. 
# Which category has the most "No return policy" products?

import requests, json

api = 'https://dummyjson.com/products'

response = requests.get(api)

products = response.json()['products']

return_policy_info = {}
final_dict = []

for product in products:
    return_policy = product.get('returnPolicy')

    if not return_policy_info.get(return_policy):
        return_policy_info[return_policy] = [{"title" : product.get('title'), "category": product.get('category')}]
    else:
        return_policy_info[return_policy].append({"title" : product.get('title'), "category": product.get('category')})

# print(return_policy_info)
categories = {}

for key, values in return_policy_info.items():

    if key == 'No return policy':

        for value in values:
            # print("value", value)

            product = value.get('title')
            category = value.get('category')

            # print(product, category)

            if not categories.get(category):
                categories[category] = {"name" : product, "category" : category, "count" : 1}
            else:
                # print("<<", product, category, categories[category].get("count"))
                categories[category] = {"name" : product, "category" : category, "count" : categories[category]["count"] + 1}

print(json.dumps(categories, indent=4))