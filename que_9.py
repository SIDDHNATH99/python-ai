# Take User input and add search to https://dummyjson.com/products/search?q=phone.

import requests, json

condition = True

while condition == True:
    
    userinput = input("Enter word to find: ")

    if userinput.lower() != 'break':
        api = f"https://dummyjson.com/products/search?q={userinput}"
        response = requests.get(api)
        
        print(json.dumps(response.json(), indent=4))

    else:
        condition = False
        print("Ok bye!")


