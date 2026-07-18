"""
Module defining the User class for PyBank ATM.

Handles user data and basic operations like PIN verification and withdrawals.
"""

import hashlib


class User:
    """Represents a bank user with account information and transaction methods."""

    def __init__(self, phone, pin_hash, balance, account_number):
        """
        Initialize a User instance.

        Args:
            phone (str): The user's phone number.
            pin_hash (str): The hashed PIN of the user.
            balance (float or str): The account balance.
            account_number (str): The user's unique account number.
        """
        self.phone = phone
        self.pin_hash = pin_hash
        self.balance = float(balance)
        self.account_number = account_number

    def verify_pin(self, pin):
        """
        Verify that a plaintext PIN matches the stored hash.

        Args:
            pin (str): The PIN to verify.

        Returns:
            bool: True if the PIN matches, False otherwise.
        """
        hashed = hashlib.sha256(pin.encode()).hexdigest()
        return hashed == self.pin_hash

    def withdraw(self, amount):
        """
        Withdraw a specified amount from the user's balance.

        Args:
            amount (float): The amount to withdraw.

        Returns:
            tuple: (bool, str) where bool indicates success and str is a message.
        """
        if amount <= 0:
            return False, "Invalid amount."

        if amount > self.balance:
            return False, "Insufficient funds."

        self.balance -= amount
        return True, f"New balance: R{self.balance:.2f}"