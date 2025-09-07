class Product:
    def __init__(self, name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity

class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, product):
        if product.name in self.cart:
            self.cart[product.name].quantity += product.quantity
        else:
            self.cart[product.name] = product
        print("Added " + str(product.quantity) + " " + product.name + "s to cart.")

    def remove_product(self, product_name):
        if product_name in self.cart:
            del self.cart[product_name]
            print("Removed " + product_name + " from cart.")
        else:
            print(product_name + " not found in cart.")

    def calculate_total(self):
        total = sum(p.price * p.quantity for p in self.cart.values())
        return total

cart = ShoppingCart()
p1 = Product("Laptop", 50000, 4)
p2 = Product("Mouse", 1000, 7)

cart.add_product(p1)
cart.add_product(p2)
cart.add_product(Product("Mouse", 1000, 10))

print("Total Price: " + str(cart.calculate_total()))
cart.remove_product("Mouse")
print("Total Price after removal: " + str(cart.calculate_total()))
