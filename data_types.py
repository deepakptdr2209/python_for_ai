# Lists – Python's equivalent of JavaScript arrays

products = ["Laptop", "Mouse"]

# Add one element at the end
products.append("Keyboard")

# Insert at a particular position
products.insert(1, "Monitor")

print(products)

products.remove("Mouse")  # Remove an element by value
products.pop(0)  # Remove an element by index (removes the first element)
print(products)

products.extend(["Printer", "Scanner"])  # Add multiple elements at once
print(products)

products.sort()  # Sort the list in ascending order
print(products)

products.reverse()  # Reverse the list
print(products)

products_copy = products.copy()  # Create a shallow copy of the list
print(products_copy)
products.clear()  # Remove all elements from the list


count = products_copy.count("Monitor")  # Count occurrences of an element
print(count)


# List slicing
# Slicing allows you to retrieve a section of a list.

# list[start:stop:step]

letters = ['a', 'b', 'c', 'd', 'e']
print(letters[1:3])
print(letters[:4])  # From the beginning to index 4 (exclusive)
print(letters[2:4])  # From index 2 to index 4 (exclusive)
print(letters[::2])  # Every second element
print(letters[::-1])  # Reverse the list


# TUPLES – Immutable lists in Python

products_tuple = ("Laptop", "Mouse", "Keyboard")

# List
prices = [100, 200, 300]
prices[0] = 150  # Allowed

# Tuple
dimensions = (20, 30, 15)
dimensions[0] = 25  # TypeError


# Important Note: tuple with single element must have a trailing comma, otherwise it will be considered as a regular variable.

single_item = ("Laptop",)

not_a_tuple = ("Laptop")

print(type(single_item))  # tuple
print(type(not_a_tuple))  # str





