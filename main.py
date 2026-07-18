"""
Main entry point for the PyBank ATM system.

Handles registration, login, and the main menu with transactions.
"""

from banksystem import BankSystem
from logger import Logger
from transactions import log_transaction, view_statement

# Initialize bank system and logger
bank = BankSystem()
logger = Logger()

# "while True" makes sure that the code does not run once
while True:
    print(
        """
    ============================
      Welcome to PyBank ATM
    ============================
    1. Register
    2. Login
    3. Exit
    """
    )

    option = input("Select an option: ")

    # Register a new account
    if option == "1":
        print("----Account Registration----")
        cell_num = input("Enter your phone number (10 digits): ")

        # Validate phone number
        if len(cell_num) != 10 or not cell_num.isdigit():
            print("Please enter a valid cell phone number.")
            continue

        pin = input("Enter a PIN (4-5 digits): ")

        # Validate PIN
        if len(pin) not in range(4, 6) or not pin.isdigit():
            print("PIN must be 4-5 digits.")
            continue

        confirm_pin = input("Confirm PIN: ")

        # Check PIN confirmation
        if pin != confirm_pin:
            print("Pins do not match.")
            continue

        # Attempt registration
        success, result = bank.register(cell_num, pin)
        if success:
            account_number = result
            print("Registration successful.")
            print(f"Your account number is: {account_number}")
            print("Please save this number. You will need it to receive transfers.")
        else:
            print(
                "Sorry, this account already exists. Try a different phone number or login."
            )

    # Login for existing account
    elif option == "2":
        print("----Login----")
        attempts = 0

        while attempts < 3:  
            cell_num = input("Enter your phone number: ")
            pin = input("Enter your PIN: ")

            success, result = bank.login(cell_num, pin)

            if success:
                user = result
                print("Login successful. Welcome back.")
                logger.log_event(f"Successful login: {cell_num}")

                # Main menu after login
                while True:
                    print("----Main Menu----")
                    print(
                        """
                    1. Withdraw
                    2. Deposit
                    3. Transfer (EFT)
                    4. View Statement
                    5. Logout
                    """
                    )
                    next_choice = input("Select an option: ")

                    # Withdraw funds
                    if next_choice == "1":
                        amount = float(input("Amount to withdraw: R"))
                        ok, msg = user.withdraw(amount)
                        print(msg)
                        if ok:
                            logger.log_event(f"Withdraw: {cell_num} withdrew R{amount}")
                            bank.update_user(user)
                            log_transaction(
                                cell_num, "WITHDRAW", f"-R{amount:.2f}", user.balance
                            )

                    # Deposit funds
                    elif next_choice == "2":
                        amount = float(input("Amount to deposit: R"))
                        user.balance += amount
                        print(f"Deposit successful. New balance: R{user.balance}")
                        logger.log_event(f"Deposit: {cell_num} deposited R{amount}")
                        bank.update_user(user)
                        log_transaction(
                            cell_num, "DEPOSIT", f"+R{amount:.2f}", user.balance
                        )

                    # Transfer funds
                    elif next_choice == "3":
                        recipient_phone = input("Enter recipient phone number: ")
                        try:
                            amount = float(input("Enter amount to transfer: R"))
                        except ValueError:
                            print("Invalid amount.")
                            continue

                        success, msg = bank.transfer(user, recipient_phone, amount)
                        print(msg)

                    # View statement
                    elif next_choice == "4":
                        view_statement(cell_num)
                        logger.log_event(f"Viewed statement: {cell_num}")

                    # Logout
                    elif next_choice == "5":
                        print("Logged out. Stay safe.")
                        break

                    else:
                        print("Invalid option.")

                break  # Exit login loop after successful login

            else:
                attempts += 1
                print(result)
                print(f"Attempts left: {3 - attempts}")

        if attempts == 3:
            print("Too many failed attempts. Session terminated.")
            logger.log_event(f"Session terminated after 3 failed attempts: {cell_num}")

    # Exit program
    elif option == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")