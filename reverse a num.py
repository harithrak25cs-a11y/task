num = int(input("Enter a number"))
a=0
while(num>0):
    r=num%10
    a=(a*10)+r
    num=num//10
print("The reverse of the number is:",a)