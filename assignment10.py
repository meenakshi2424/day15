class ShoppingCart:
    def __init__(self,product_name,price,quantity):
        self.product_name=product_name
        self.price=price
        self.quantity= quantity

    def total_cost(self):
        return self.quantity * self.price

    def display_bill(self):
        print("\n--------------Shopping Bill--------------")
        print("Product Name:",self.product_name)
        print("Price:",self.price)
        print("Quantity:",self.quantity)
        print("Total cost:",self.total_cost())

product = input("Enter Product Name: ")
price = float(input("Enter Price: "))
quantity = int(input("Enter Quantity: "))

cart = ShoppingCart(product,price,quantity)
cart.display_bill()