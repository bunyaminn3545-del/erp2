from services.auth_service import AuthService
from services.customer_service import CustomerService
from services.product_service import ProductService
from services.order_service import OrderService
from services.excel_service import ExcelService


def show_menu():

    print("\n========================================")
    print("        ERP MANAGEMENT SYSTEM")
    print("========================================")
    print("1  - Add Customer")
    print("2  - List Customers")
    print("3  - Find Customer")
    print("4  - Update Customer")
    print("5  - Delete Customer")
    print("6  - Add Product")
    print("7  - List Products")
    print("8  - Find Product")
    print("9  - Update Product")
    print("10 - Delete Product")
    print("11 - Create Order")
    print("12 - List Orders")
    print("13 - Find Order")
    print("14 - Delete Order")
    print("15 - Export Customers to Excel")
    print("16 - Export Products to Excel")
    print("17 - Export Orders to Excel")
    print("18 - Register User")
    print("19 - Change Password")
    print("20 - List Users")
    print("0  - Exit")
    print("========================================")


def main():

    auth_service = AuthService()

    if not auth_service.login():
        return

    customer_service = CustomerService()
    product_service = ProductService()
    order_service = OrderService()
    excel_service = ExcelService()

    while True:

        show_menu()

        choice = input("\nSelect : ").strip()

        if choice == "1":

            customer_service.add_customer()

        elif choice == "2":

            customer_service.list_customers()

        elif choice == "3":

            customer_service.find_customer()

        elif choice == "4":

            customer_service.update_customer()

        elif choice == "5":

            customer_service.delete_customer()

        elif choice == "6":

            product_service.add_product()

        elif choice == "7":

            product_service.list_products()

        elif choice == "8":

            product_service.find_product()

        elif choice == "9":

            product_service.update_product()

        elif choice == "10":

            product_service.delete_product()

        elif choice == "11":

            order_service.create_order()

        elif choice == "12":

            order_service.list_orders()

        elif choice == "13":

            order_service.find_order()

        elif choice == "14":

            order_service.delete_order()

        elif choice == "15":

            excel_service.export_customers()

        elif choice == "16":

            excel_service.export_products()

        elif choice == "17":

            excel_service.export_orders()

        elif choice == "18":

            auth_service.register()

        elif choice == "19":

            auth_service.change_password()

        elif choice == "20":

            auth_service.list_users()

        elif choice == "0":

            print("\nProgram terminated successfully.")

            break

        else:

            print("\nInvalid selection. Please try again.")


if __name__ == "__main__":

    main()