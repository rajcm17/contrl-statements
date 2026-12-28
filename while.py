#1.print number 1-4
num = 4
i = 1
while i <= num:
    print(i, end=" ")
    i= i+1

# 2.print 5 to 1
num = 5
i = 5
while i>= 1:
    print(i, end=" ")
    i=i-1

# 3. print "Hello Python" 3 time
i = 1
while i <= 3:
    print("Hello Python", end=" ")
    i=i+1 

# 4. WAP to print even number from 1 to 10
i = 1
while i <=10:
    if i %2 == 0:
        print(i, end=" ")
    i+=1    

# 5.WAP to print odd number from 1-10
i = 1
while i <=10:
    if i %2!=0:
        print(i, end=" ")
    i=i+1    

#6. WAP to print odd number without if statement
i=1
while i <= 10:
    print(i,end=" ")
    i= i + 2

#7. WAP to print given table
num = int(input("Enter the number:"))
i = 1
while i < 10+1:
    print(f'{num} X {i} = {num*i}')
    i=i+1
    
# 8. WAP to print fist 5 natual number
i = 1
while i<=5:
    print(i)
    i=i+1

# 9. WAP to find factoeial of given number
num = int(input("Enter the number:"))
fact = 1
i = 1
while i <= num:
    fact= fact*i
    i=i+1
print(fact)    

# 10.WAp to find sum of even number from 1-10
i = 1
sum = 0
while i<=10:
    if i % 2==0:
        sum = sum + i
    i=i+1
print(sum)    

#11. WAP to find product of odd number from 1- 10
i = 1
product= 1
while i <= 10:
    if i % 2!=0:
        product= product*i
    i=i+1
print(product) 

#12. WAp to find  sum of even and odd ,product of even and odd from 1-10
i = 1
even_sum = 0
even_product = 1
odd_sum = 1
odd_product =1

while i <= 10:
    if i % 2==0:
        even_sum = even_sum+i
        even_product = even_product*i
    else:
        odd_sum= odd_sum+i
        odd_product = odd_product*i 
    i=i+1    

print(f'Sum of even number is:{even_sum}')
print(f'Product of even number:{even_product}')
print(f'Sum of odd number is:{odd_sum}')
print(f'Product of odd number is:{odd_product}') 

#13. WAP to find number if dugit pracent in given number
num = int(input("Enter the number:"))
count = 0
while num > 0:
    count= count+1
    num = num//10
print(count)   

#14.WAP to print the number of even digit in given number
num = 45987
count = 0
while num>0:
    digit = num% 10
    if digit %2==0:
        count=count+1
    num =num//10
print(count)   

#15.WAP to find the sum of even digit from given number
num =45987
count = 0
sum=0
while num>0:
    digit= num%10
    if digit%2==0:
        print(digit,end=" ")
        count=count+1
        sum =sum+digit
    num = num//10    
print("\n",sum)

#16 WAP to print product of odd digit from given number
num= 45987
sum_odd =1
while num>0:
    digit = num%10
    if digit%2!=0:
        sum_odd= sum_odd*digit
    num = num//10    
print(sum_odd)    

#17. WAP to print odd digit from given number
num = 45987
while num >0:
    digit = num %10
    if digit %2 != 0:
        print(digit,end=" ")
    num =num//10    

#18. WAP sum of even and odd digit and product of even and odd digit
num = 45987
even_sum=0
even_product=1
odd_sum= 0
odd_producr=1
while num >0:
    digit = num%10
    if digit%2==0:
        even_sum = even_sum+digit
        even_product = even_product+digit
    else:
        odd_sum= odd_sum+digit
        odd_producr = odd_producr+digit
    num= num//10

print(f'sum of even number is:{even_sum}')
print(f'product of even number:{even_product}')
print(f'sum of odd number:{odd_sum}')
print(f'product of number is:{odd_producr}')            

