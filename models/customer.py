

class Customer:

    def __init__(self, customer_id, name, phone, email, balance):

        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email
        self.balance = balance

    def to_dict(self):

        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "balance": self.balance
        }

    @staticmethod
    def from_dict(data):

        return Customer(
            data["customer_id"],
            data["name"],
            data["phone"],
            data["email"],
            data["balance"]
        )