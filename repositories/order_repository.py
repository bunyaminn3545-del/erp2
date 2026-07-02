import json
import os

from models.order import Order
from repositories.customer_repository import CustomerRepository
from repositories.product_repository import ProductRepository


class OrderRepository:

    def __init__(self):

        self.file_path = "data/orders.json"

        self.customer_repository = CustomerRepository()

        self.product_repository = ProductRepository()

        self.create_file_if_not_exists()

    def create_file_if_not_exists(self):

        if not os.path.exists(self.file_path):

            with open(
                    self.file_path,
                    "w",
                    encoding="utf-8"
            ) as file:

                json.dump(
                    [],
                    file,
                    indent=4
                )

    def load_orders(self):

        try:

            with open(
                    self.file_path,
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

            orders = []

            for item in data:

                customer = self.customer_repository.find_customer_by_id(
                    item["customer_id"]
                )

                product = self.product_repository.find_product_by_id(
                    item["product_id"]
                )

                if customer is not None and product is not None:

                    order = Order.from_dict(
                        item,
                        customer,
                        product
                    )

                    orders.append(order)

            return orders

        except json.JSONDecodeError:

            return []

    def save_orders(
            self,
            orders):

        order_list = []

        for order in orders:

            order_list.append(
                order.to_dict()
            )

        with open(
                self.file_path,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                order_list,
                file,
                indent=4
            )

    def add_order(
            self,
            order):

        orders = self.load_orders()

        for current_order in orders:

            if current_order.order_id == order.order_id:

                print("Order ID already exists.")

                return False

        orders.append(order)

        self.save_orders(orders)

        return True

    def get_all_orders(self):

        return self.load_orders()

    def find_order_by_id(
            self,
            order_id):

        orders = self.load_orders()

        for order in orders:

            if order.order_id == order_id:

                return order

        return None

    def delete_order(
            self,
            order_id):

        orders = self.load_orders()

        new_order_list = []

        deleted = False

        for order in orders:

            if order.order_id != order_id:

                new_order_list.append(order)

            else:

                deleted = True

        if deleted:

            self.save_orders(
                new_order_list
            )

        return deleted

    def order_exists(
            self,
            order_id):

        return self.find_order_by_id(
            order_id
        ) is not None

    def get_order_count(self):

        orders = self.load_orders()

        return len(orders)

    def clear_all_orders(self):

        self.save_orders([])