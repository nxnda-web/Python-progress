while True:
    mark = int(input("enter the mark scored(0 - 100): "))
    if 0 <= mark <= 100:
        x = "Fail" if mark <= 50 else "grade A" if 90 < mark <=100 else "grade B" if 80 < mark <= 90 else "grade C" if 70 < mark <= 80 else "grade D" if 60 < mark <= 70 else "grade E" if 50 < mark <= 60 else "fail"
        print(x)
    else: print ("invalid mark")