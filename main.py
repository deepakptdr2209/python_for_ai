import library
name = "AI Engineer"

print(f"Hello, {name}!")
print("Python environment is working!")

# # ----------- DATA TYPE IN PYTHON -----------------
# # String
# my_name = 'deepak'
# # Integer
# age = 25
# # Boolean
# is_employed = True
# # Float
# percentage = 85.5
# # NoneType
# discount = None  

# print(f"My name is {my_name}, I am {age} years old, employed: {is_employed}, and my percentage is {percentage}.")


# #  STRING METHODS IN PYTHON

# fist_name = "Deepak"
# last_name = "Patidar"
# full_name = fist_name + " " + last_name
# print(full_name)

# print(len(full_name))  # Length of the full name
# print(full_name.upper())  # Convert to uppercase
# print(full_name.lower())  # Convert to lowercase
# print(full_name.replace("Deepak", "John"))  # Replace substring 

# random_string = "   Hello, World!   "
# print(random_string.strip())  # Remove leading and trailing whitespace


# message = "I am learning Python for AI"
# # Check if a substring exists in the string
# print("Python" in message)
# print("Java" in message)

# # Type conversion (Type casting)

# # problem :
# price = "100" 
# quantity= "25"
# print(price + quantity)  # This will concatenate the strings
# print(price * 2)  # This will repeat the string
# # SOLUTION
# print(int(price) + int(quantity))  # This will add the numbers
# print(float(price) * 2)  # This will multiply the number


# # 6. F-strings
# name = "Deepak"
# age = 26

# print(f"My name is {name} and I am {age}") # you can also use expressions inside f-strings and also perform calculations inside f-strings

# # Taking input from users
# # Important difference from JavaScript: input() returns a string, even when the user enters a number
# user_input = input("Enter your name: ")
# user_age = input("Enter your age: ")
# print(f"Hello, {user_input}!")
# print(f"You are {user_age} years old.")
# print(type(user_age))  # This will show that user_age is of type str not integer, so we need to convert it to integer if we want to perform any mathematical operations on it.
# user_age = int(user_age)  # Convert the string to an integer

