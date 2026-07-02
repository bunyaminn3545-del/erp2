import hashlib


class User:

    def __init__(
            self,
            username,
            password):

        self.username = username
        self.password = self.encrypt_password(password)

    def encrypt_password(
            self,
            password):

        encrypted_password = hashlib.sha256(
            password.encode()
        ).hexdigest()

        return encrypted_password

    def check_password(
            self,
            password):

        encrypted_password = hashlib.sha256(
            password.encode()
        ).hexdigest()

        return encrypted_password == self.password

    def to_dict(self):

        return {

            "username": self.username,

            "password": self.password

        }

    @staticmethod
    def from_dict(data):

        user = User.__new__(User)

        user.username = data["username"]

        user.password = data["password"]

        return user

    def __str__(self):

        return f"Username : {self.username}"