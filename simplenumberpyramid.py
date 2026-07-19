row = 7

for i in range(1 , row + 1):
    for j in range(row - i):
        print(" ", end="")
    for j in range(1, i+1):
        print(j, end=" ")
    
    print()