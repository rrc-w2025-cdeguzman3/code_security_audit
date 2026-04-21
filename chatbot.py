"""This module defines the Chatbot application.

Allows the user to perform balance inquiries and make deposits to their 
accounts.

Example:
    $ python src/chatbot.py
"""

__author__ = "Charlene De Guzman"
__version__ = "1"

ACCOUNTS = {
    123456: {
        "balance": 1000.0
    },
    789012: {
        "balance": 2000.0
    }
} 

VALID_TASKS = [
    "balance", 
    "deposit", 
    "exit"
]

def get_account_number():
    """Prompts the user to input an account number and validates/returns it as an integer. The function is declared with no parameters."""
    account_number = input("Please enter your account number: ")

    try:
        account_number = int(account_number)
    except:
        raise TypeError("Account number must be an int type.")
    if account_number not in ACCOUNTS:
        raise ValueError("Account number entered does not exist.")
    
    return account_number

def get_amount():
    """Prompts the user to input the amount to deposit and return it as a float."""
    amount = input("Enter an amount: ")

    try:
        amount = float(amount)
    except:
        raise TypeError("Amount must be a numeric type.")
    if amount <= 0:
        raise ValueError("Amount must be a value greater than zero.")
    
    return amount

def get_balance(account_number):
    """Returns a message containing the balance of the specified account number."""
    try:
        account_number = int(account_number)
    except:
        raise TypeError("Account number must be an int type.")
    if account_number not in ACCOUNTS:
        raise ValueError("Account number entered does not exist.")
    
    balance = ACCOUNTS[account_number]["balance"]
    return f"Your current balance for account {account_number} is ${balance:,.2f}."

def make_deposit(account_number: int, amount: float) -> str:
    """Makes a deposit to a specified bank account."""

    if type(account_number) != int:
        raise TypeError("Account number must be an int type.")
    if account_number not in ACCOUNTS:
        raise ValueError("Account number entered does not exist.")
    try:
        amount = float(amount)
    except:
        raise TypeError("Amount must be a numeric type.")
    if amount <= 0:
        raise ValueError("Amount must be a value greater than zero.")
    
    ACCOUNTS[account_number]["balance"] += amount
    
    
    return f"You have made a deposit of ${amount:,.2f} to account {account_number}."

def get_task():
    """Prompts the user to input a task and returns it as a lowercase string."""
    task = input("What would you like to do (balance/deposit/exit)?: ").strip().lower()
    
    if task not in VALID_TASKS:
        raise ValueError(f'"{task}" is an unknown task.')
    
    return task

def chatbot():
    """Performs the Chatbot functionality."""
    COMPANY_NAME = "PiXELL River Financial"

    # Print welcome message
    print(f"Welcome! I'm the {COMPANY_NAME} Chatbot! "
          f"Let's get chatting!")
    
    while True:
        try:
            # Step 1: Prompt the user for a task (balance, deposit, or exit)
            task = get_task() 

            # Step 2: Decision point (check the task)
            if task == "balance":
                # Task handling: Get account number and show balance
                account_number = get_account_number() 
                print(get_balance(account_number)) 

            elif task == "deposit":
                balance = ACCOUNTS[account_number]["balance"]
                # Task handling: Get account number and deposit amount
                account_number = get_account_number()  
                amount = get_amount() 
                print(make_deposit(account_number, amount))  
                print(f"Your current balance for account {account_number} is ${balance+amount}")
                
            elif task == "exit":
                # Exit the program
                print(f"Thank you for banking with {COMPANY_NAME}.")
                break  # Exit the loop and end the chatbot


            
        except ValueError as e:
            # Error handling for unknown task
            print(f"Error: {e}")
        
        except TypeError as e:
            # Error handling for invalid input types
            print(f"Error: {e}")

if __name__ == "__main__":
    chatbot()