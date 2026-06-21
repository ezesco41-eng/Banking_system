# =====================================================================
# FILE: banking_system.py
# DESCRIPTION: Professional Command-Line Banking Application
# =====================================================================

import string

class BankSystem:
    def __init__(self):
        # Database structure to store accounts
        # Format: { account_number: {"name": str, "password": str, "balance": float, "history": list} }
        self.accounts = {}
        self.account_counter = 1001  # Generates sequential account numbers

    def is_strong_password(self, password):
        """Validates that a password meets secure security parameters."""
        if len(password) < 8:
            return False, "Password must be at least 8 characters long."
        
        has_upper = any(char.isupper() for char in password)
        has_lower = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)
        has_special = any(char in string.punctuation for char in password)
        
        if not (has_upper and has_lower and has_digit and has_special):
            return False, "Password must contain uppercase, lowercase, a number, and a special character."
        
        return True, "Strong password."

    def create_account(self):
        print("\n--- CREATE NEW ACCOUNT ---")
        name = input("Enter full name: ").strip()
        if not name:
            print("Error: Name cannot be empty.")
            return

        password = input("Create a secure password: ")
        is_valid, message = self.is_strong_password(password)
        
        if not is_valid:
            print(f"Account Creation Failed! {message}")
            return

        account_num = str(self.account_counter)
        self.accounts[account_num] = {
            "name": name,
            "password": password,
            "balance": 0.0,
            "history": ["Account created with 0.00 initial balance."]
        }
        self.account_counter += 1
        print(f"\nSuccess! Account created for {name}.")
        print(f"Your Account Number is: {account_num} (Keep this safe!)")

    def authenticate(self, account_num):
        """Helper function to verify if an account exists and password matches."""
        if account_num not in self.accounts:
            print("Error: Account number not found.")
            return False
        
        password = input("Enter your account password: ")
        if self.accounts[account_num]["password"] != password:
            print("Error: Incorrect password.")
            return False
        
        return True

    def deposit(self):
        print("\n--- DEPOSIT FUNDS ---")
        account_num = input("Enter your account number: ")
        if account_num not in self.accounts:
            print("Error: Account number not found.")
            return

        try:
            amount = float(input("Enter amount to deposit: "))
            if amount <= 0:
                print("Error: Deposit amount must be greater than zero.")
                return
            
            self.accounts[account_num]["balance"] += amount
            self.accounts[account_num]["history"].append(f"Deposited: +${amount:.2f}")
            print(f"Success! Deposited ${amount:.2f}. New balance: ${self.accounts[account_num]['balance']:.2f}")
        except ValueError:
            print("Error: Invalid numeric amount.")

    def withdraw(self):
        print("\n--- WITHDRAW FUNDS ---")
        account_num = input("Enter your account number: ")
        if not self.authenticate(account_num):
            return

        try:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= 0:
                print("Error: Withdrawal amount must be greater than zero.")
                return
            
            current_balance = self.accounts[account_num]["balance"]
            if amount > current_balance:
                print(f"Error: Insufficient funds. Available balance: ${current_balance:.2f}")
                return
            
            self.accounts[account_num]["balance"] -= amount
            self.accounts[account_num]["history"].append(f"Withdrew: -${amount:.2f}")
            print(f"Success! Withdrew ${amount:.2f}. Remaining balance: ${self.accounts[account_num]['balance']:.2f}")
        except ValueError:
            print("Error: Invalid numeric amount.")

    def transfer(self):
        print("\n--- TRANSFER FUNDS ---")
        sender_acc = input("Enter your account number: ")
        if not self.authenticate(sender_acc):
            return

        receiver_acc = input("Enter recipient's account number: ")
        if receiver_acc not in self.accounts:
            print("Error: Recipient account number not found.")
            return
        if sender_acc == receiver_acc:
            print("Error: Cannot transfer funds to the same account.")
            return

        try:
            amount = float(input("Enter amount to transfer: "))
            if amount <= 0:
                print("Error: Transfer amount must be greater than zero.")
                return
            
            sender_balance = self.accounts[sender_acc]["balance"]
            if amount > sender_balance:
                print(f"Error: Insufficient funds. Available balance: ${sender_balance:.2f}")
                return
            
            # Execute Ledger Transactions
            self.accounts[sender_acc]["balance"] -= amount
            self.accounts[receiver_acc]["balance"] += amount
            
            # Log Histories
            self.accounts[sender_acc]["history"].append(f"Transferred: -${amount:.2f} to Acc {receiver_acc}")
            self.accounts[receiver_acc]["history"].append(f"Received: +${amount:.2f} from Acc {sender_acc}")
            
            print(f"Success! Transferred ${amount:.2f} to {self.accounts[receiver_acc]['name']}.")
        except ValueError:
            print("Error: Invalid numeric amount.")

    def view_balance(self):
        print("\n--- VIEW BALANCE ---")
        account_num = input("Enter your account number: ")
        if not self.authenticate(account_num):
            return
        
        balance = self.accounts[account_num]["balance"]
        print(f"Account Holder: {self.accounts[account_num]['name']}")
        print(f"Current Available Balance: ${balance:.2f}")

    def generate_summary(self):
        print("\n--- TRANSACTION SUMMARY ---")
        account_num = input("Enter your account number: ")
        if not self.authenticate(account_num):
            return
        
        print(f"\n======================================")
        print(f" STATEMENT FOR ACCOUNT: {account_num}")
        print(f" Holder: {self.accounts[account_num]['name']}")
        print(f" Current Balance: ${self.accounts[account_num]['balance']:.2f}")
        print(f"======================================")
        for log in self.accounts[account_num]["history"]:
            print(f" -> {log}")
        print(f"======================================")


def main():
    bank = BankSystem()
    
    while True:
        print("\n====================================")
        print("    GLOBAL COMMAND-LINE BANK UI     ")
        print("====================================")
        print(" 1. Create Account")
        print(" 2. Deposit Money")
        print(" 3. Withdraw Money")
        print(" 4. Transfer Funds")
        print(" 5. View Balance")
        print(" 6. Generate Transaction Summary")
        print(" 7. Exit System")
        print("====================================")
        
        choice = input("Select an option (1-7): ").strip()
        
        if choice == "1":
            bank.create_account()
        elif choice == "2":
            bank.deposit()
        elif choice == "3":
            bank.withdraw()
        elif choice == "4":
            bank.transfer()
        elif choice == "5":
            bank.view_balance()
        elif choice == "6":
            bank.generate_summary()
        elif choice == "7":
            print("\nThank you for banking with us. Secure session terminated.")
            break
        else:
            print("Invalid input. Please choose an index choice from 1 to 7.")

if __name__ == "__main__":
    main()