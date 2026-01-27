n = int(input("Enter a number: "))

# Prime: Only divisible by 1 and itself
is_prime = n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))

# Perfect: Sum of proper divisors equals the number
is_perfect = sum(i for i in range(1, n) if n % i == 0) == n

# Armstrong: Sum of cubes of digits equals the number (for 3 digits)
is_armstrong = sum(int(d)**len(str(n)) for d in str(n)) == n

# Palindrome: Reads same forward and backward
is_palindrome = str(n) == str(n)[::-1]

# Automorphic: Square ends with the number itself (e.g., 25^2 = 625)
is_automorphic = str(n**2).endswith(str(n))

print(f"Prime: {is_prime}\nPerfect: {is_perfect}\nArmstrong: {is_armstrong}\nPalindrome: {is_palindrome}\nAutomorphic: {is_automorphic}")
