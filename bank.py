from datetime import datetime


class Bank:
    
    def __init__(self, name):
        self.name = name
        self.accounts = []
        self.transactions = []
        self.loans = []
        self._next_account_number = 1001
    
    def create_account(self, account_holder, initial_balance):
        account_number = self._next_account_number
        self._next_account_number += 1
        account = Account(account_number, account_holder, initial_balance)
        self.accounts.append(account)
        if initial_balance > 0:
            account.deposit(initial_balance)
        return account_number
    
    def get_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    
    def list_accounts(self):
        return [
            {
                "account_number": a.account_number,
                "holder": a.account_holder,
                "balance": a.balance
            }
            for a in self.accounts
        ]
    
    def close_account(self, account_number):
        account = self.get_account(account_number)
        if account:
            self.accounts.remove(account)
            return True
        return False
    
    def transfer_funds(self, from_account, to_account, amount):
        source = self.get_account(from_account)
        dest = self.get_account(to_account)
        if not source or not dest:
            return False
        if source.balance < amount or amount <= 0:
            return False
        source.withdraw(amount)
        dest.deposit(amount)
        return True
    
    def generate_account_statement(self, account_number):
        account = self.get_account(account_number)
        if not account:
            return None
        return {
            "account_number": account.account_number,
            "holder": account.account_holder,
            "balance": account.balance,
            "transactions": account.get_transaction_history()
        }
    
    def calculate_total_assets(self):
        return sum(a.balance for a in self.accounts)
    
    def process_loan_payments(self):
        for loan in self.loans:
            account = self.get_account(loan.account_number)
            if account and account.balance >= loan.installment:
                account.withdraw(loan.installment)
                loan.make_payment(loan.installment)


class Account:
    def __init__(self, account_number, account_holder, balance=0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions = []
        self.contact_info = {}
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append({"type": "Deposit", "amount": amount})
            return True
        return False
    
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transactions.append({"type": "Withdraw", "amount": amount})
            return True
        return False
    
    def get_balance(self):
        return self.balance
    
    def get_transaction_history(self):
        return self.transactions
    
    def apply_interest(self, rate):
        if rate > 0:
            interest = self.balance * rate
            self.balance += interest
            self.transactions.append({"type": "Interest", "amount": interest})
            return interest
        return 0
    
    def overdraft_protection(self, amount):
        return amount <= self.balance
    
    def update_contact_information(self, new_contact_info):
        self.contact_info.update(new_contact_info)
        return True


class Transaction:
    def __init__(self, transaction_id, account_number, amount, transaction_type, timestamp):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = timestamp
    
    def process_transaction(self):
        return self.amount > 0
    
    def validate_transaction(self):
        return self.amount > 0
    
    def reverse_transaction(self):
        self.amount = -self.amount
        return True


class BankEmployee:
    def __init__(self, employee_id, name, role):
        self.employee_id = employee_id
        self.name = name
        self.role = role
    
    def approve_loan(self, account_number, amount):
        return amount > 0
    
    def view_account_details(self, account_number):
        return account_number
    
    def suspend_account(self, account_number):
        return f"Account {account_number} has been suspended"
    
    def generate_financial_report(self):
        return "Financial Report Generated"


class Loan:
    def __init__(self, loan_id, account_number, amount, interest_rate, tenure):
        self.loan_id = loan_id
        self.account_number = account_number
        self.amount = amount
        self.interest_rate = interest_rate
        self.tenure = tenure
        self.remaining_balance = amount
        self.installment = amount / tenure if tenure > 0 else amount
    
    def make_payment(self, amount):
        if 0 < amount <= self.remaining_balance:
            self.remaining_balance -= amount
            return True
        return False
    
    def get_remaining_balance(self):
        return self.remaining_balance
    
    def calculate_interest(self):
        return self.remaining_balance * self.interest_rate
    
    def check_loan_eligibility(self, account_number, income, credit_score):
        return income > 50000 and credit_score > 650
    
    def restructure_loan(self, new_terms):
        self.tenure = new_terms.get("tenure", self.tenure)
        self.interest_rate = new_terms.get("interest_rate", self.interest_rate)
        return True
