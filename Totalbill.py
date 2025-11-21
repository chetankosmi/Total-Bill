import sys

if len(sys.argv) == 3:
    qty = sys.argv[1]
    price = sys.argv[2]
else:
    qty = "2"
    price = "30"

q = 0
for ch in qty:
    q = q * 10 + (ord(ch) - 48)

p = 0
for ch in price:
    p = p * 10 + (ord(ch) - 48)

total = q * p

print("Quantity:", qty)
print("Price:", price)
print("Total Bill:", total)