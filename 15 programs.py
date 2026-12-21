'''
#Find the biggest of three numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print(f"Biggest number is {a}")
elif b >= a and b >= c:
    print(f"Biggest number is {b}")
else:
    print(f"Biggest number is {c}")
'''
'''
#Count the number of digits in a number.
num = int(input("Enter a number: "))

num = abs(num)

if num == 0:
    count = 1
else:
    count = 0
    while num > 0:
        num = num // 10
        count += 1

print(f"Number of digits: {count}")
'''
'''
#Check whether a number is divisible by both 5 and 11.
num = int(input("Enter a number: "))

if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by both 5 and 11")
else:
    print(f"{num} is not divisible by both 5 and 11")
'''
'''
#Print all even numbers from 1 to 100.
for i in range(2,101,2):
    print(i)
'''
'''
#Find the factorial of a number.

num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not possible for negative numbers")
else:
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print(f"Factorial of {num} is {fact}")
'''
'''
#Print the Fibonacci series.
n = int(input("Enter number of terms: "))
a = 0
b = 1
for i in range(n):
    print(a, end=" ")

    c = a + b
    a = b
    b = c
'''
'''
 #Check whether a year is a leap year.
year = int(input("Enter a year: "))

if year % 400 == 0:
    print(f"{year} is a leap year")
elif year % 100 == 0:
    print(f"{year} is not a leap year")
elif year % 4 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
'''
'''
#Print the multiplication table of a number.
num=int(input("enter a number:"))
for i in range(1,11):
    print(i,"*",num,"=",i*num)
               
'''
'''
#Check whether a number is positive, negative or zero.
num = int(input("Enter a number: "))

if num > 0:
    print(f"{num} is positive")
elif num < 0:
    print(f"{num} is negative")
else:
    print(f"{num} is zero")

    
'''
'''
#Check whether a number is a palindrome.
n = int(input("Enter a number: "))
word = n
a = 0

while word > 0:
    r = word % 10
    a = a * 10 + r
    word = word // 10

if a == n:
    print("palindrome")
else:
    print("not palindrome")
'''
'''
#Check whether a number is prime.
num = int(input("Enter a number: "))

if num <= 1:
    print(f"{num} is not a prime number")
else:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is not a prime number")
            break
    else:
        print(f"{num} is a prime number")
'''
'''
#Reverse a two-digit number.
num = int(input("Enter a two-digit number: "))

if 10 <= num <= 99:
    reverse = (num % 10) * 10 + (num // 10)
    print(f"Reversed number: {reverse}")
else:
    print("Please enter a valid two-digit positive number")
'''
'''
#Find the smallest of three numbers.
number1 = int(input("enter a num1:"))
number2 = int(input("enter a num2:"))
number3 = int(input("enter a num3:"))
print("smallest num is ",min(number1,number2,number3))
print("largest num is ",max(number1,number2,number3))
'''
'''
# Find the sum of digits of a number.
num = int(input("Enter a number: "))

num = abs(num)
sum = 0

while num > 0:
    digit = num % 10
    sum = sum + digit
    num = num // 10

print(f"Sum of digits: {sum}")
'''
'''
#sum of digits of num
n = int(input("enter a number:"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)
'''
