from services.auth_servise import hash_password
from utils.validation import get_user_input
from services.auth_servise import authentificate_user, add_user
from services.currency_converter import *
from db.transactions import *
from db.users import *
from services.reports import *
import time
from datetime import datetime
def main():
    print("Welcome to Transaction Data Console App")
    username = input("Enter your login: ")
    password = input("Enter your password: ")
    if authentificate_user(username, password):
        while True:
            command = input("Enter a command (add, balance, report, currency converter session, exit): ")
            if command == 'add':
                amount = float(input("Enter amount: "))
                date = input("Enter a date(YYYY-MM-DD): ")
                category = input("Enter a category: ")
                currency = input("Enter a currency: ")
                add_transaction(username + str(time.time()), amount, currency, date, category)
            elif command == 'balance':
                view_balance(username)
            elif command == 'report':
                now = datetime.now()
                report = generate_monthly_report(transactions, now.year, now.month)
                export_to_file(report, "report.txt")
            elif command == 'currency converter session':
                print("Currency converter session was started!")
                while True:
                    print("1 - Add wallet")
                    print("2 - Change rate")
                    print("3 - Convert currency")
                    print("4 - Display wallets")
                    operation = input("What kind of operation do you want to do? ")
                    operation = operation.strip().lower()
                    if operation == '1':
                        user_cur = input('Enter a currency: ')
                        user_balance = float(input("Enter your balance: "))
                        add_wallet(currency = user_cur , balance = user_balance)
                    elif operation == '2':
                        user_rate = input("Enter a rate(e.g., USD-UAH): ")
                        user_value = float(input("Enter new rate value: "))
                        add_rates(rate = user_rate, value = user_value)
                    elif operation == '3':
                        user_from_currency = input("From currency: ")
                        user_to_currency = input("To currency: ")
                        user_amount = float(input("Amount: "))
                        convert_currency(from_currency = user_from_currency, to_currency = user_to_currency, amount = user_amount)
                    elif operation == '4':
                        display_wallets()
                    elif operation == 'q':
                        print("You finished currency converter session!")
                        break
                    else:
                        print("Invalid operation. Please try again.")
            elif command == 'exit':
                print("You decided to exit the system.")
                break
            else:
                print("Unknown command.")
if __name__ == "__main__":
    add_user('user', hash_password('111'))
    main()