# 19.WAP to revese the given number
num = 123
reverse = 0
while num >0:
    digit = num %10
    reverse = reverse *10+digit
    num = num//10
print(reverse)    

# 20.WAP check the given number is palindrome or not
num = int(input("Enter the number:"))
rev = 0
temp = num
while num >0:
    digit = num%10
    rev = rev*10 + digit
    num= num//10
if rev == temp:
    print("Palindome")    

else:
    print("Not palindrome")    

#21.WAP to print palindrome number from given list
numbers= [131,123,191,143,184]
i =0
while i<len(numbers):
    num = numbers[i]
    temp= num
    rev = 0
    while num >0:
        digit = num %10
        rev= rev*10+digit
        num =num//10
    if rev==temp:
        print("Palindrome")    
    else:
        print("Not Palindrome")    
    i=i+1        

#22. WAP to find highest digit from given number
num = int(input("enter the number:"))
highest =0
while num >0:
    digit = num%10
    if digit>highest:
        highest= digit
    num=num//10
print(highest)        

#23. WAP to find the lowest digit from given number
num = int(input("Enter the number:"))
lowest = 9
while num >0:
    digit = num%10
    if digit < lowest:
        lowest = digit
    num =num//10    

print(lowest)    

#24.WAP to find second highest digit in given number
num = int(input("enter the number:"))
sec_high =  0
high = 0
while num >0:
    digit = num%10
    if digit>high:
        sec_high= high
        high = digit
    elif digit > sec_high and digit != high:
        sec_high== digit
    num =num//10

print("Highest number:",high)           
print("Second Highest",sec_high)

#25.WAP to find second lowest digit in given number
num = int(input("Enter the number:"))
lowest= float('inf')
sec_low= float('inf')

if num == 0:
    lowest = 0

while num >0:
    digit = num %10
    if digit < lowest:
        sec_low = lowest
        lowest = digit
    elif digit < sec_low and digit != lowest:
        sec_low=lowest
    num = num//10

print("Second lowest is",sec_low)        

#WAP to pind 3rd highest digit in number
num = int(input("Enter the number:"))
high = float('-inf')
sec_high = float('-inf')
thr_high = float('-inf')
while num >0:
    digit = num % 10 
    if digit > high:
        thr_high = sec_high
        sec_high = high
        high = digit
    elif digit > sec_high and digit != high:
        thr_high = sec_high
        sec_high = digit
    elif digit >thr_high and digit != sec_high and digit != high:
        thr_high = digit
    num = num // 10
print("Third highest is",thr_high)
print("Second highest is",sec_high)
print("Highest is", high)

#26. WAP to find sum of digit is even or odd
num = int(input("Enter the number:"))
even_sum = 0
odd_sum = 0
while num >0:
    digit = num % 10
    if digit % 2 ==0:
        even_sum = even_sum + digit
    else:
        odd_sum = odd_sum + digit  
    num = num // 10

print("Sum of even digit is:",even_sum)
print("sum of odd digit is :",odd_sum)      

# 27.WAP to find the sum of digit is even or odd
num = int(input("Enter the number:"))
temp = num
sum = 0
while num >0:
    digit = num % 10
    sum = sum + digit
    num = num // 10

if sum % 2 == 0:
    print(f"Sum of {temp} is {sum} and it is even")    
else:
    print(f'Sum of {temp} is {sum} and it is odd')    

# 28.WAP to check the givien number is armstrong number or not
num = int(input("Enter the number:"))
temp = num
length = len(str(num))
sum_cube = 0
while num >0:
    digit = num % 10
    sum_cube = sum_cube + digit**length
    num = num // 10
if sum_cube == temp:
    print(f'{temp} is an armstrong number!')    
else :
    print(f'{temp} is not an armstrong number')    

