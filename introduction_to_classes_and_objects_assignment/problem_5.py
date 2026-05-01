class Product:
    def __init__(self, name, price, stock=None):
        self.name = name
        # The PDF example passes two values, so treat the second one as stock when needed.
        if stock is None:
            self.price = 0
            self.stock = price
        else:
            self.price = price
            self.stock = stock

    def add_stock(self, quantity):
        self.stock += quantity

    def sell(self, quantity):
        if quantity > self.stock:
            raise ValueError("Not enough stock available")
        self.stock -= quantity
