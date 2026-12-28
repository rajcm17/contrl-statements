# Q1. Generate num from 1 to 4 using while loop
# num = 4
# i = 1
# while i <= num:
#     print(i,end=" ")
#     i+=1

# Q2. To print num 5 to 1
# num = 1
# i = 5
# while i >= num:
#     print(i,end=" ")
#     i-=1

# Q3.Print sting 3 times
# i = 1
# while i<=3:
#     print("Hello Python", end=" ")
#     i+=1

# Q4. print even number 1 to 10
# i =1
# while i<=10:
#     if i%2==0:
#         print(i,end=" ")
#     i+=1    

# Q5. print odd from 1 to 10
# i =1
# while i <= 10:
#     if i %2 !=0:
#         print(i,end=" ")
#     i+=1    

# i = 1
# while i <= 10:
#     print(i,end=" ")
#     i+=2

# Q6. print table using while
# num =int(input("Enter the number:"))
# i = 1
# while i <= 10:
#     print(f'{num} X {i} = {num*i}')
#     i+=1

# Q7. find sum of  first 5 number
# sum = 0
# i = 1
# while i <= 5:
#     sum+=i
#     i+=1
# print(sum)        

# Q8. Factorial of number
# num = int(input("Enter the number:"))
# factorial = 1
# i=1
# while i <= num:
#     factorial*=i
#     i+=1
# print(factorial)    

# Q9. find the sum of even number 1 to 10
# i = 1
# total = 0
# while i<=10:
#     if i%2==0:
#         total+=i
#     i+=1    
# print(total)

# Q10. find the product odd number
# i = 1
# product =1
# while i<=10:
#     if i%2 != 0:
#         product*=i
#     i+=1
# print(product)        

# Q11. find sum and product of even and odd number
# even_sum = 0
# even_prod = 1
# odd_sum = 0
# odd_prod =1

# i = 1
# while i<=10:
#     if i%2==0:
#         even_sum+=i
#         even_prod*=i
#     else:
#         odd_sum+=i    
#         odd_prod*=i
#     i+=1    

# print("sum of even number is:",even_sum)
# print("product of even number is:",even_prod)
# print("Sum of Odd numbers:",odd_sum)
# print("Product of number:",odd_prod)    

# Q12.
# num = 45987
# count = 0
# while num>0:
#     count+=1
#     num//=10
# print(count)    

# Q13.
# num = 45987
# count = 0
# while num>0:
#     digit =num %10
#     if digit%2==0:
#         count+=1
#     num//=10
# print(count)    

# Q14.
# num = 45987
# total=0
# while num>0:
#     digit = num % 10
#     if digit %2==0:
#         total+=digit
#     num//=10
# print(total)       

#Q15.
# num =45987
# total = 1
# while num >0:
#     digit = num %10
#     if digit %2 !=0:
#         total*=digit
#     num//=10    
# print(total)

# Q16.
# num =45987
# even_sum = 0
# even_prod = 1
# odd_sum = 0
# odd_prod = 1

# while num>0:
#     digit = num%10
#     if digit %2 ==0:
#         even_sum+=digit
#         even_prod*=digit
#     else:
#         odd_sum +=digit    
#         odd_prod *=digit
#     num//=10    

# print("Sum of even digit:",even_sum)
# print("product of even digit:",even_prod)
# print("sum of odd number:",odd_sum)
# print("Product of odd number:",odd_prod)

# Q17.
# num = 123
# rev =0
# while num>0:
#     digit= num%10
#     rev = rev *10 +digit
#     num//=10
# print(rev)    

# Q18. Palindrome using while loop
# num =121
# rev = 0
# temp = num
# while num >0:
#     digit = num%10
#     rev =rev * 10 + digit
#     num//=10
# if temp == rev:
#     print("Palindrome")
# else:
#      Print("Not Palindrome")

# Q19.
# numbers = [124,121,191,148,189]
# i = 0
# while i < len(numbers):
#     num = numbers[i]
#     temp = num
#     rev = 0
#     while num>0:
#         digit = num % 10
#         rev= rev * 10 + digit
#         num//=10
#     i+=1
#     if temp == rev:
#         print(f'{temp} is an Palindrome')    

# Q20.
# num = 45987
# highest = 0 
# while num >0:
#     digit = num %10
#     if digit>highest:
#         highest=digit
#     num=num//10 
# print(highest)

#Q21.
# num = 45987
# lowest =9
# while num>0:
#     digit = num%10
#     if digit<lowest:
#         lowest = digit
#     num//=10
# print(lowest)        

# Q22.
# num = 598
# highest =0
# second_highest = 0
# while num > 0:
#     digit = num %10
#     if digit > highest:
#         second_highest = highest
#         highest = digit
#     elif digit >second_highest and digit!=highest:
#         second_highest=digit
#     num = num//10
# print(f'{highest}is an highest digit')
# print(f'{second_highest} is second highest')        

# Q23.
# num = 5943
# lowest= 9
# second_lowest = 9
# while num >0:
#     digit = num %10
#     if digit<lowest:
#         second_lowest = lowest
#         lowest = digit
#     elif digit < second_lowest and digit !=lowest:
#         second_lowest = digit    
#     num = num//10
# print(f'{second_lowest} is second lowest')

# Q24. find 3rd hihest digit
# num = 5943
# highest=0
# second_highest =0
# third_highest =0
# while num >0:
#     digit = num %10
#     if digit < highest:
#         third_highest = second_highest
#         second_highest =highest
#         highest = digit
#     elif digit > second_highest and digit != highest:
#         third_highest =second_highest
#         second_highest = digit
#     elif digit > third_highest and digit != second_highest and digit!=highest:
#         second_highest=digit
#     num = num//10        
# print(third_highest)

# Q25. 
# num = 1234
# sum_digit = 0
# while num >0:
#     digit = num % 10
#     sum_digit = sum_digit+digit
#     num = num//10

# if sum_digit %2 ==0:
#     print("sum of digit is even")
# else:
#     print("sum of digit is odd")

# Q26.
# num = 153
# temp = num
# length = len(str(num))
# sum_cubes= 0

# while num > 0:
#     digit = num % 10 
#     sum_cubes = sum_cubes +digit**length
#     num = num //10

# if temp == sum_cubes:
#     print(f'{temp} is an armstrong number')
# else:
#     print("not armstrong number")

# Q27
# num = 5
# i = 1
# count = 0
# while i<=num:
#     if num %i ==0:
#         count = count+1
#     i+=1    
# if count == 2:
#     print(f'{num} is an prime number')
# else:
#     print(f'{num} not an prime number')        

# num = 1
# while num<=30:
#     i =1
#     count =0
#     while i <= num:
#         if num %i ==0:
#             count = count+1
#         i=i+1
#     if count == 2:
#         print(num)
#     num =num +1