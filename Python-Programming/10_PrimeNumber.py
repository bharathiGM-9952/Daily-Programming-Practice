number = int(input("Enter a number: "))
count = 0

for i in range(1, number + 1):
    if number % i == 0:
        count += 1

if number > 1 and count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")