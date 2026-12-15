class Product:

    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity


laptop = Product('Laptop', 100000, 4) 
print(laptop.name)  # Output: Laptop
print(laptop.price)  # Output: 100000
print(laptop.quantity)  # Output: 4   