# 29 WAP to find armstrong number from 100 to 100000
num = 100
while num <= 10000:
    temp = num
    length = len(str(num))
    sum = 0
    while temp > 0 :
        digit = temp % 10
        sum = sum + digit **length
        temp = temp // 10
    if num == sum:
        print(f"{num} is an armstrong number")    

    num = num+1    

# 30. WAP the given num is prime or not
num = int(input("Enter the number:")) 
if num == 1:
    print(f"{num} is  prime number")
elif num < 0 :
    print("Enter the number greater then zero")
else:
    count = 0
    i = 1
    while i <=num:
        if num % i ==0:
            count = count +1
        i = i + 1    
    if count == 2:
        print(f'{num} is an prime number!')    

    else:
        print(f'{num} is not an prime number')    

# 31.WAP to print prime numebers from 1-30
num = 1
while num <= 30:
    i = 1
    count = 0
    while i <= num:
        if num % i == 0:
            count = count + 1
        i = i +1
    if count == 2:
        print(f'{num} is an prime number')
    num = num +1       

# 32. WAP to find the given number is strong or not
num = 145
temp = num
total = 0
while num > 0:
    digit = num % 10
    fact = 1
    i = 1
    while i <= digit:
        fact = fact * i
        i = i +1
    total = total + fact    
    num = num//10
if total == temp:
    print(f"{temp} is an strong number")    
else:
    print(f'{temp} is not an strong number') 
#             ============ OR ==================
import math
num = 145
temp = num
total = 0
while num > 0:
    digit = num %10
    total = total + math.factorial(digit)
    num = num // 10
if total == temp:
    print(f"{temp} is an strong number")    
else:
    print(f'{temp} is not an strong number')   

    # 33. WAP to find the strong number from 100 - 100000
num = 100
while num <= 100000:
    temp = num
    total = 0
    while temp>0:
        digit = temp % 10
        fact = 1
        i = 1
        while i <= digit:
            fact = fact * i
            i = i + 1
        total = total + fact
        temp = temp // 10       
    if total == num:
          print(f"{num} is an strong number")       
    num = num + 1       
  
# 34.WAP to find the given number is perfect number or not
# ex: 6--> divisor(1,2,3,6)
#   6--> 1+2+3 = 6
num = 6
sum = 0
i = 1
while i < num:
    if num %i == 0:
        sum = sum + i
    i = i+1

if sum == num: 
    print(f'{num} is an perfect number')

else:
    print(f"{num} is not an perfect number")    

# 35. WAP to find the given number is spy number or not
# 1124 ==> 1+1+2+4 = 8
# 1124 ==> 1*1*2*4 = 8

num= 1124
sum= 0
product = 1
temp = num
while num >0:
    digit = num%10
    sum = sum + digit
    product = product * digit
    num = num // 10
if sum == product:
    print(f"{temp} is an spy number")    
else:
    print(f"{temp} is not an spy number")    

# 36.WAP to check the given number is neon number or not
# 9 --> 9^2 = 81 --> 8+1= 9
num = int(input("Enter the number:"))
sq = num*num
sum = 0
while sq>0:
    digit = sq %10
    sum = sum +digit
    sq = sq//10
if num ==sum:
    print(f'{num} is an neon number')    
else:
    print(f'{num} is not an neon number')
    
# 37. WAP to check the given number happy number or not
# 19==> 1^2 + 9^1==>1+81=82
# 82==> 8^2 + 2^2 ==> 64+4 = 100
# 100 => 1^2+ 0+ 0 ==> 1
num = 19
temp = num
while num !=1 and num !=4:
    total= 0
    while num > 0:
        digit = num % 10
        total = total + digit* digit
        num =num//10
    num = total
if num == 1:
    print(f'{temp} is an happy number')       
else:
    print(f'{temp} is not an happy number')

# 38. WAP to print happy number from1 to 100
num = 1
while num <= 100:
    original = num
    temp = num
    while temp != 1 and temp !=4:
        total = 0
        while temp >0:
             digit = temp % 10
             total = total+digit*digit
             temp = temp //10
        temp = total
    if temp == 1:
        print(original)
    num = num +1           

