n = int(input("Enter the number of rows: "))

for i in range(n):
    for j in range(i+1):
     print(" ",end="")
    for i in range(1,n-i+1):
     print(i,end=" ")
    print()