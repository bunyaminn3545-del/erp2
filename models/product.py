class Product:

    def __init__(
            self,
            product_id,
            name,
            price,
            stock):

        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def to_dict(self):

        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "stock": self.stock
        }

    @staticmethod
    def from_dict(data):

        return Product(
            data["product_id"],
            data["name"],
            data["price"],
            data["stock"]
        )

    def __str__(self):

        return (
            f"ID: {self.product_id} | "
            f"Name: {self.name} | "
            f"Price: {self.price} TL | "
            f"Stock: {self.stock}"
        )