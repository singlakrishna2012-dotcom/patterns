num = 1
rows = int(input("Enter the number of rows: "))
for num in range(1, rows + 1):
    for j in range(1, num + 1):
        print(num +1, end=" ")
    print()