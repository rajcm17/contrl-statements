print("=========WEL COME TO ATM =========")

pin = 1234
balance =  1000
attempt = 0

# Pin aouthentication
while attempt < 3:
    enterd = int(input("Enter the pin:"))
    if pin == enterd:
        print("Login Succussfully")
        break
    else:
        print("Wrong pin")
        attempt =attempt+1
else:
    print("Your account has been locked")

#main logic
if attempt <3:
    while True:
        print('\n1. Check Balance')
        print('2. Deposit')      
        print('3. Withdrawal')
        print('4. Exit\n')

        choice = int(input("Enter your choice:"))

        if choice == 1:
            print(f"Your Bank Balance is:{balance}")
        
        elif choice == 2:    
            amt = float(input("Enter the Deposit amount:"))
            if amt >0:
                balance = balance + amt
                print(f'{amt} has been Deposited')
                print((f'Updated balance:{balance}'))
            else:
                print("Invlid Amount")    
        elif choice == 3:
            amt = float(input("Enter the withdrwal amount:"))        
            if amt >0:
                if amt <= balance:
                    balance = balance - amt
                    print(f'{amt} debited succussfully')
                    print(f'Remaining Balance :{balance}')
                else:
                    print("Insufficient Balance")    
            else:
                print("Inavalid amount")        
        elif choice == 4:
            print("Thank you for using ATM")
            break

        else:
            print("Invalid option")
