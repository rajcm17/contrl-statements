print("====================")
print("Bus Booking System")
print("====================")

print("\nAvilable Route for  Bus Booking")
print("1. Bengalore to Gadag")
print("2. Bengalore to Mangalore")
print("3. Bengalore to Hubli")
print("4. Bengalore to Bagalkote")
print("5. Bengalore to Belagavi")

customer_name = input("\nEnter the  customer name:")
age = eval(input("Enter the age:"))

choice = int(input("\nEnter the Choice to to want:"))

if choice == 1:
    route = "Bengalore to Gadag"
    price = 600

elif choice == 2:
    route = "Bengalore to Mangalore"
    price = 700

elif choice == 3:
    route = "Bengalore to Hubli"    
    price = 700

elif choice == 4:
    route = "Bengalore to Bagalkote"
    price = 900

elif choice ==5:
    route = "Bengalore to Belagavi"
    price = 900

else:
    print("Invalid Choice try again!")      
    exit()

print("\nAvilable bus types:")
print("1. AC Sleeper")
print("2. Non- AC Sleper")
print("3. Seater")

bus = int(input("\nEnter the type of bus You want:"))

if bus == 1:
    bus_type = "AC Sleeper"
    price += 300

elif bus == 2:
    bus_type = "Non-AC Sleeper"
    price += 200

elif bus == 3:
    bus_type = "Seater"    
    price += 100

else:
    print("Invailid Bus type And Try again")    
    exit()

seat = int(input("Enter the number of seats:"))

if seat > 0 and seat <= 6:
    total = price*seat
    print("\n=============")    
    print("Bus Booking Confirmed")
    print("Name of Customer:",customer_name)
    print("Age",age)
    print("Bus Direction:",route)
    print("Bus Type:",bus_type)
    print("Number of seats:",seat)
    print("price of seats:",price)
    print("Total amount:",total)
    print()

elif seat >6 :
    print("Maximum seat a time only 6 can  available!!")

else:
    print("invalid Seats")    
