
print("----Calculator----")
while True:
    a = int(input("enter the value for a: "))
    b = int(input("enter the value for b: "))

    op = input("Enter the arithmetic operation (add,sub,mul,div): ")

    if op == "add":
        print("a + b = ", a + b)
        
    elif op == "sub" :
        print("a - b = ", a - b)

    elif op == "mul":
        print("a * b = ", a * b)
        
    elif op == "div":
        print("a / b = ", a / b)

    else: print("invalid operation")
    