import unittest

from models.product import Product
from repositories.product_repository import ProductRepository


class TestProductRepository(unittest.TestCase):

    def setUp(self):

        self.repository = ProductRepository()

        self.repository.clear_all_products()

    def tearDown(self):

        self.repository.clear_all_products()

    def test_add_product(self):

        product = Product(

            1,

            "Laptop",

            35000,

            10

        )

        result = self.repository.add_product(product)

        self.assertTrue(result)

        self.assertEqual(

            self.repository.get_product_count(),

            1

        )

    def test_find_product(self):

        product = Product(

            2,

            "Mouse",

            500,

            20

        )

        self.repository.add_product(product)

        result = self.repository.find_product_by_id(2)

        self.assertIsNotNone(result)

        self.assertEqual(

            result.name,

            "Mouse"

        )

    def test_update_product(self):

        product = Product(

            3,

            "Keyboard",

            1200,

            15

        )

        self.repository.add_product(product)

        product.price = 1500

        result = self.repository.update_product(product)

        self.assertTrue(result)

        updated = self.repository.find_product_by_id(3)

        self.assertEqual(

            updated.price,

            1500

        )

    def test_delete_product(self):

        product = Product(

            4,

            "Monitor",

            6500,

            8

        )

        self.repository.add_product(product)

        result = self.repository.delete_product(4)

        self.assertTrue(result)

        self.assertEqual(

            self.repository.get_product_count(),

            0

        )


if __name__ == "__main__":

    unittest.main()