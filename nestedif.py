# ATM Transaction useing Nested if
 
balance = 1000

print("=====WELCOME TO ATM======")
print()

print("1. Check Balance")
print("2. Deposit")
print("3. Withdrawal")
print("4. Exit")

choice = int(input("Enter your Choice(1-4):"))

if choice ==1:
    print(f'Your Balance is:',balance)

elif choice == 2:
    amount = float(input("Enter Amount To you Deposit:"))
    if amount > 0:        
        balance += amount
        print(f'{amount} has been Deposited!!')
        print(f'Your updated balanace is: Rs.{balance}')
    else:    
        print("Invalide Deposit Amount")       

elif choice == 3:
    amount = float(input("Enter the Withdral anount:"))
    if amount > 0:
        if amount < balance:
            balance -= amount
            print(f'{amount} has been debited Succussfuly!!!')
            print(f'Your updated Balance is:{balance}')
        else:
            print('Insuficiant Balance Please try again!!!')    
    else:        
        print("Inavalid Withdraw")

elif choice == 4:
    print("Thank You Visit Agian!")

else:
    print("Invalid Choice")