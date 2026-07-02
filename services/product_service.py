from models.product import Product
from repositories.product_repository import ProductRepository


class ProductService:

    def __init__(self):

        self.repository = ProductRepository()

    def add_product(self):

        print("\n------ Add Product ------")

        try:

            product_id = int(
                input("Product ID : ")
            )

        except ValueError:

            print("Product ID must be numeric.")

            return

        if self.repository.product_exists(
                product_id):

            print("Product ID already exists.")

            return

        name = input(
            "Product Name : "
        ).strip()

        try:

            price = float(
                input("Product Price : ")
            )

        except ValueError:

            print("Price must be numeric.")

            return

        try:

            stock = int(
                input("Product Stock : ")
            )

        except ValueError:

            print("Stock must be numeric.")

            return

        product = Product(

            product_id,

            name,

            price,

            stock

        )

        result = self.repository.add_product(
            product
        )

        if result:

            print("\nProduct added successfully.")

        else:

            print("\nProduct could not be added.")

    def list_products(self):

        products = self.repository.get_all_products()

        if len(products) == 0:

            print("\nNo products found.")

            return

        print("\n------ Product List ------")

        for product in products:

            print(product)

            print("-" * 50)

    def find_product(self):

        try:

            product_id = int(
                input("Product ID : ")
            )

        except ValueError:

            print("Product ID must be numeric.")

            return

        product = self.repository.find_product_by_id(
            product_id
        )

        if product is None:

            print("Product not found.")

            return

        print()

        print(product)

    def update_product(self):

        try:

            product_id = int(
                input("Product ID : ")
            )

        except ValueError:

            print("Product ID must be numeric.")

            return

        product = self.repository.find_product_by_id(
            product_id
        )

        if product is None:

            print("Product not found.")

            return

        print("\nLeave blank to keep old value.\n")

        name = input(
            f"Name ({product.name}) : "
        ).strip()

        price = input(
            f"Price ({product.price}) : "
        ).strip()

        stock = input(
            f"Stock ({product.stock}) : "
        ).strip()

        if name != "":

            product.name = name

        if price != "":

            try:

                product.price = float(price)

            except ValueError:

                print("Invalid price.")

                return

        if stock != "":

            try:

                product.stock = int(stock)

            except ValueError:

                print("Invalid stock.")

                return

        self.repository.update_product(
            product
        )

        print("\nProduct updated successfully.")

    def delete_product(self):

        try:

            product_id = int(
                input("Product ID : ")
            )

        except ValueError:

            print("Product ID must be numeric.")

            return

        result = self.repository.delete_product(
            product_id
        )

        if result:

            print("Product deleted successfully.")

        else:

            print("Product not found.")

    def show_product_count(self):

        count = self.repository.get_product_count()

        print(
            f"\nTotal Product Count : {count}"
        )