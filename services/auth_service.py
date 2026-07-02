from models.user import User
from repositories.user_repository import UserRepository


class AuthService:

    def __init__(self):

        self.user_repository = UserRepository()

        self.create_default_admin()

    def create_default_admin(self):

        if not self.user_repository.user_exists("admin"):

            admin = User(
                "admin",
                "123456"
            )

            self.user_repository.add_user(
                admin
            )

    def register(self):

        print("\n------ Register ------")

        username = input(
            "Username : "
        ).strip()

        if username == "":

            print("Username cannot be empty.")

            return

        if self.user_repository.user_exists(
                username):

            print("Username already exists.")

            return

        password = input(
            "Password : "
        ).strip()

        if len(password) < 6:

            print("Password must contain at least 6 characters.")

            return

        user = User(

            username,

            password

        )

        result = self.user_repository.add_user(
            user
        )

        if result:

            print("User created successfully.")

        else:

            print("Registration failed.")

    def login(self):

        print("\n------ Login ------")

        username = input(
            "Username : "
        ).strip()

        password = input(
            "Password : "
        ).strip()

        result = self.user_repository.authenticate_user(

            username,

            password

        )

        if result:

            print("\nLogin successful.")

            return True

        print("\nInvalid username or password.")

        return False

    def change_password(self):

        username = input(
            "Username : "
        ).strip()

        user = self.user_repository.find_user_by_username(
            username
        )

        if user is None:

            print("User not found.")

            return

        current_password = input(
            "Current Password : "
        )

        if not user.check_password(
                current_password):

            print("Current password is incorrect.")

            return

        new_password = input(
            "New Password : "
        )

        if len(new_password) < 6:

            print("Password must contain at least 6 characters.")

            return

        user.password = user.encrypt_password(
            new_password
        )

        users = self.user_repository.load_users()

        for index in range(len(users)):

            if users[index].username == username:

                users[index] = user

                break

        self.user_repository.save_users(
            users
        )

        print("Password updated successfully.")

    def list_users(self):

        users = self.user_repository.load_users()

        if len(users) == 0:

            print("No users found.")

            return

        print("\n------ User List ------")

        for user in users:

            print(user)