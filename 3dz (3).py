class BankAccount:
    def __init__(self, owner_name, account_number, initial_balance=0):
        self.owner_name = owner_name
        self.account_number = account_number
        self.balance = initial_balance
    
    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        return True
    
    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True
    
    def get_balance(self):
        return self.balance
    
    def __str__(self):
        return f"{self.owner_name} ({self.account_number}): {self.balance}₴"

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}
    
    def create_account(self, owner_name, account_number, initial_balance=0):
        if account_number in self.accounts:
            return False
        account = BankAccount(owner_name, account_number, initial_balance)
        self.accounts[account_number] = account
        return True
    
    def get_account(self, account_number):
        return self.accounts.get(account_number)
    
    def deposit(self, account_number, amount):
        account = self.get_account(account_number)
        if not account:
            return False
        return account.deposit(amount)
    
    def withdraw(self, account_number, amount):
        account = self.get_account(account_number)
        if not account:
            return False
        return account.withdraw(amount)
    
    def transfer(self, from_account_number, to_account_number, amount):
        from_account = self.get_account(from_account_number)
        to_account = self.get_account(to_account_number)
        
        if not from_account or not to_account:
            return False
        
        if from_account.withdraw(amount):
            to_account.deposit(amount)
            return True
        return False
    
    def get_total_balance(self):
        total = 0
        for account in self.accounts.values():
            total += account.get_balance()
        return total
    
    def show_all_accounts(self):
        if not self.accounts:
            print("📭 Немає відкритих рахунків")
            return
        
        print(f"\n🏦 {self.name} - ВСІ РАХУНКИ:")
        print("="*50)
        for i, account in enumerate(self.accounts.values(), 1):
            print(f"{i}. {account}")
        print("="*50)
        print(f"💰 Загальний баланс банку: {self.get_total_balance()}₴")

def main():
    bank = Bank("ПриватБанк")
    
    bank.create_account("Іван Петренко", "UA123456789", 10000)
    bank.create_account("Марія Коваленко", "UA987654321", 5000)
    bank.create_account("Петро Сидоренко", "UA555555555", 2000)
    
    bank.show_all_accounts()
    
    print("\n💵 Поповнення рахунку:")
    bank.deposit("UA123456789", 3000)
    bank.deposit("UA987654321", 1500)
    
    print("\n💸 Зняття коштів:")
    bank.withdraw("UA555555555", 1000)
    bank.withdraw("UA123456789", 2000)
    
    print("\n🔄 Переказ коштів:")
    bank.transfer("UA123456789", "UA555555555", 2500)
    
    print("\n📊 Стан рахунків після операцій:")
    bank.show_all_accounts()
    
    print(f"\n🔍 Детальна інформація про рахунок:")
    account = bank.get_account("UA123456789")
    if account:
        print(f"Власник: {account.owner_name}")
        print(f"Номер рахунку: {account.account_number}")
        print(f"Баланс: {account.get_balance()}₴")

if __name__ == "__main__":
    main()
