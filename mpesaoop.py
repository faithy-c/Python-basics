class MpesaAccount:
    def __init__(self,name,phone,balance):
        self.name=name
        self.phone=phone
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited",amount)
        print(f"Your balance is {self.balance}")
    def withdrawal(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"Withdrawn {amount}")
            print(f"New balance is {self.balance}")
        else:
            print("Insufficient balance")
    def check_balance(self):
        print(f"Balance is {self.balance}")
user1=MpesaAccount("Faith",2547234567,3000)
user1.check_balance()
user1.deposit(5000)
user1.check_balance()
user1.withdrawal(20000)

user2=MpesaAccount("Fai",25456776555,7000)
user2.check_balance()
user2.deposit(40000)
user2.check_balance()
user2.withdrawal(10000)

user3=MpesaAccount("Kendi",25478744646,2000)
user3.deposit(400)
user3.check_balance()
user3.withdrawal(3000)