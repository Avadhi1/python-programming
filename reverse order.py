s = input("Enter a string: ")

# Forward order
i = 0
while i < len(s):
    print(s[i], end=" ")
    i += 1

print()

# Reverse order
i = len(s) - 1
while i >= 0:
    print(s[i], end=" ")
    i -= 1
