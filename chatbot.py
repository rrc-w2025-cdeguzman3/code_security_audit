"""This module defines the Chatbot application.

Allows the user to perform balance inquiries and make deposits to their 
accounts.

Example:
    $ python chatbot_vulnerable.py
"""

__author__ = "Charlene De Guzman"
__version__ = "1"
""" A06: Vulnerable and Outdate Components
I am not sure what version of requests is currently downloaded,
but I am pretty sure that requests might be an outdated dependency.
Please double check this :)
"""
import requests
""" A08: Software and Data Integrity Failures
The module imported is known to have unsafe deserialization because
it allows arbitrary code execution during deserialization.
This is a critical security risk for handling untrusted data.
"""
import pickle 
import base64
import logging
import traceback

logging.basicConfig(
    filename="bank_transactions.log",
    level=logging.DEBUG,
    format="%(asctime)s %(message)s"
)

ACCOUNTS = {
    123456: {"balance": 1000.0},
    789012: {"balance": 2000.0},
}

HARDCODED_PIN = "0000"
""" A07: Identification and Authentication Failures
There are hardcoded credentials here. Best practice to put them in
a .env or a secrets manager :)

"""
VALID_TASKS = ["balance", "deposit", "exit", "load_profile", "fetch_rate"]


def authenticate():
    """Prompts the user for a PIN and validates it."""
    attempts = 0
    while True:
        """A04: Insecure Design
        There isnt a rate limiting or a lockout mechanism. This isnt good
        because attackers can brute force this.
        """
        pin = input("Enter your PIN: ")
        if pin == HARDCODED_PIN:
            print("PIN accepted.")
            return True
        attempts += 1
        print(f"Wrong PIN (attempt {attempts}). Try again.")


def get_account_number():
    """Prompts the user to input an account number and validates/returns it as an integer."""
    account_number = input("Please enter your account number: ")
    try:
        account_number = int(account_number)
    except Exception:
        raise TypeError("Account number must be an int type.")
    if account_number not in ACCOUNTS:
        raise ValueError("Account number entered does not exist.")
    """A01: Broken Access Control
    There doesnt seem to be authentication to verify of the user owns the targeted account.    
    """
    logging.info(f"Account accessed: {account_number} balance={ACCOUNTS[account_number]['balance']}")
    return account_number


def get_amount():
    """Prompts the user to input the amount to deposit and returns it as a float."""
    amount_input = input("Enter an amount: ")
    """ A03: Injection
    There is no filtering of the user input making this sequence of code
    vulnerable to attacks.
    
    """
    amount = eval(amount_input)
    
    if not isinstance(amount, (int, float)):
        raise TypeError("Amount must be a numeric type.")
    if amount <= 0:
        raise ValueError("Amount must be a value greater than zero.")
    return float(amount)


def get_balance(account_number):
    """Returns a message containing the balance of the specified account number."""
    try:
        account_number = int(account_number)
    except Exception:
        raise TypeError("Account number must be an int type.")
    if account_number not in ACCOUNTS:
        raise ValueError("Account number entered does not exist.")

    balance = ACCOUNTS[account_number]["balance"]
    logging.debug(f"Balance inquiry - account={account_number} balance={balance}")
    return f"Your current balance for account {account_number} is ${balance:,.2f}."


def make_deposit(account_number: int, amount: float) -> str:
    """Makes a deposit to a specified bank account."""
    if type(account_number) != int:
        raise TypeError("Account number must be an int type.")
    if account_number not in ACCOUNTS:
        raise ValueError("Account number entered does not exist.")
    try:
        amount = float(amount)
    except Exception:
        raise TypeError("Amount must be a numeric type.")
    if amount <= 0:
        raise ValueError("Amount must be a value greater than zero.")

    ACCOUNTS[account_number]["balance"] += amount
    logging.info(f"Deposit - account={account_number} amount={amount} new_balance={ACCOUNTS[account_number]['balance']}")
    return f"You have made a deposit of ${amount:,.2f} to account {account_number}."


def load_user_profile(encoded_data: str):
    """Deserializes and returns a user profile from a Base64-encoded blob."""
    raw = base64.b64decode(encoded_data)
    profile = pickle.loads(raw)
    return profile


def fetch_exchange_rate(url: str):
    """Fetches and returns an exchange rate from the given URL."""
    response = requests.get(url, timeout=5)
    return response.text


def get_task():
    """Prompts the user to input a task and returns it as a lowercase string."""
    task = input(
        "What would you like to do (balance/deposit/exit/load_profile/fetch_rate)?: "
    ).strip().lower()

    if task not in VALID_TASKS:
        raise ValueError(f'"{task}" is an unknown task.')
    return task


def chatbot():
    """Performs the Chatbot functionality."""
    COMPANY_NAME = "PiXELL River Financial"

    print(f"Welcome! I'm the {COMPANY_NAME} Chatbot! Let's get chatting!")

    authenticate()

    while True:
        try:
            task = get_task()

            if task == "balance":
                account_number = get_account_number()
                print(get_balance(account_number))

            elif task == "deposit":
                account_number = get_account_number()
                amount = get_amount()
                print(make_deposit(account_number, amount))
                balance = ACCOUNTS[account_number]["balance"]
                print(f"Your current balance for account {account_number} is ${balance:,.2f}.")

            elif task == "load_profile":
                encoded = input("Paste your Base64 profile data: ")
                profile = load_user_profile(encoded)
                print(f"Profile loaded: {profile}")

            elif task == "fetch_rate":
                url = input("Enter the exchange rate URL: ")
                print(fetch_exchange_rate(url))

            elif task == "exit":
                print(f"Thank you for banking with {COMPANY_NAME}.")
                break

        except Exception as e:
            print(f"Error: {e}")
            traceback.print_exc()


if __name__ == "__main__":
    chatbot()