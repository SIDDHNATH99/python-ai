import requests, json, os
from groq import Groq

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

api = 'https://dummyjson.com/recipes?limit=0'

response = requests.get(api)

all_recipes = response.json()['recipes']

# print(all_recipes)

userinput = input('what do you want to cook? ')
# userinput = 'Pasta'

search_result = requests.get(f"https://dummyjson.com/recipes/search?q={userinput}").json()['recipes']

# print("search_result", search_result)

if len(search_result) != 0:

    for data in search_result:
        print("Choose recipe from below: ")
        print(f"""
            recipe_id - {data['id']}, recipe_name - {data['name']}, recipe_level - {data['difficulty']}, recipe_cuisine - {data['cuisine']}
        """)

    one_recipe = input("Enter name or id of the recipe of your choice from above list: ")

    get_recipe = requests.get(f"https://dummyjson.com/recipes/search?q={one_recipe}").json()['recipes']

    print("get_recipe", get_recipe[0])

    if len(get_recipe) > 0:

        # AI part
        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "you're chef at the highest level and can make all the recipe's which are delicious in taste and also looks clean. Now your job is to create beginner-friendly guide of any recipe. (note - the guide should have only 3 steps - Preparation, Cooking, Garnishing not more than that)"
                },
                {
                    "role": "user",
                    "content": f"""
                            Please read information about recipe from this list - {get_recipe[0]}"
                            use ingredients from the provided list
                            follow the provided instructions
                            give a detailed step by step plan for beginner to cook this particular recipe
                    """
                }
            ],
            temperature=1,
            max_completion_tokens=2048,
            top_p=1,
            reasoning_effort="medium",
            stream=True,
            stop=None
        )

        for chunk in completion:
            print(chunk.choices[0].delta.content or "", end="")

    else:
        print("Please choose different recipe")

else:
    print("No results") 