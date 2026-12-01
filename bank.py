class bank():
    def __init__(self, balance, name):
        self.balance = balance
        self.name = name

    def withdraw(self):
        print("how much??")
        add=int(input())
        if self.balance>add:
             self.balance=(self.balance-add)
        else:
            print("you do not have enough balance")
    def deposit(self):
        print("how much??")
        dep=int(input())
        self.balance=(self.balance+dep)
    def display(self):
        print(self.balance)
bank1=bank(137, "John")
print("your balance is $137")
print("do you want to withdraw or deposit?     type 1 for withdraw,     2 for deposit ")
ans=int(input())

if ans ==1 :
    
    bank1.withdraw()
    bank1.display()
elif ans==2: 
    bank1.deposit()
    bank1.display()

    




