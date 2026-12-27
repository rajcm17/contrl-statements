#1. WAP to print the square of a number only if it is even
n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Square =", n ** 2)

#2. WAP to check whether the character is a vowel or not
ch = input("Enter a character: ")

if ch.lower() in "aeiou":
    print("It is a vowel")
else:
    print("It is not a vowel")

#3. WAP to print ASCII value of a character only if it is uppercase
ch = input("Enter a character: ")

if ch.isupper() and len(ch) == 1:
    print("ASCII value =", ord(ch))

#4. WAP to print the cube of a number only if it is divisible by 9 or 6
n = int(input("Enter a number: "))

if n % 9 == 0 or n % 6 == 0:
    print("Cube =", n ** 3)

#5. WAP to check whether the given integer is a 3-digit number
n = int(input("Enter a number: "))

if 100 <= abs(n) <= 999:
    print("It is a 3-digit number")
else:
    print("It is not a 3-digit number")

#6. WAP to check whether the last digit of a given number is 5
n = int(input("Enter a number: "))

if abs(n) % 10 == 5:
    print("Last digit is 5")
else:
    print("Last digit is not 5")

#7. WAP to check whether the given data is float
a = eval(input("Enter a value: "))

if type(a) == float:
    print("It is a float")
else:
    print("It is not a float")

#8. WAP to check whether the data is single-value data
a = eval(input("Enter a value: "))

if type(a) in (int, float, complex, bool):
    print("It is single-value data")
else:
    print("It is collection data")

#9. WAP to check whether the given character is a digit or not    
ch = input("Enter a character: ")

if len(ch) == 1 and ch.isdigit():
    print("It is a digit")
else:
    print("It is not a digit")

#10. WAP to check whether the given integer is a multiple of 3    
n = int(input("Enter a number: "))

if n % 3 == 0:
    print("It is a multiple of 3")
else:
    print("It is not a multiple of 3")

