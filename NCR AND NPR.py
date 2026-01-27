import math

n = int(input("Enter n: "))
r = int(input("Enter r: "))

nPr = math.perm(n, r)
nCr = math.comb(n, r)

print(f"{n}P{r} = {nPr}")
print(f"{n}C{r} = {nCr}")
