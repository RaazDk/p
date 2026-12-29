i = input("Enter a number")
o = input("Enter another number")

try:
    r = int(i) / int (o)
    print ("The result :", r)
except ZeroDivisionError as e:
    print("You tried do divide by zero")
except ValueError as f:
    print("Did not provide valid value")
