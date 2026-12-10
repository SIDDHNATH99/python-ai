import requests

api = "https://dummyjson.com/products"

req = requests.get(api)

payload = req.json()

print(payload)