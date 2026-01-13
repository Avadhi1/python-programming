
a = float(input("Enter first value: "))
b = float(input("Enter second value: "))
c = float(input("Enter third value: "))


largest = a
smallest = a

if b > largest:
    largest = b
if c > largest:
    largest = c

if b < smallest:
    smallest = b
if c < smallest:
    smallest = c


print("Largest value is:", largest)
print("Smallest value is:", smallest)
