from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

from repositories.customer_repository import CustomerRepository
from repositories.product_repository import ProductRepository
from repositories.order_repository import OrderRepository


class ExcelService:

    def __init__(self):

        self.customer_repository = CustomerRepository()
        self.product_repository = ProductRepository()
        self.order_repository = OrderRepository()

    def format_sheet(self, worksheet):

        header_fill = PatternFill(
            fill_type="solid",
            start_color="4F81BD",
            end_color="4F81BD"
        )

        header_font = Font(
            bold=True,
            color="FFFFFF"
        )

        center = Alignment(
            horizontal="center",
            vertical="center"
        )

        thin = Side(
            border_style="thin",
            color="000000"
        )

        border = Border(
            left=thin,
            right=thin,
            top=thin,
            bottom=thin
        )

        for cell in worksheet[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center
            cell.border = border

        for column in worksheet.columns:

            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:

                cell.alignment = center
                cell.border = border

                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            worksheet.column_dimensions[column_letter].width = max_length + 5

    def export_customers(self):

        workbook = Workbook()

        worksheet = workbook.active
        worksheet.title = "Customers"

        worksheet.append([
            "Customer ID",
            "Name",
            "Phone",
            "Email",
            "Balance"
        ])

        customers = self.customer_repository.get_all_customers()

        for customer in customers:

            worksheet.append([
                customer.customer_id,
                customer.name,
                customer.phone,
                customer.email,
                customer.balance
            ])

        self.format_sheet(worksheet)

        workbook.save("customers.xlsx")

        print("\nCustomers exported successfully.")

    def export_products(self):

        workbook = Workbook()

        worksheet = workbook.active
        worksheet.title = "Products"

        worksheet.append([
            "Product ID",
            "Name",
            "Price",
            "Stock"
        ])

        products = self.product_repository.get_all_products()

        for product in products:

            worksheet.append([
                product.product_id,
                product.name,
                product.price,
                product.stock
            ])

        self.format_sheet(worksheet)

        workbook.save("products.xlsx")

        print("\nProducts exported successfully.")

    def export_orders(self):

        workbook = Workbook()

        worksheet = workbook.active
        worksheet.title = "Orders"

        worksheet.append([
            "Order ID",
            "Customer",
            "Product",
            "Quantity",
            "Total Price"
        ])

        orders = self.order_repository.get_all_orders()

        for order in orders:

            worksheet.append([
                order.order_id,
                order.customer.name,
                order.product.name,
                order.quantity,
                order.total_price
            ])

        self.format_sheet(worksheet)

        workbook.save("orders.xlsx")

        print("\nOrders exported successfully.")
