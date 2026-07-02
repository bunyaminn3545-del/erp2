import json
import os

from models.customer import Customer


class CustomerRepository:

    def __init__(self):

        self.file_path = "data/customers.json"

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

    def load_customers(self):

        try:

            with open(
                    self.file_path,
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

                customers = []

                for customer in data:

                    customers.append(
                        Customer.from_dict(customer)
                    )

                return customers

        except json.JSONDecodeError:

            return []

    def save_customers(
            self,
            customers):

        customer_list = []

        for customer in customers:

            customer_list.append(
                customer.to_dict()
            )

        with open(
                self.file_path,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                customer_list,
                file,
                indent=4
            )

    def add_customer(
            self,
            customer):

        customers = self.load_customers()

        for current_customer in customers:

            if current_customer.customer_id == customer.customer_id:

                print("Customer ID already exists.")

                return False

        customers.append(customer)

        self.save_customers(customers)

        return True

    def get_all_customers(self):

        return self.load_customers()

    def find_customer_by_id(
            self,
            customer_id):

        customers = self.load_customers()

        for customer in customers:

            if customer.customer_id == customer_id:

                return customer

        return None

    def update_customer(
            self,
            updated_customer):

        customers = self.load_customers()

        for index in range(len(customers)):

            if customers[index].customer_id == updated_customer.customer_id:

                customers[index] = updated_customer

                self.save_customers(customers)

                return True

        return False

    def delete_customer(
            self,
            customer_id):

        customers = self.load_customers()

        new_customer_list = []

        deleted = False

        for customer in customers:

            if customer.customer_id != customer_id:

                new_customer_list.append(customer)

            else:

                deleted = True

        if deleted:

            self.save_customers(
                new_customer_list
            )

        return deleted

    def customer_exists(
            self,
            customer_id):

        customer = self.find_customer_by_id(
            customer_id
        )

        return customer is not None

    def get_customer_count(self):

        customers = self.load_customers()

        return len(customers)

    def clear_all_customers(self):

        self.save_customers([])