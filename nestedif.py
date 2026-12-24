#1. using if else statment performing ATM Transaction
balance = 1000
print("=====WELCOME TO ATM======")

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdrawal")
    print("4. Exit")

    choice = int(input("Enter your Choice(1-4): "))

    if choice == 1:
        print(f"Your Balance is: Rs.{balance}")

    elif choice == 2:
        amount = float(input("Enter Amount To Deposit: "))
        if amount > 0:
            balance += amount
            print(f"Rs.{amount} has been Deposited!!")
            print(f"Your updated balance is: Rs.{balance}")
        else:
            print("Invalid Deposit Amount")

    elif choice == 3:
        amount = float(input("Enter the Withdrawal amount: "))
        if amount > 0:
            if amount <= balance:  
                balance -= amount
                print(f"Rs.{amount} has been debited Successfully!!!")
                print(f"Your updated Balance is: Rs.{balance}")
            else:
                print("Insufficient Balance. Please try again!!!")
        else:
            print("Invalid Withdrawal Amount")

    elif choice == 4:
        print("Thank You. Visit Again!")
        break  

    else:
        print("Invalid Choice")



# 2.
#using match case statment performing ATM Transaction
balance = 1000.0 
while True:
    print("\n--- Banking Menu ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    match choice:
        case "1":
            print(f"Current Balance: {balance}")

        case "2":
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                print(f"Deposited {amount}. New Balance: {balance}")
            else:
                print("Invalid amount. Please enter a positive number.")

        case "3":
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Invalid amount. Please enter a positive number.")
            elif amount > balance:
                print("Insufficient balance!")
            else:
                balance -= amount
                print(f"Withdrawn {amount}. Remaining Balance: {balance}")

        case "4":
            print("Thank you for banking with us. Goodbye!")
            break
        case _:
            print("Invalid choice. Please select an option between 1 and 4.")
