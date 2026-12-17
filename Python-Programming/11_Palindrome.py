number = int(input("Enter a number: "))
original = number
reverse = 0

while number > 0:
    remainder = number % 10
    reverse = reverse * 10 + remainder
    number = number // 10

if original >= 0 and original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")