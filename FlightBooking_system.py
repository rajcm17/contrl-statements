
print("===== WELCOME TO FLIGHT BOOKING SYSTEM =====")

print("\nAvailable Flight Routes:")
print("1. Bengaluru to Delhi")
print("2. Bengaluru to Mumbai")
print("3. Bengaluru to Hyderabad")
print("4. Bengaluru to Chennai")

choice = int(input("\nChoose your flight route: "))

if choice == 1:
    route = "Bengaluru to Delhi"
    price = 5000

elif choice == 2:
    route = "Bengaluru to Mumbai"
    price = 3500

elif choice == 3:
    route = "Bengaluru to Hyderabad"
    price = 2500

elif choice == 4:
    route = "Bengaluru to Chennai"
    price = 2000

else:
    print("Invalid flight route!")
    exit()

print("\nAvailable Flight Classes:")
print("1. Economy Class")
print("2. Premium Economy")
print("3. Business Class")

flight = int(input("\nChoose your flight class: "))

if flight == 1:
    flight_type = "Economy Class"
    price += 0

elif flight == 2:
    flight_type = "Premium Economy"
    price += 2000

elif flight == 3:
    flight_type = "Business Class"
    price += 5000

else:
    print("Invalid flight class!")
    exit()

name = input("\nEnter passenger name: ")

age = int(input("Enter passenger age: "))

seats = int(input("Enter number of tickets: "))

if seats > 0 and seats <= 5:

    total = price * seats

    if age < 12:
        discount = total * 0.20
        total = total - discount
    else:
        discount = 0

    print("\n===== FLIGHT BOOKING CONFIRMED =====")

    print("Passenger Name:", name)
    print("Passenger Age:", age)
    print("Flight Route:", route)
    print("Flight Class:", flight_type)
    print("Number of Tickets:", seats)
    print("Price Per Ticket: Rs.", price)
    print("Discount: Rs.", discount)
    print("Total Amount: Rs.", total)

    print("Booking Status: Confirmed")
    print("Thank You for Booking!")

elif seats > 5:
    print("Maximum 5 tickets can be booked!")

else:
    print("Invalid number of tickets!")
