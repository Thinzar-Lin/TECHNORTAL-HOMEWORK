class UserAccount:
    MIN_PASSWORD = 8

    def __init__(self, user_id, username, phone_number, password):
        self.__user_id = user_id
        self.__username = username
        self.__phone_number = phone_number
        self.__password = None

        if len(password) < self.MIN_PASSWORD:
            print(f"Initial password must be at least {self.MIN_PASSWORD} characters.")
        else:
             self.__password = password

    @property
    def user_id(self):
        return self.__user_id

    @property
    def username(self):
        return self.__username

    def check_password(self, password):
        if password == self.__password:
            print("Login successful.")
            return True
        else:
            print("Incorrect password.")
            return False

    def update_password(self, old_password, new_password):
        if not old_password == self.__password:
            print("Current password is incorrect.")
            return False

        if new_password == old_password:
            print("New password must be different from the old password.")
            return False

        if len(new_password) < self.MIN_PASSWORD:
            print(f"Minimum of {self.MIN_PASSWORD} characters required.")
            return False

        self.__password = new_password
        print("Password updated successfully.")
        return True

    def show_account_details(self):
        print("\n--- Account Details ---")
        print(f"User ID      : {self.__user_id}")
        print(f"Username     : {self.__username}")
        print(f"Phone Number : {self.__phone_number}")
        print(f"Password     : {self.__password}")
        print("-----------------------")


if __name__ == "__main__":
    account = UserAccount("A122", "Alice", "09-695824858", "password123")

    account.show_account_details()
    account.check_password("password12") 
    print("-----------------------")
    account.update_password("password123", "pass") 
    print("-----------------------")
    account.update_password("password123", "newpassword123")
    print("\n-----------------------")
    account.show_account_details() 


    