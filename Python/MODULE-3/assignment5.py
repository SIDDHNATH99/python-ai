drivers = [
    {'name': 'Amit', 'km': 3, 'rating': 4.8, 'available': True},
    {'name': 'Sara', 'km': 1, 'rating': 4.5, 'available': False},
    {'name': 'Neha', 'km': 2, 'rating': 4.7, 'available': True},
    {'name': 'Vijay', 'km': 6, 'rating': 4.9, 'available': True},
]

# Q1 - Return full records of available drivers within 5 km
def get_records(drivers):
    return drivers['km'] <= 5 and drivers['available']

nearby_drivers = list(filter(get_records, drivers))
print(nearby_drivers)

# Q2 - Sort all driver records by distance, nearest first
def sort_drivers(drivers):
    return drivers['km']

all_drivers = sorted(drivers, key=sort_drivers)
print(all_drivers)

# Q3 - Find the full driver record with the highest rating using a lambda key
driver_record = max(drivers, key=lambda drivers: drivers['rating'])
print(driver_record)

# Q4 - Find the nearest available driver using a lambda key. Return the full record
nearby = min(list(filter(lambda drivers : drivers['available'] != False, drivers)), key=lambda driver : driver.get('km'))
print(nearby)

# Q5 - Select available drivers within 5 km, 
# sort by distance ascending and return their names
data = list(map(lambda drivers : drivers['name'], list(sorted(nearby_drivers, key=lambda drivers : drivers.get('km'), reverse=False))))
print(data)
