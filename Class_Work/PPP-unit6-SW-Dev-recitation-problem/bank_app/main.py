'''
Task - 1: Debug the code
# 1. use print statements 
# 2. use try except clause -- application crash error
# 3. Use debugger -- logical error

Task-2: refactor this code to 4 python classes
create a folder bank app and put files 
* bank.py
* accounts.py
* errors.py
* in outer folder maintain main.py

Task-3: 
* Add exception Handling
* Account Not found
* Insufficient Funds
* Invalid Amount
* Duplicate Account error

Task-4
* Add testing - pytest
'''

from bank import Bank
# if this file was not in the same file as your other python class, it would be
# from bank_app.bank import Bank

# Example usage of the Bank system

if __name__ == "__main__":
    bank = Bank()
    
    # Creating accounts
    bank.create_account(1001, "Alice")
    bank.create_account(1002, "Bob")
    
    # Performing some transactions
    bank.deposit(1001, 500)
    bank.deposit(1001, '500')
    bank.withdraw(1001, 200)
    
    bank.deposit(1002, 1000)
    bank.withdraw(1002, 1200)  # This will make the balance negative (no validation)

    # Display accounts
    bank.display_account(1001)
    bank.display_account(1002)
    
    # Check balances
    print("Alice's Balance:", bank.get_account_balance(1001))
    print("Bob's Balance:", bank.get_account_balance(1002))

