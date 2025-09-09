#atm and calculator
balance=1000.0
def atm_menu():
    global balance   #global is used to store the balance and we can modify it
    while True:
        print("\n---ATM MENU---")
        print("1.Check Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Calculator")
        print("5.Exit")
        choice=input("Enter your choice:")
        if choice=='1':
            print(f"your balance is:{balance:2f}")   # 2f is used to show your balance in decimal
        elif choice=='2':
            amt=float(input("enter deposit amt:"))
            if amt>0:
                balance+=amt
                print(f"{amt:2f} deposited successfully!")
            else:
                print("invalid amt!")
        elif choice=='3':
            amt=float(input("enter withdrawal amt: "))
            if 0<amt<=balance:
                balance-=amt
                print(f"{amt:2f} withdrawn successfully!")
            else:
                print("Insufficient balance or invalid amt!")
        elif choice=='4':
            calculator_menu()
        elif choice=='5':
            print("Thank you for using ATM!")
            break
        else:
            print("invalid choice!please try again!")
def calculator_menu():
    while True:
        print("\n--CALCULATOR MENU---")
        print("1.Addition")
        print("2.Subtraction")
        print("3.multiplication")
        print("4.division")
        print("5.Back to ATM menu")
        choice =input("Enter your choice: ")
        if choice in ['1','2','3','4']:
            num1=float(input("enter first num: "))
            num2=float(input("enter second num: "))
            if choice=='1':
                print(f"result:{num1+num2}")
            elif choice =='2':
                print(f"result:{num1-num2}")
            elif choice =='3':
                print(f"result:{num1*num2}")
            elif choice == '4':
                if num2!=0:
                    print(f"result:{num1/num2}")
                else:
                    print("error:division by zero!")
        elif choice=='5':
            break
        else:
            print("Invalid choice! try again")
atm_menu()