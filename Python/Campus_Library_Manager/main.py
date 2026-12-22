from models import Book, Member, Magazine, DVD  

book = Book("Python 101", 1, "A. Rao")
magzine = Magazine("Times of India", 1, 101)
dvd = DVD("Game of thrones", 1, 60)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed

except ValueError as e:
    print("Could not borrow:", e)

# 2. TODO: trigger the borrow-limit error and the not-borrowed error, catching each
try:
    fee = alice.return_item(book, days_late=3)
    print(book.describe())
    print(f"Alice returned the item and late fee is {fee}")
    
except ValueError as e:
    print("could not return", e)

# hit the maximum borrowing limit
try:
    bob.borrow(magzine)
    print(f"bob borrowed {magzine.describe()}")
    # bob.borrow(dvd)     # should print - the requested item is not in the list

    fee = bob.return_item(dvd)
    print(f"bob borrowed {fee}")
        
except ValueError as e:
    print(f"{e}")

# 3. Polymorphism: one loop, no type checks
items = [book, magzine, dvd]  

for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("Total items created:", Book.total_items)