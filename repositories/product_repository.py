import json
import os

from models.product import Product


class ProductRepository:

    def __init__(self):

        self.file_path = "data/products.json"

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

    def load_products(self):

        try:

            with open(
                    self.file_path,
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

                products = []

                for product in data:

                    products.append(
                        Product.from_dict(product)
                    )

                return products

        except json.JSONDecodeError:

            return []

    def save_products(
            self,
            products):

        product_list = []

        for product in products:

            product_list.append(
                product.to_dict()
            )

        with open(
                self.file_path,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                product_list,
                file,
                indent=4
            )

    def add_product(
            self,
            product):

        products = self.load_products()

        for current_product in products:

            if current_product.product_id == product.product_id:

                print("Product ID already exists.")

                return False

        products.append(product)

        self.save_products(products)

        return True

    def get_all_products(self):

        return self.load_products()

    def find_product_by_id(
            self,
            product_id):

        products = self.load_products()

        for product in products:

            if product.product_id == product_id:

                return product

        return None

    def update_product(
            self,
            updated_product):

        products = self.load_products()

        for index in range(len(products)):

            if products[index].product_id == updated_product.product_id:

                products[index] = updated_product

                self.save_products(products)

                return True

        return False

    def delete_product(
            self,
            product_id):

        products = self.load_products()

        new_product_list = []

        deleted = False

        for product in products:

            if product.product_id != product_id:

                new_product_list.append(product)

            else:

                deleted = True

        if deleted:

            self.save_products(
                new_product_list
            )

        return deleted

    def update_stock(
            self,
            product_id,
            quantity):

        products = self.load_products()

        for product in products:

            if product.product_id == product_id:

                if product.stock < quantity:

                    return False

                product.stock -= quantity

                self.save_products(products)

                return True

        return False

    def product_exists(
            self,
            product_id):

        return self.find_product_by_id(
            product_id
        ) is not None

    def get_product_count(self):

        products = self.load_products()

        return len(products)

    def clear_all_products(self):

        self.save_products([])