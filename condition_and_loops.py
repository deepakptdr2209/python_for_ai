products = ["Laptop", "Monitor", "Keyboard", "Mouse"]

def add_product(product_name,products=None):
    if products is None:
        products = []
    products.append(product_name)
    return products     




updated_prodcts = add_product('printer', products)
add_product('scanner')
print(updated_prodcts)  # Output: ['Laptop', 'Monitor', 'Keyboard', 'Mouse']