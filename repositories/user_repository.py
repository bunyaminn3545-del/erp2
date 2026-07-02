import json
import os

from models.user import User


class UserRepository:

    def __init__(self):

        self.file_path = "data/users.json"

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

    def load_users(self):

        try:

            with open(
                    self.file_path,
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

            users = []

            for item in data:

                users.append(
                    User.from_dict(item)
                )

            return users

        except json.JSONDecodeError:

            return []

    def save_users(
            self,
            users):

        user_list = []

        for user in users:

            user_list.append(
                user.to_dict()
            )

        with open(
                self.file_path,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                user_list,
                file,
                indent=4
            )

    def add_user(
            self,
            user):

        users = self.load_users()

        for current_user in users:

            if current_user.username == user.username:

                print("Username already exists.")

                return False

        users.append(user)

        self.save_users(users)

        return True

    def find_user_by_username(
            self,
            username):

        users = self.load_users()

        for user in users:

            if user.username == username:

                return user

        return None

    def authenticate_user(
            self,
            username,
            password):

        user = self.find_user_by_username(
            username
        )

        if user is None:

            return False

        return user.check_password(
            password
        )

    def user_exists(
            self,
            username):

        return self.find_user_by_username(
            username
        ) is not None

    def get_user_count(self):

        users = self.load_users()

        return len(users)

    def clear_all_users(self):

        self.save_users([])