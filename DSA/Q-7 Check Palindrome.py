numm = int(input("Enter number: "))
num = numm
pali = 0
while num > 0:
    digit = num % 10
    pali = (pali * 10) + digit
    num = num // 10
if numm == pali:
    print(f"{numm} is palindrome")
else:
    print(f"{numm} is not palindrome")
