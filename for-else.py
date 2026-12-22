i = input("Enter a number:")

for x in range (2, int(i)-1):
    if int(i) % x == 0:
        print(f"{i} is not a prime number.")
        break
else:
    print(f"{i} is a prime number.")