# Rightmost set bit position (1-based)

n = int(input("Enter a number: "))

if n == 0:
    print("No set bit found (number is 0)")
else:
    pos = 1
    while (n & 1) == 0:   # jab tak last bit 0 hai shift karte raho
        n = n >> 1
        pos += 1
    print("Rightmost set bit position:", pos)
