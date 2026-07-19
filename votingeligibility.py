while True:
    age = int(input("enter the age: "))

    if age >= 18:
    
        id = input("do you have voter id(yes/no): ")
        if id == "yes" :
            print("you are eligible")
        elif id == "no" :
            print("you are not eligible")
        else: print("only yes or no")
    else: print("you are not eligible")
    
