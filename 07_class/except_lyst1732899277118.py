class AccountTransactionError(Exception):
    def __init__(self,msg="Account Transaction Error"):
        self.msg=msg
    def __str__(self):
        return self.msg
    
class Account:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,amt):
        self.balance+=amt
    def showBalance(self):
        print("Your account balance is",self.balance)
    def withdraw(self,amt):
        if amt>self.balance:
            raise AccountTransactionError("Insufficient Balance")
        self.balance-=amt

try:
    acc1=Account(5000)
    acc1.showBalance()
    acc1.deposit(1000)
    acc1.showBalance()
    acc1.withdraw(8000)
    acc1.showBalance()
except AccountTransactionError as err:
    print(err)


def f1():
    try:
        a=int(input("Enter first number: "))
        b=int(input("Enter second number: "))
        if(b==0):
            raise ZeroDivisionError("Divide Error")
        c=a/b
        print("Result is: ",c)
    except ZeroDivisionError as err:
        print(err)
    except (TypeError,ValueError):
        print("Value cannot be converted into int type")
    except:
        print("Kuchh to gadbad hai")
    else:
        print("You are in else")
    finally:
        print("You are in finally")

    d=int(input("Enter first number: "))
    e=int(input("Enter second number: "))
    f=d*e
    print("Result is: ",f)

