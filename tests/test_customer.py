import unittest

from models.customer import Customer
from repositories.customer_repository import CustomerRepository


class TestCustomerRepository(unittest.TestCase):

    def setUp(self):

        self.repository = CustomerRepository()

        self.repository.clear_all_customers()

    def tearDown(self):

        self.repository.clear_all_customers()

    def test_add_customer(self):

        customer = Customer(
            1,
            "Ali",
            "05551112233",
            "ali@gmail.com",
            500
        )

        result = self.repository.add_customer(customer)

        self.assertTrue(result)

        self.assertEqual(
            self.repository.get_customer_count(),
            1
        )

    def test_find_customer(self):

        customer = Customer(
            2,
            "Ahmet",
            "05552223344",
            "ahmet@gmail.com",
            800
        )

        self.repository.add_customer(customer)

        result = self.repository.find_customer_by_id(2)

        self.assertIsNotNone(result)

        self.assertEqual(
            result.name,
            "Ahmet"
        )

    def test_update_customer(self):

        customer = Customer(
            3,
            "Mehmet",
            "05000000000",
            "mehmet@gmail.com",
            100
        )

        self.repository.add_customer(customer)

        customer.balance = 900

        result = self.repository.update_customer(customer)

        self.assertTrue(result)

        updated = self.repository.find_customer_by_id(3)

        self.assertEqual(
            updated.balance,
            900
        )

    def test_delete_customer(self):

        customer = Customer(
            4,
            "Veli",
            "05554445555",
            "veli@gmail.com",
            700
        )

        self.repository.add_customer(customer)

        result = self.repository.delete_customer(4)

        self.assertTrue(result)

        self.assertEqual(
            self.repository.get_customer_count(),
            0
        )


if __name__ == "__main__":

    unittest.main()