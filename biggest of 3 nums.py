num1 = int(input("Enter num 1:"))
num2 = int(input("Enter num 2:"))
num3 = int(input("Enter num 3:"))
if num1>num3 and num1>num2:
    print(f"{num1} num1 is greater than {num2} num2 and {num3} num3" )
elif num2>num3:
    print(f"{num2} num2 is bigger")
else:
    print(f"{num3} num3 is bigger")
