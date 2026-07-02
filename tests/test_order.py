import unittest

from models.customer import Customer
from models.product import Product
from models.order import Order

from repositories.customer_repository import CustomerRepository
from repositories.product_repository import ProductRepository
from repositories.order_repository import OrderRepository


class TestOrderRepository(unittest.TestCase):

    def setUp(self):

        self.customer_repository = CustomerRepository()

        self.product_repository = ProductRepository()

        self.order_repository = OrderRepository()

        self.customer_repository.clear_all_customers()

        self.product_repository.clear_all_products()

        self.order_repository.clear_all_orders()

    def tearDown(self):

        self.customer_repository.clear_all_customers()

        self.product_repository.clear_all_products()

        self.order_repository.clear_all_orders()

    def test_create_order(self):

        customer = Customer(

            1,

            "Ali",

            "05551112233",

            "ali@gmail.com",

            1000

        )

        product = Product(

            1,

            "Laptop",

            30000,

            10

        )

        self.customer_repository.add_customer(customer)

        self.product_repository.add_product(product)

        order = Order(

            1,

            customer,

            product,

            2

        )

        result = self.order_repository.add_order(order)

        self.assertTrue(result)

        self.assertEqual(

            self.order_repository.get_order_count(),

            1

        )

    def test_find_order(self):

        customer = Customer(

            2,

            "Veli",

            "05550000000",

            "veli@gmail.com",

            500

        )

        product = Product(

            2,

            "Mouse",

            500,

            20

        )

        self.customer_repository.add_customer(customer)

        self.product_repository.add_product(product)

        order = Order(

            2,

            customer,

            product,

            3

        )

        self.order_repository.add_order(order)

        result = self.order_repository.find_order_by_id(2)

        self.assertIsNotNone(result)

        self.assertEqual(

            result.quantity,

            3

        )

    def test_delete_order(self):

        customer = Customer(

            3,

            "Ahmet",

            "05000000000",

            "ahmet@gmail.com",

            200

        )

        product = Product(

            3,

            "Keyboard",

            1500,

            10

        )

        self.customer_repository.add_customer(customer)

        self.product_repository.add_product(product)

        order = Order(

            3,

            customer,

            product,

            1

        )

        self.order_repository.add_order(order)

        result = self.order_repository.delete_order(3)

        self.assertTrue(result)

        self.assertEqual(

            self.order_repository.get_order_count(),

            0

        )

    def test_order_total_price(self):

        customer = Customer(

            4,

            "Mehmet",

            "05556667788",

            "mehmet@gmail.com",

            1000

        )

        product = Product(

            4,

            "Monitor",

            6000,

            5

        )

        order = Order(

            4,

            customer,

            product,

            2

        )

        self.assertEqual(

            order.total_price,

            12000

        )


if __name__ == "__main__":

    unittest.main()