# 39.WAP to check the given number is magic number or not
#1729--> 1+7+2+9==>19
#        19==> 1+9==>10
#        10 ==> 1+0 ==>1
num = 1729
temp = num 
while num>9:
    total = 0
    while num >0:
        digit = num %10
        total = total+digit
        num = num // 10
    num = total
if num == 1:
    print("magic number")        
else:
    print("not magic")


# 40. WAP to print charactor from given string using while loop
data = "Python"
i = 0
while i<len(data):
    print(data[i])
    i =  i+1

# 41. WAP to find the ASCII value of alla charactor form given string
data = "python"
i = 0
while i < len(data):
    print(f'{data[i]} =',ord(data[i]))
    i=i+1 

# 42.WAP to print owvels from given sting
data = "education"
i = 0
while i < len(data):
    if data[i] in 'aeiouARIOU':
        print(data[i])
    i = i + 1    

# 43. WAP to print consonents in given string
data = "education"
i = 0
while i < len(data):
    if data[i] not in 'aeiouAEIOU':
        print(data[i])
    i=i+1    

# 44. WAP to find the length of string without using len function
data = "Education"
i= 0
count =0
while i <len(data):
    count = count+1
    i=i+1
print(f' Length of education is :{count}')    

# 45. WAP to find the number of vowel in the given string
data = "education"
i= 0
count= 0
while i < len(data):
    if data[i] in 'AEIOUaeiou':
        count+=1
    i+=1
print(f'number of vowel prasent in {data} is:',count)

#46. WAP to uppercase charactor in given string
data = "PyThON"
i = 0
while i < len(data):
    if data[i] > 'A' and data[i]<'Z':
        print(data[i])
    i =i+1     

#47.WAP to saperate the uppercase, lowercase, digit ,special charactor from given string
data = "I Love Python123@879.com"
upper = ' '
lower = ' '
digit = ' '
special = ' '
space = 0
i = 0
while i < len(data):
    if data[i] > 'A' and data[i]<'Z':
        upper = upper + data[i]
    elif data[i] > 'a' and data[i] < 'z':
        lower = lower + data[i]
    elif data[i] >'1' and data[i] < '9':
        digit = digit + data[i]    
    elif data[i] == ' ':
        space = space+1   
    else:
        special = special + data[i]            
    i =i + 1    
print(data)    
print(f'Upper case charactor are:{upper}')    
print(f'Lower case charactor are:{lower}')
print(f'Digit charactor are:{digit}')
print(f'Special charactor are:{special}')
print(f'Spaces are:{space}')

# 48.WAP to conver string charactor into uppercase
data ="python"
update_date = ''
i = 0
while i < len(data):
    if data[i] >='a' and data[i]<='z':
        update_date += chr(ord(data[i])-32)
    i = i+1
print(f'Updated data is :{update_date}')        

#49.WAP to conver sting uppercase into lowercase and lowercase into uppercase
data = "PytHoN"
update =' '
i= 0
while i <len(data):
    if data[i]>='A' and data[i]<='Z':
        update= update + chr(ord(data[i])+32)
    elif data[i]>='a' and data[i]<='z':
        update =update + chr(ord(data[i])-32)   
    i+=1
print(update)        

#50. WAP to print charactor at even index
data = "Pthon"
i= 0
while i <len(data):
    if i %2==0:
        print(data[i])
    i=i+1

# 51. WAP to print charactor ata odd indexing
data = "Education"
i = 0
while i< len(data):
    if i % 2 != 0:
        print(data[i])
    i=i+1    

# 52. WAP to remove space between string
data = "I Love Python"
i = 0
result = " "
while i < len(data):
    if data[i] != ' ':
        result = result+data[i]
    i=i+1
print(result)     
