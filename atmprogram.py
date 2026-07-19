card1 = 1234
card2 = 2345
card3 = 5678

Avcard1 = 20000
Avcard2 = 50000
Avcard3 = 10000

while True :
    card = int(input("enter the card no. to proceed further(1,2,3):"))
    if card == 1 :
        
        password = int(input("enter the password: "))
        
        if password == card1 :
            print("Availabe amt= ", Avcard1 )
            amt = int(input("Enter the amount needed: "))
           
            if 0 < amt < Avcard1 :
                print("Collect the amt")
           
            elif amt > Avcard1 :
                print("insuffcient balance")
       
        else: print("incorrect password")
    
    elif card == 2 :
        
        password = int(input("enter the password: "))
        
        if password == card2 :
            print("Availabe amt= ", Avcard2 )
            amt = int(input("Enter the amount needed: "))
           
            if 0 < amt < Avcard2 :
                print("Collect the amt")
           
            elif amt > Avcard2 :
                print("insuffcient balance")
       
        else: print("incorrect password")
    
    if card == 3 :
        
        password = int(input("enter the password: "))
        
        if password == card3 :
            print("Availabe amt= ", Avcard3 )
            amt = int(input("Enter the amount needed: "))
           
            if 0 < amt < Avcard3 :
                print("Collect the amt")
           
            elif amt > Avcard3 :
                print("insuffcient balance")
       
        else: print("incorrect password")
        
    else: print("only card = 1, 2 and 3 are accepted here")
    