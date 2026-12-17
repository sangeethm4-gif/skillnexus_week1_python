balance=10000
correct_pin=1234

def check_balance():
    print("Available balance:",balance)

def deposit():
    amount=float(input("Enter deposit amount:"))

    if amount>0:
        balance+=amount
        print("Amount deposited successfully")
        print("Current balance: Rs.",balance)
    else:
        print("Invalid amount")

def withdraw():
    amount=float(input("Enter withdrawal amount: "))

    if amount<=0:
        print("Invalid amount!")
    elif amount<=balance:
        balance-=amount
        print("Please collect your cash.")
        print("Remaining balance: Rs.")
    else:
        print("Insufficient balance!")

pin=int(input("Enter your ATM PIN:"))

if pin==correct_pin:
    print("\nLogin successful!")

    while True:
        print("\n SIMPLE ATM")
        print("1.Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Exit")

        choice=int(input("Enter your choice: "))

        if choice==1:
            check_balance()
        elif choice==2:
            deposit()
        elif choice==3:
            withdraw()
        elif choice==4:
            print("Thank you for using oru ATM!")
            break
        else:
            print("Invalid choice!")

else:
    print("Incorrect PIN! Access denied")



