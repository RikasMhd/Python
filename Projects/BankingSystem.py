is_true=True
balance=0

def show_balance(balance):
    print(f"Balance is ${balance}") 

def withdraw(balance):
    amount=float(input("Enter Your Withdraw Amount: "))
    if amount<balance:
        balance-=amount
        print(f"Your Withdraw Amount is ${amount}")
    else:
        print("Balance Exceeded or Invalid Amount")
        
    return balance

    
def deposit(balance):
    amount=float(input("Enter Your Deposit Amount: "))
    if amount >0:
        balance+=amount
        print("Amount Deposited Successfully")
    else:
        print("Invalid amount")

    return balance


while is_true:
    print()
    print("             Banking System      ")
    print("1.Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")
    print()

    choice=input("Enter Your Choice(1-4) :")
    if choice=='1':
        show_balance(balance)
    elif choice=='2':
        balance=deposit(balance)
    elif choice=='3':
        balance=withdraw(balance)     
    elif choice=='4':
        is_true=False
    else:
        print("Enter Correct Number")
print("Welcome")