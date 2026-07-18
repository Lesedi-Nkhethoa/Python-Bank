"""
Module for recording and viewing transactions in PyBank ATM.
"""

import datetime


def log_transaction(cell_num, transaction_type, amount, balance):
    """
    Logs a transaction to 'transactions.txt'.

    Args:
        cell_num (str): The user's phone number / account identifier.
        transaction_type (str): Type of transaction (DEPOSIT, WITHDRAW, EFT).
        amount (str): The transaction amount as a string (with sign).
        balance (float): The new account balance after the transaction.
    """
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    with open("transactions.txt", "a") as file:
        file.write(f"{cell_num}|{date}|{transaction_type}|{amount}|R{balance:.2f}\n")


def view_statement(cell_num):
    """
    Prints the transaction statement for the specified account.

    Args:
        cell_num (str): The user's phone number / account identifier.
    """
    print("\n---Statement---")
    print("-------------------------------------------------")
    print(f"{'Date & Time':<20} | {'Type':<10} | {'Amount':<10} | Balance")
    print("-------------------------------------------------")

    try:
        found = False
        with open("transactions.txt", "r") as file:
            for line in file:
                acc, date, t_type, amount, balance = line.strip().split("|")
                if acc == cell_num:
                    found = True
                    print(f"{date:<20} | {t_type:<10} | {amount:<10} | {balance}")

        if not found:
            print("No transactions found.")

    except FileNotFoundError:
        print("No transactions found.")

    print("-------------------------------------------------")
    print("=================================================\n")