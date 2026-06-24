r = int(input("Enter the number of rows :     "))
num = 1
spaces = r - 1
if r % 2 == 0:
   half = r / 2
else:
    half = r//2 + 1
print("Diamond pattern:")
for i in range (1, r + 1):
    for s in range (spaces):
        print(end = " ")
        spaces -= 1
    for j in range(2*i - 1):
        print( num, end = str(num))
    print()
spaces = 1
for i in range (1, r):
    for j in range (1, spaces + 1):
        print(end = "")
    spaces += 1
    num = 1
    for j in range (1, 2*(half - i)):
        print(end = str(num))
        num += 1
    print()