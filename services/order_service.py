from models.order import Order
from repositories.order_repository import OrderRepository
from repositories.customer_repository import CustomerRepository
from repositories.product_repository import ProductRepository


class OrderService:

    def __init__(self):

        self.order_repository = OrderRepository()
        self.customer_repository = CustomerRepository()
        self.product_repository = ProductRepository()

    def create_order(self):

        print("\n------ Create Order ------")

        try:

            order_id = int(
                input("Order ID : ")
            )

        except ValueError:

            print("Order ID must be numeric.")
            return

        if self.order_repository.order_exists(order_id):

            print("Order ID already exists.")
            return

        try:

            customer_id = int(
                input("Customer ID : ")
            )

        except ValueError:

            print("Customer ID must be numeric.")
            return

        customer = self.customer_repository.find_customer_by_id(
            customer_id
        )

        if customer is None:

            print("Customer not found.")
            return

        try:

            product_id = int(
                input("Product ID : ")
            )

        except ValueError:

            print("Product ID must be numeric.")
            return

        product = self.product_repository.find_product_by_id(
            product_id
        )

        if product is None:

            print("Product not found.")
            return

        try:

            quantity = int(
                input("Quantity : ")
            )

        except ValueError:

            print("Quantity must be numeric.")
            return

        if quantity <= 0:

            print("Quantity must be greater than zero.")
            return

        if product.stock < quantity:

            print("Insufficient stock.")
            return

        order = Order(

            order_id,

            customer,

            product,

            quantity

        )

        result = self.order_repository.add_order(
            order
        )

        if result:

            self.product_repository.update_stock(
                product.product_id,
                quantity
            )

            print("\nOrder created successfully.")
            print(f"Total Price : {order.total_price} TL")

        else:

            print("Order could not be created.")

    def list_orders(self):

        orders = self.order_repository.get_all_orders()

        if len(orders) == 0:

            print("\nNo orders found.")
            return

        print("\n------ Order List ------")

        for order in orders:

            print(order)

            print("-" * 50)

    def find_order(self):

        try:

            order_id = int(
                input("Order ID : ")
            )

        except ValueError:

            print("Order ID must be numeric.")
            return

        order = self.order_repository.find_order_by_id(
            order_id
        )

        if order is None:

            print("Order not found.")
            return

        print()
        print(order)

    def delete_order(self):

        try:

            order_id = int(
                input("Order ID : ")
            )

        except ValueError:

            print("Order ID must be numeric.")
            return

        result = self.order_repository.delete_order(
            order_id
        )

        if result:

            print("Order deleted successfully.")

        else:

            print("Order not found.")

    def show_order_count(self):

        count = self.order_repository.get_order_count()

        print(
            f"\nTotal Order Count : {count}"
        )