from models.customer import Customer
from repositories.customer_repository import CustomerRepository


class CustomerService:

    def __init__(self):

        self.repository = CustomerRepository()

    def add_customer(self):

        print("\n------ Add Customer ------")

        try:

            customer_id = int(
                input("Customer ID : ")
            )

        except ValueError:

            print("Customer ID must be numeric.")

            return

        if self.repository.customer_exists(
                customer_id):

            print("Customer ID already exists.")

            return

        name = input(
            "Customer Name : "
        ).strip()

        phone = input(
            "Phone : "
        ).strip()

        email = input(
            "Email : "
        ).strip()

        try:

            balance = float(
                input("Balance : ")
            )

        except ValueError:

            print("Balance must be numeric.")

            return

        customer = Customer(

            customer_id,

            name,

            phone,

            email,

            balance

        )

        result = self.repository.add_customer(
            customer
        )

        if result:

            print("\nCustomer added successfully.")

        else:

            print("\nCustomer could not be added.")

    def list_customers(self):

        customers = self.repository.get_all_customers()

        if len(customers) == 0:

            print("\nNo customers found.")

            return

        print("\n------ Customer List ------")

        for customer in customers:

            print(customer)

            print("-" * 50)

    def find_customer(self):

        try:

            customer_id = int(
                input("Customer ID : ")
            )

        except ValueError:

            print("Customer ID must be numeric.")

            return

        customer = self.repository.find_customer_by_id(
            customer_id
        )

        if customer is None:

            print("Customer not found.")

            return

        print()

        print(customer)

    def update_customer(self):

        try:

            customer_id = int(
                input("Customer ID : ")
            )

        except ValueError:

            print("Customer ID must be numeric.")

            return

        customer = self.repository.find_customer_by_id(
            customer_id
        )

        if customer is None:

            print("Customer not found.")

            return

        print("\nLeave blank to keep old value.\n")

        name = input(
            f"Name ({customer.name}) : "
        ).strip()

        phone = input(
            f"Phone ({customer.phone}) : "
        ).strip()

        email = input(
            f"Email ({customer.email}) : "
        ).strip()

        balance = input(
            f"Balance ({customer.balance}) : "
        ).strip()

        if name != "":

            customer.name = name

        if phone != "":

            customer.phone = phone

        if email != "":

            customer.email = email

        if balance != "":

            try:

                customer.balance = float(balance)

            except ValueError:

                print("Invalid balance.")

                return

        self.repository.update_customer(
            customer
        )

        print("\nCustomer updated successfully.")

    def delete_customer(self):

        try:

            customer_id = int(
                input("Customer ID : ")
            )

        except ValueError:

            print("Customer ID must be numeric.")

            return

        result = self.repository.delete_customer(
            customer_id
        )

        if result:

            print("Customer deleted successfully.")

        else:

            print("Customer not found.")