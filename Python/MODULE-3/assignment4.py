from functools import reduce

orders = [
    {'id': 'O101', 'amount': 450, 'status': 'Delivered'},
    {'id': 'O102', 'amount': 250, 'status': 'Pending'},
    {'id': 'O103', 'amount': 600, 'status': 'Delivered'},
    {'id': 'O104', 'amount': 300, 'status': 'Cancelled'},
]

# Q1 - Return full records of delivered orders
def get_delivered(orders):
    return orders['status'] == 'Delivered'

delivered = list(filter(get_delivered, orders))
print(delivered)

# Q-2 Calculate a 5% service charge on each order amount. Return only the charges
def calculate_charge(orders):
    return orders['amount'] * 0.05

charges = list(map(calculate_charge, orders))
print(charges)

# Q3 - Calculate revenue from delivered orders only. 
def calculate_rev(start, delivered):
    return start + delivered['amount']

total_revenue = reduce(calculate_rev, delivered, 0)
print(total_revenue)

# Q4 - Sort all order records by amount in descending order
def sort_orders(orders):
    return orders['amount']

des_orders = sorted(orders, key=sort_orders, reverse=True)
print(des_orders)

# Q5 - Return IDs of orders that are not cancelled.
def sort_orders2(orders):
    return orders['status'] != 'Cancelled'

orders2 = list(filter(sort_orders2, orders))

def get_ids(orders2):
    return orders2['id']

ids = list(map(get_ids, orders2))
print(ids)