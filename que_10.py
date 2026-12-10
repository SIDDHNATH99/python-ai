# Save the results of any question to a CSV file

# Take User input and add search to https://dummyjson.com/products/search?q=phone.

import requests, json, pandas as pd

condition = True
final_response = {'question' : [], 'answer' : []}

while condition == True:
    
    userinput = input("Enter word to find: ")

    if userinput.lower() != 'break':

        api = f"https://dummyjson.com/products/search?q={userinput}"
        response = requests.get(api)

        final_response['question'].append(userinput.lower())
        final_response['answer'].append(response.json())

        # print(json.dumps(response.json(), indent=4))
    else:
        condition = False
        print("Ok bye!")

        final_response['question'].append(userinput.lower())
        final_response['answer'].append("Ok Bye")

# print(json.dumps(final_response))

df = pd.DataFrame(final_response)

df.to_csv('response.csv', index=False)