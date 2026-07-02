from models.customer import Customer
from models.product import Product


class Order:

    def __init__(
            self,
            order_id,
            customer,
            product,
            quantity):

        self.order_id = order_id
        self.customer = customer
        self.product = product
        self.quantity = quantity

        self.total_price = (
            self.product.price *
            self.quantity
        )

    def calculate_total(self):

        self.total_price = (
            self.product.price *
            self.quantity
        )

        return self.total_price

    def to_dict(self):

        return {

            "order_id": self.order_id,

            "customer_id": self.customer.customer_id,

            "product_id": self.product.product_id,

            "quantity": self.quantity,

            "total_price": self.total_price

        }

    @staticmethod
    def from_dict(
            data,
            customer,
            product):

        return Order(

            data["order_id"],

            customer,

            product,

            data["quantity"]

        )

    def __str__(self):

        return (

            f"Order ID : {self.order_id}\n"

            f"Customer : {self.customer.name}\n"

            f"Product  : {self.product.name}\n"

            f"Price    : {self.product.price} TL\n"

            f"Quantity : {self.quantity}\n"

            f"Total    : {self.total_price} TL"

        )