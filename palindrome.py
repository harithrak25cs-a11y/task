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