# main.py
from models import Book, DVD, LibraryItem, Magazine, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 42)
dvd = DVD("Inception", 3, 148)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling (already borrowed)
print("=== Borrowing ===")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow-limit error and not-borrowed return error
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: borrow limit reached
except ValueError as e:
    print("Could not borrow:", e)

print("Alice's borrowed titles:", alice.borrowed_titles())
print("Bob's borrowed titles:", bob.borrowed_titles())

print("\n=== Returning ===")
try:
    alice.return_item(dvd)  # should fail: not borrowed by Alice
except ValueError as e:
    print("Could not return:", e)

try:
    fee = alice.return_item(book, days_late=2)
    print(f"Alice returned '{book.title}' (2 days late) -> fee: Rs {fee}")
    fee = bob.return_item(magazine)
    print(f"Bob returned '{magazine.title}' (on time) -> fee: Rs {fee}")
except ValueError as e:
    print("Could not return:", e)

# 3. Polymorphism: one loop, no type checks
print("\n=== Polymorphism: Late Fees for 3 Days ===")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("\n=== Class Attribute ===")
print("Total items created (LibraryItem.total_items):", LibraryItem.total_items)
print("Total items created (Book.total_items):", Book.total_items)

# 5. Abstract base class check
print("\n=== Abstract Class Check ===")
try:
    LibraryItem("x", 1)
except TypeError as e:
    print("Cannot instantiate LibraryItem:", e)

# 6. Encapsulation check
print("\n=== Encapsulation Check ===")
try:
    print(book.__available)
except AttributeError as e:
    print("Direct access blocked:", e)
print("Availability via is_available():", book.is_available())
