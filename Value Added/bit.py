n = int(input("Enter no.: "))
pos = int(input("Enter position: "))
bit = int(input("Enter the bit: "))

if bit == 1:
    n = n | (1 << pos)
    print(n)
elif bit == 0:
    n = n & ~(1 << pos)
    print(n)
else:
    print("Invalid bit")
