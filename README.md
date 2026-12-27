# Campus Library Manager

## Reflection

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it represents a general library item template that has no single late-fee rate of its own, so it forces every concrete subclass to define its own `late_fee()` rule. If `DVD` forgets to implement `late_fee()`, Python still considers `DVD` an abstract class and raises a `TypeError` as soon as you try to create a `DVD` object.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside `LibraryItem` raises an `AttributeError` because Python applies name mangling to double-underscore attributes (turning it into `_LibraryItem__available`). We use `is_available()` instead to protect the internal state through encapsulation, ensuring availability can only be read or changed through the class's controlled methods (`mark_borrowed()` and `mark_returned()`).

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by the class itself and every instance, so incrementing it in `__init__` keeps a single running count of all library items created. `self.title` is an instance attribute stored separately on each individual object, allowing every book, magazine, and DVD to hold its own title.
