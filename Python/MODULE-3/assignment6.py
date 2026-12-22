from functools import reduce
customers = [
    {'name': 'Diya', 'spent': 12000, 'orders': 8},
    {'name': 'Raj', 'spent': 4500, 'orders': 3},
    {'name': 'Ali', 'spent': 15000, 'orders': 10},
    {'name': 'Isha', 'spent': 8000, 'orders': 5}
]

# Q-1 Create a lambda that accepts one customer dictionary and 
# returns its spent amount divided by orders. Test it
# on Diya. Expected output: 1500.0
answer = map(lambda customers : customers['spent'] / customers['orders'], list(filter(lambda customer : customer['name'] == 'Diya', customers)))
print(*answer)

# Q-2 Return customer records with spending of at least 8000 and at least 5 orders.
# Expected record order / identity: ['Diya', 'Ali', 'Isha']
customer_list = filter(lambda customer : customer['spent'] >= 8000 and customer['orders'] >= 5, customers)
print(*customer_list)

# Q-3 Return a list of dictionaries with name and points. Award one point for every complete 100 spent.
# Expected output: [{'name': 'Diya', 'points': 120}, {'name': 'Raj', 'points': 45}, {'name': 'Ali', 'points': 150}, {'name': 'Isha', 'points': 80}]
points = list(map(lambda customers : {"name" : customers['name'] , "points" : customers['spent'] // 100}, customers))
print(points)

# Q-4 Calculate total spending of all customers.
# Expected output: 39500
total_spending = reduce(lambda start, customers : start + customers['spent'], customers, 0)
print(total_spending)

# Q-5 Select customers spending at least 8000, 
# rank by spending highest first and return their names.
# Expected output: ['Ali', 'Diya', 'Isha']
final_customer = list(map(lambda customers : customers['name'] , sorted(list(filter(lambda customers : customers['spent'] >= 8000, customers)), key=lambda customers : customers.get('spent'), reverse=True)))
print(final_customer)