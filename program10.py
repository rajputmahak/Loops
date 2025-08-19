A = int(input("Enter A: "))
original = A
rev = 0

while A > 0:
    digit = A % 10
    rev = rev * 10 + digit
    A //= 10

if rev == original:
    print("Yes")
else:
    print("No")

