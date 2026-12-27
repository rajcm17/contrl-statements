#11. WAP to check whether the data is mutable or not
a = [10, 20, 30]

if type(a) in (list, dict, set):
    print("Data is mutable")
else:
    print("Data is immutable")

#12. WAP to check whether the given character is a digit or not
ch = input("Enter a character: ")

if len(ch) == 1 and ch.isdigit():
    print("It is a digit")
else:
    print("It is not a digit")

#13. WAP to check whether the given character is special or not
ch = input("Enter a character: ")

if len(ch) == 1 and not ch.isalnum() and not ch.isspace():
    print("It is a special character")
else:
    print("It is not a special character")

#14. WAP to check whether a list consists of a middle value or not
a = [10, 20, 30, 40, 50]

if len(a) % 2 != 0:
    print("Middle value exists")
else:
    print("Middle value does not exist")

#15. WAP to check whether the number is even or odd
n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#16. WAP to check whether the given data is mutable or immutable
a = (10, 20, 30)

if type(a) in (list, dict, set):
    print("Mutable")
else:
    print("Immutable")

#17. WAP to check whether 2 values are pointing to the same memory or not
a = 10
b = 10

if id(a) == id(b):
    print("Both are pointing to the same memory")
else:
    print("Both are pointing to different memory")

#18. Consider a tuple of length 2 and check whether the tuple is homogeneous or not
a = (10, 20)

if type(a[0]) == type(a[1]):
    print("Homogeneous tuple")
else:
    print("Heterogeneous tuple")

        #OR
a = (10, "Python")

if type(a[0]) == type(a[1]):
    print("Homogeneous tuple")
else:
    print("Heterogeneous tuple")

#19. WAP to check whether the string is palindrome or not
s = input("Enter a string: ")

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

#20. WAP to check whether the number is positive or negative
n = int(input("Enter a number: "))

if n > 0:
    print("Positive number")
elif n < 0:
    print("Negative number")
else:
    print("Zero")

# --------------Elif---------------
# 21. WAP to check whether the character is uppercase, lowercase, digit or special character        
ch = input("Enter a character: ")

if ch.isupper() and len(ch) == 1:
    print("Uppercase character")

elif ch.islower() and len(ch) == 1:
    print("Lowercase character")

elif ch.isdigit() and len(ch) == 1:
    print("Digit")

elif len(ch) == 1 and not ch.isalnum() and not ch.isspace():
    print("Special character")

else:
    print("Invalid input")

#22. WAP to check whether the given integer is single digit, two digits, three digits or more than three digits
n = int(input("Enter a number: "))

if abs(n) <= 9:
    print("Single digit number")

elif abs(n) <= 99:
    print("Two digit number")

elif abs(n) <= 999:
    print("Three digit number")

else:
    print("More than three digit number")

#23. WAP to check the given points are lying in which quadrant
x = int(input("Enter x coordinate: "))
y = int(input("Enter y coordinate: "))

if x > 0 and y > 0:
    print("First quadrant")

elif x < 0 and y > 0:
    print("Second quadrant")

elif x < 0 and y < 0:
    print("Third quadrant")

elif x > 0 and y < 0:
    print("Fourth quadrant")

elif x == 0 and y == 0:
    print("Origin")

elif x == 0:
    print("Y axis")

else:
    print("X axis")

#24. WAP to find the greatest of 3 numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest =", a)

elif b >= a and b >= c:
    print("Greatest =", b)

else:
    print("Greatest =", c)

#25. WAP to find the smallest of 3 numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a <= b and a <= c:
    print("Smallest =", a)

elif b <= a and b <= c:
    print("Smallest =", b)

else:
    print("Smallest =", c)

#26. WAP to check the relation between two integer numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is greater than", b)

elif a < b:
    print(a, "is less than", b)

else:
    print("Both numbers are equal")

#27. WAP to convert uppercase into lowercase, lowercase into uppercase, 
# find remainder when digit is divided by 3, 
# otherwise print ASCII value of special character
ch = input("Enter a character: ")

if len(ch) == 1 and ch.isupper():
    print("Lowercase =", ch.lower())

elif len(ch) == 1 and ch.islower():
    print("Uppercase =", ch.upper())

elif len(ch) == 1 and ch.isdigit():
    print("Remainder =", int(ch) % 3)

elif len(ch) == 1 and not ch.isalnum() and not ch.isspace():
    print("ASCII value =", ord(ch))

else:
    print("Invalid input")

#28. WAP to print Fizz, Buzz or FizzBuzz
n = int(input("Enter a number: "))

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")

elif n % 3 == 0:
    print("Fizz")

elif n % 5 == 0:
    print("Buzz")

else:
    print("Not divisible by 3 or 5")

