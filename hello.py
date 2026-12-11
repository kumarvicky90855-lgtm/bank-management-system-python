# import library
import json
import random
import string
from pathlib import Path


# loading the class and data
class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exist")
    except Exception as err:
        print(f"an exception occured as {err}")


#class method that save the data
    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data, indent=4))

# account number generator
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        acc_id = alpha + num + spchar
        random.shuffle(acc_id)
        return "".join(acc_id)  


#helper that find the user
    @classmethod
    def find_user(cls, acc_no, pin):
        for user in cls.data:
            if user["accountNo."] == acc_no and user["pin"] == pin:
                return user
        return None      


#creating account
    @classmethod
    def create_account(cls, name, age, email, pin):
        if not name.strip() or "@" not in email:
            return None, "Enter a valid name and email"
        if age < 18:
            return None, "You must be 18 or older"
        if len(str(pin)) != 4:
            return None, "PIN must be exactly 4 digits"

        user = {
            "name": name.strip(),
            "age": age,
            "email": email.strip(),
            "pin": pin,
            "accountNo.": cls.__accountgenerate(),
            "balance": 0,
        }
        cls.data.append(user)
        cls.__update()
        return user, "Account created successfully"

# deposite
    @classmethod
    def deposit(cls, acc_no, pin, amount):
        user = cls.find_user(acc_no, pin)
        if not user:
            return False, "No account found"
        if amount <= 0 or amount > 10000:
            return False, "Deposit must be between 1 and 10000"

        user["balance"] += amount
        cls.__update()
        return True, f"Deposited {amount}. New balance: {user['balance']}"  



# withdraw
    @classmethod
    def withdraw(cls, acc_no, pin, amount):
        user = cls.find_user(acc_no, pin)
        if not user:
            return False, "No account found"
        if amount <= 0:
            return False, "Amount must be greater than 0"
        if user["balance"] < amount:
            return False, "Insufficient balance"

        user["balance"] -= amount
        cls.__update()
        return True, f"Withdrawn {amount}. New balance: {user['balance']}" 


# updating the detail
    @classmethod
    def update_user(cls, acc_no, pin, name, email, new_pin):
        user = cls.find_user(acc_no, pin)
        if not user:
            return False, "No account found"

        if new_pin.strip() and (not new_pin.strip().isdigit() or len(new_pin.strip()) != 4):
            return False, "New PIN must be exactly 4 digits"
        if email.strip() and "@" not in email:
            return False, "Enter a valid email"

        if name.strip():
            user["name"] = name.strip()
        if email.strip():
            user["email"] = email.strip()
        if new_pin.strip():
            user["pin"] = int(new_pin.strip())

        cls.__update()
        return True, "Details updated successfully" 



#deleting the account
    @classmethod
    def delete_user(cls, acc_no, pin):
        user = cls.find_user(acc_no, pin)
        if not user:
            return False, "No account found"

        cls.data.remove(user)
        cls.__update()
        return True, "Account deleted successfully"




#testing in terminal (it is only for backend python not streamlit web Ui )
if __name__ == "__main__":
    while True:
        print("\n1 Create  2 Deposit  3 Withdraw  4 Details  5 Update  6 Delete  0 Exit")
        choice = input("Your choice: ")
        if choice == "0":
            break

        try:
            if choice == "1":
                user, msg = Bank.create_account(
                    input("Name: "), int(input("Age: ")),
                    input("Email: "), int(input("4-digit PIN: ")))
                print(msg)
                if user:
                    print("Your account number:", user["accountNo."])

            elif choice in ("2", "3", "4", "5", "6"):
                acc_no = input("Account number: ")
                pin = int(input("PIN: "))

                if choice == "2":
                    print(Bank.deposit(acc_no, pin, int(input("Amount: ")))[1])
                elif choice == "3":
                    print(Bank.withdraw(acc_no, pin, int(input("Amount: ")))[1])
                elif choice == "4":
                    user = Bank.find_user(acc_no, pin)
                    if user:
                        for key, value in user.items():
                            print(f"{key} : {value}")
                    else:
                        print("No account found")
                elif choice == "5":
                    print(Bank.update_user(acc_no, pin,
                          input("New name (Enter to skip): "),
                          input("New email (Enter to skip): "),
                          input("New PIN (Enter to skip): "))[1])
                elif choice == "6":
                    if input("Type y to confirm delete: ").lower() == "y":
                        print(Bank.delete_user(acc_no, pin)[1])
                    else:
                        print("Cancelled")
            else:
                print("Invalid choice")
        except ValueError:
            print("Please enter numbers where numbers are needed")    