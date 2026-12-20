class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self._history = []
        self.is_active = True
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self,value):
        if self.is_active == False :
            raise ValueError("Account is blocked")
        elif value < 0:
            raise ValueError("Balance can't be negative.")
        
        self._balance = value

    @property
    def history(self):
        return self._history.copy()

    def __getitem__(self, index):
        return self._history[index]

    def __len__(self):
        return len(self._history)

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __eq__(self,account):
        if not isinstance(account,BankAccount):
            return NotImplemented
        return self.balance == account.balance

    def __lt__(self, account):
        if not isinstance(account,BankAccount):
            return NotImplemented
        return self.balance < account.balance

    def __add__(self, account):
        if not isinstance(account,BankAccount):
            return NotImplemented
        return BankAccount(f"{self.owner} & {account.owner}" , self.balance + account.balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        if self.is_active == False:
            return False
        elif self.balance == 0:
            return False
        else:
            return True
    
    def deposit(self,amount):
        if amount <= 0 :
            raise ValueError("Deposit amount must be positive.")
        
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self,amount):
        if amount <= 0 :
            raise ValueError("Withdrawal amount must be positive.")
        elif amount > self.balance:
            raise ValueError("You don't have enough money.")
        
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    def close_account(self):
        self.is_active = False


def main():

    account = BankAccount("Ali",5000)

    print(account)

    account.deposit(2000)

    account.withdraw(1000)

    print(account.history)

    print(len(account))

    try:
        account.balance = -500
    except ValueError as e:
        print(f"Error: {e}")

    acc2 = BankAccount("Reza", 3000)

    print(account == acc2)

    print(account > acc2)

    acc3 = account + acc2

    print(acc3)

    account.close_account()

    try:
        account.deposit(1000)
    except ValueError as e:
        print(f"Error: {e}")

    print(float(account))

    if account:
        print(f"Account is active and balance is {account.balance} Toman.")
    else:
        print(f"is_active: {account.is_active} , balance: {account.balance} Toman.")

if __name__ == "__main__":
    main()