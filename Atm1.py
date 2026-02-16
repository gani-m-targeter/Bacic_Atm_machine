import time

password=1234
balance=10000
print("Welcome to Atm Machine")
print("please insert your atm card")
choice=int(input("Press 1 or Press 2 "))
if choice==1:
    pin_in=int(input("Enter your pin number "))
    if pin_in==password:
        select_lan=int(input("Enter 1 for english ,2 for hindi ,3 for kannada "))
        if select_lan==1:
            print("you have selected english you can continue with the transactions")
            print("Do you want to check the Balance press 0 or for  withdrawl of amount Press 1")
            choice2=int(input())
            if choice2==1:
                withdraw_amount=int(input("enter your withdrawal amount"))
                if withdraw_amount % 100==0:
                    if withdraw_amount<balance:
                        print("please collect your cash:", withdraw_amount)
                    else:
                        print("insufficient balance unable to withdraw")
                    withdraw_amount=balance-withdraw_amount
                else:
                    print("Enter amount in 100's and 1000's")
            elif choice2==0:
                print("your current balance is:", balance)
            else:
                print("please enter the value either 0 or 1")
        else:
            print("By default you have to select 1 please select 1")
    else:
        print("incorrect password please try again")
else:
    print("Please press 1 after inserting your card")