print("--Age Calculator--")

by = int(input("enter your birth year: "))
bm = int(input("Enter the month in int: "))
cy = int(input("Enter the year you are in: "))
cm = int(input("Enter the month in int: "))

years = cy - by - 1
if (12 >= bm > 0) & (12 >= cm > 0):
    if bm > cm : 
        month = bm - cm
        print(f"you are {years} years and {month} months old ")
    elif cm > bm :
        month = cm - bm 
        print(f"you are {years} years and {month} months old ")
    else:print("invalid month")
