class Bank:
    
    def __init__(self, name):
        # Manages accounts, transactions, and loans. Generates unique account numbers.
        self.name = name
        self.accounts = []
        self.transactions = []
        self.loans = []
        self._next_account_number = 1000

    
    def create_account(self, account_holder, initial_balance):
        # Creates a new account with a unique number and initial balance, add it to accounts array and return account number
        account_number = self._next_account_number
        self._next_account_number += 1
        account = Account(account_number, account_holder, initial_balance)
        self.accounts.append(account)
        return account_number

    
    def get_account(self, account_number):
        # Retrieves an account by its number, returns None if not found.
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    
    def list_accounts(self):
        # Lists all accounts with their details like account number, holder, balance
        return [
            {
                "account_number": acc.account_number,
                "account_holder": acc.account_holder,
                "balance": acc.balance,
            }
            for acc in self.accounts
        ]


    def close_account(self, account_number):
        # Closes an account by removing it from the list.
        account = self.get_account(account_number)
        if account:
            self.accounts.remove(account)
            return True
        return False


    def transfer_funds(self, from_account, to_account, amount):
        # Transfers funds between accounts if sufficient balance is available, return boolean values depending on
        # transfer success
        source = self.get_account(from_account)
        destination = self.get_account(to_account)
        if source is None or destination is None:
            return False
        if source.balance < amount:
            return False
        source.withdraw(amount)
        destination.deposit(amount)
        return True

    
    def generate_account_statement(self, account_number):
        # Generates a transaction history for a given account number, return None if no account number found
        account = self.get_account(account_number)
        if account is None:
            return None
        return account.get_transaction_history()


    
    def calculate_total_assets(self):
        # Calculates the total assets by summing all account balances.
        return sum(acc.balance for acc in self.accounts)

    
    def process_loan_payments(self):
        # Processes loan payments by deducting the installment amount from the balance.
        for loan in self.loans:
            account = self.get_account(loan.account_number)
            if account:
                installment = loan.amount / loan.tenure if loan.tenure > 0 else 0
                if account.balance >= installment:
                    account.withdraw(installment)
                    loan.remaining_balance -= installment


class Account:
    # Represents a bank account with balance and transactions. Default balance is 0.
    def __init__(self, account_number, account_holder, balance=0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions = []
        self.contact_info = {}

    
    def deposit(self, amount):
        # Deposits a positive amount to the account and records the transaction. When adding transaction to array specift "Deposit" and amount
        if amount > 0:
            self.balance += amount
            self.transactions.append(("Deposit", amount))

    
    def withdraw(self, amount):
        # Withdraws an amount if sufficient balance is available. When adding into transactions array, specify Withdraw and amount
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            self.transactions.append(("Withdraw", amount))
            return True
        return False

    
    def get_balance(self):
        # Returns the current balance of the account.
        return self.balance

    
    def get_transaction_history(self):
        # Retrieves the transaction history of the account.
        return list(self.transactions)

    
    def apply_interest(self, rate):
        # Applies interest based on a given rate.
        interest = self.balance * rate
        self.balance += interest
        self.transactions.append(("Deposit", interest))

    
    def overdraft_protection(self, amount):
        # Checks if a withdrawal amount is within available balance.
        return amount <= self.balance

    
    def update_contact_information(self, new_contact_info):
        # Updates the contact information of the account holder.
        self.contact_info.update(new_contact_info)


class Transaction:
    # Represents a transaction with an ID, type, amount, and timestamp.
    def __init__(self, transaction_id, account_number, amount, transaction_type, timestamp):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = timestamp


    def process_transaction(self):
        # Processes a transaction if the amount is positive.
        return self.amount > 0

    
    def validate_transaction(self):
        # Validates the transaction before processing.
        return self.amount > 0

    
    def reverse_transaction(self):
        # Reverses a transaction by negating the amount.
        self.amount = -self.amount


class BankEmployee:
    # Represents a bank employee with an ID, name, and role.
    def __init__(self, employee_id, name, role):
        self.employee_id = employee_id
        self.name = name
        self.role = role

    
    def approve_loan(self, account_number, amount):
        # Approves a loan request if the amount is positive.
        return amount > 0

    
    def view_account_details(self, account_number):
        # Views account details given an account number by returning account number
        return account_number

    
    def suspend_account(self, account_number):
        # Return suspension message as string
        return f"Account {account_number} has been suspended."

    
    def generate_financial_report(self):
        # Return string "Financial Report Generated"
        return "Financial Report Generated"


class Loan:
    # Represents a loan with an ID, amount, interest rate, and tenure.
    def __init__(self, loan_id, account_number, amount, interest_rate, tenure):
        self.loan_id = loan_id
        self.account_number = account_number
        self.amount = amount
        self.interest_rate = interest_rate
        self.tenure = tenure
        self.remaining_balance = amount


    def make_payment(self, amount):
        # Makes a loan payment if the amount is within the remaining balance.
        if 0 < amount <= self.remaining_balance:
            self.remaining_balance -= amount
            return True
        return False

    
    def get_remaining_balance(self):
        # Returns the remaining balance of the loan.
        return self.remaining_balance

    
    def calculate_interest(self):
        # Calculates interest on the remaining balance.
        return self.remaining_balance * self.interest_rate

    
    def check_loan_eligibility(self, account_number, income, credit_score):
        # Checks if an applicant is eligible for a loan based on income(>50k) and credit score(>650). Return boolean
        return income > 50000 and credit_score > 650

    # Allows restructuring of the loan with new terms.
    def restructure_loan(self, new_terms):
        self.tenure = new_terms.get("tenure", self.tenure)
        self.interest_rate = new_terms.get("interest_rate", self.interest_rate)
        return True
