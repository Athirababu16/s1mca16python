class Bank:
    def __init__(self,accno,name,type,balance):
        self.accno=accno
        self.name=name
        self.type=type
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited:",amount)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("withdrawn:",amount)
        else:
            print("insufficent balance")
    def display(self):
        print("account Number:",self.accno)
        print("Name:",self.name)
        print("Account Type:",self.type)
        print("Balance:",self.balance)
b=Bank(101,"Anu","savings",5000)
b.display()
b.deposit(1000)
b.withdraw(2000)
print()
b.display()
