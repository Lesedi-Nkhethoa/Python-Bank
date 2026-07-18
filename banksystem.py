import hashlib
import random
import string
from user import User
from logger import Logger
from transactions import log_transaction


class BankSystem:
    """Core banking system for account management and transactions."""

    def __init__(self):
        """Initialize the bank system with logger and accounts file."""
        self.logger = Logger()
        self.file = "account_balances.txt"

    def generate_account_number(self):
        """
        Generate a unique 8-digit account number.

        Ensures that no two users share the same account number.
        """
        while True:
            acc = "".join(random.choices(string.digits, k=8))
            try:
                with open(self.file, "r") as f:
                    if not any(acc == line.strip().split(":")[3] for line in f):
                        return acc
            except FileNotFoundError:
                return acc

    def register(self, phone, pin):
        """
        Register a new account.

        Args:
            phone (str): User's phone number.
            pin (str): User's PIN.

        Returns:
            tuple: (bool, str) Success flag and account number or error message.
        """
        try:
            with open(self.file, "r") as f:
                if any(phone == line.split(":")[0] for line in f):
                    return False, "Account exists"
        except FileNotFoundError:
            pass
        # I chose SHA-256 because it is secure and I am familiar with it
        pin_hash = hashlib.sha256(pin.encode()).hexdigest()  
        acc_no = self.generate_account_number()

        with open(self.file, "a") as f:
            f.write(f"{phone}:{pin_hash}:0:{acc_no}\n")

        self.logger.log_event(f"Account registered: {phone}, AccNo: {acc_no}")
        return True, acc_no

    def login(self, phone, pin):
        """
        Authenticate a user by phone number and PIN.

        Args:
            phone (str): User's phone number.
            pin (str): User's PIN.

        Returns:
            tuple: (bool, User/str) Success flag and User object or error message.
        """
        pin_hash = hashlib.sha256(pin.encode()).hexdigest()

        try:
            with open(self.file, "r") as f:
                for line in f:
                    data = line.strip().split(":")
                    if data[0] == phone:
                        if data[1] == pin_hash:
                            user = User(*data)
                            self.logger.log_event(f"Successful login: {phone}")
                            return True, user
                        else:
                            self.logger.log_event(f"Failed login (wrong PIN): {phone}")
                            return False, "Wrong PIN"
        except FileNotFoundError:
            return False, "No accounts"

        self.logger.log_event(f"Failed login (no account): {phone}")
        return False, "Account not found"

    def update_user(self, user):
        """
        Update user account data in the accounts file.

        Args:
            user (User): User object with updated balance.
        """
        lines = []
        with open(self.file, "r") as f:
            for line in f:
                data = line.strip().split(":")
                if data[0] == user.phone:
                    lines.append(
                        f"{user.phone}:{user.pin_hash}:{user.balance}:{user.account_number}\n"
                    )
                else:
                    lines.append(line)

        with open(self.file, "w") as f:
            f.writelines(lines)

    def transfer(self, sender: "User", recipient_phone: str, amount: float):
        """
        Perform a transfer between two accounts.

        Logs both EFT OUT for the sender and EFT IN for the recipient.

        Args:
            sender (User): Sender's User object.
            recipient_phone (str): Recipient's phone number.
            amount (float): Amount to transfer.

        Returns:
            tuple: (bool, str) Success flag and message.
        """
        if amount <= 0:
            self.logger.log_event(
                f"Invalid transfer amount: {sender.phone} -> {recipient_phone} R{amount}"
            )
            return False, "Invalid transfer amount."

        users = []
        recipient_user = None

        # Load all users
        with open(self.file, "r") as f:
            for line in f:
                data = line.strip().split(":")
                user = User(*data)
                users.append(user)
                if user.phone == recipient_phone:
                    recipient_user = user

        if not recipient_user:
            return False, "Recipient account not found."

        if sender.balance < amount:
            self.logger.log_event(
                f"Failed transfer (insufficient funds): {sender.phone} -> {recipient_phone} R{amount}"
            )
            return False, "Insufficient funds."

        # Perform transfer
        sender.balance -= amount
        recipient_user.balance += amount

        self.logger.log_event(f"Transfer: {sender.phone} -> {recipient_phone} R{amount}")

        # Update all users in file
        with open(self.file, "w") as f:
            for u in users:
                if u.phone == sender.phone:
                    f.write(
                        f"{sender.phone}:{sender.pin_hash}:{sender.balance}:{sender.account_number}\n"
                    )
                elif u.phone == recipient_user.phone:
                    f.write(
                        f"{recipient_user.phone}:{recipient_user.pin_hash}:{recipient_user.balance}:{recipient_user.account_number}\n"
                    )
                else:
                    f.write(
                        f"{u.phone}:{u.pin_hash}:{u.balance}:{u.account_number}\n"
                    )

        # Log transactions for both accounts
        log_transaction(sender.phone, "EFT OUT", f"-R{amount:.2f}", sender.balance)
        log_transaction(recipient_user.phone, "EFT IN", f"+R{amount:.2f}", recipient_user.balance)

        return True, f"Transferred R{amount} to {recipient_phone}. Your new balance: R{sender.balance}"