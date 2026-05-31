#task
while True:
    account=int(input("enter the amount"))
    card=input("insert the card")
    pwd=1234
    print("Welcome Anand")
    if card=="c":
        password=int(input("enter the pwd:"))
        if password==pwd:
            n=int(input(('''Options: 1.Bal Enq
                                   2.With draw''')))
            if n==1:
                print("acc bal is",account)
            elif n==2:
                withdraw=int(input("enter the amount"))
                print(withdraw)
                balance=account-withdraw
                print("rem acc bal is",balance)
            else:
                print("Invalid option")
        else:
            print("incorrect pwd")
    else:
        print("Invalid")

    
