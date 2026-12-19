'''
#Find the biggest of three numbers.
num1 = int(input("Enter num 1:"))
num2 = int(input("Enter num 2:"))
num3 = int(input("Enter num 3:"))
if num1>num3 and num1>num2:
    print(f"{num1} num1 is greater than {num2} num2 and {num3} num3" )
elif num2>num3:
    print(f"{num2} num2 is bigger")
else:
    print(f"{num3} num3 is bigger")
'''
'''
#Count the number of digits in a number.
n = eval(input("enter a number:"))
count = 0
while n>0:
    count=count+1
    n=n//10
print(count)
'''
'''
#Check whether a number is divisible by both 5 and 11.
number = int(input("Enter a num:"))
if number%5==0 and number%11:
    print("it is divisible")
else:
    print("it is not divisible")
'''
'''
#Print all even numbers from 1 to 100.
for i in range(2,101,2):
    print(i)
'''
'''
#Find the factorial of a number.

num = int(input("enter a number:"))
fact=1
for i in range(1,num+1):
    fact=fact*i
    print("The factorial of",num,"is:",fact)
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
year = int(input("enter a year"))
if year%4==0:
    print("leap year")
else:
    print("non leap year")
'''
'''
#Print the multiplication table of a number.
num=int(input("enter a number:"))
for i in range(1,11):
    print(i,"*",num,"=",i*num)
               
'''
'''
#Check whether a number is positive, negative or zero.
num = int(input("enter a number"))
if num>0:
    print(f"number is postive", {num})
elif num<0:
    print(f"number is negative ",{num})
else:
    print(f"num is zero",{num})

    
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
count =0
for i in range(1,num+1):
    if(num%i==0):
        count=count+1
if(count==2):
    print(num,"is a prime number")
else:
    print(num,"is not a prime number")
'''
'''
#Reverse a two-digit number.
num = int(input("Enter a number"))
a=0
while(num>0):
    r=num%10
    a=(a*10)+r
    num=num//10
print("The reverse of the number is:",a)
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
n = int(input("Enter N: "))
total = 0
for i in range(1, n + 1):
    total += i
    print("Sum:", total)
'''
'''
#sum of digits of num
n = int(input("enter a number:"))
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)
'''