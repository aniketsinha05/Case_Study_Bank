accDict={123456:[123456,1000],654321:[654321,2000]}
# print(accDict)
def starters():
    print('''
    |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
    |||||||||||||||||||||||		    WELCOME TO		        |||||||||||||||||||||||
    |||||||||||||||			        THE ARS PVT.		           	|||||||||||||||
    ||||||||			            LTD. BANK			                   	|||||||
    ||||||||								                                |||||||
    |||||||||||||||		    Hope you have a great time!	           	|||||||||||||||
    |||||||||||||||||||||||			ENJOY BANKING!          |||||||||||||||||||||||
    |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||   
    ''')
def starters2():
    print('''
    |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
    |||||||||||||||||||||||		    WELCOME TO		        |||||||||||||||||||||||
    |||||||||||||||			        THE ARS PVT.		           	|||||||||||||||
    ||||||||			          LTD. BANK	MENU 2		                   	|||||||
    ||||||||								                                |||||||
    |||||||||||||||		    Hope you have a great time!	           	|||||||||||||||
    |||||||||||||||||||||||			ENJOY BANKING!          |||||||||||||||||||||||
    |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||   
    ''')
def enders():
    print('''
    |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
    ||||||||||||||||||||||| 	Thank you for banking       |||||||||||||||||||||||
    |||||||||||||||			        with ARS PVT.		           	|||||||||||||||
    ||||||||			              LTD. BANK	      	                   	|||||||
    ||||||||								                                |||||||
    |||||||||||||||		    Hope you have a great time!	           	|||||||||||||||
    |||||||||||||||||||||||			ENJOY BANKING!          |||||||||||||||||||||||
    |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||   
    ''')
def exitAcc():
    enders()
    exit

def createAcc():
    while(True):
        try:
            userNumber=int(input("Please Enter an A/C Number:"))
            pin=int(input("Please Enter the pin for your A/C Number:"))
            break
        except:
            print("Please enter Numeric A/C Number and Pin")
    accDict[userNumber]=[pin,0]
    print("Account Successfully Created!")
    menu1()

def deposit(number):
    while(True):
        try:
            amount=int(input("Please enter the amount u want to Deposit:"))
            break
        except:
            print("Please enter numeric amount")
    accDict[number][1]+=amount
    print("New Balance:",accDict[number][1])
    menu2()
    return

def withdraw(number):
    while(True):
        try:
            amount=int(input("Please enter the amount u want to Withdraw:"))
            break
        except:
            print("Please enter numeric amount")    
    if(amount>accDict[number][1]):
        print("Not Enough Balance, Redirected to Menu")
        menu1()
        return
    else:
        accDict[number][1]-=amount
        print("New Balance:",accDict[number][1])
        menu2()
        return

def checkBalance(number):
    print("The Balance in the A/C is:",accDict[number][1])
    print("Redirecting to Menu 1")
    menu2()
    return

def menu2(number):
    starters2()
    while(True):
        try:
            chooser=int(input("Please choose one of the options:\nPress 1 for Deposit\nPress 2 for Withdrawal\nPress 3 for Checking Balance\nPress 4 to Exit\n"))
            break
        except:
            print("Please enter a number")
    if(chooser==1):
        deposit(number)
    elif(chooser==2):
        withdraw(number)
    elif(chooser==3):
        checkBalance(number)
    elif(chooser==4):
        exit
    else:
        print("Please enter a number from the given options:")

def accno():
    while(True):
        try:
            number=int(input("Please Enter the Account Number:"))
            pin=int(input("Please Enter your Pin:"))
            break
        except:
            print("Please Enter the A/C No. and Pin in Numbers")
    if(number in accDict and pin==accDict[number][0]):
        menu2(number)
    else:
        print("Account Does not exists, Choose from the following:")
        options=int(input("Enter 1 for going to Menu and 2 for Creating New Account:"))
        if(options==1):
            menu1()
            return
        else:
            createAcc()
            return

def menu1():
    starters()
    num=0
    while(True):
        try: 
            num=int(input("Enter A/C Number: Press 1\nCreate A/C: Press2\nExit: Press 3\n"))
            break
        except:
            print("Please enter a number")
    if(num==1):
        accno()
    elif(num==2):
        createAcc()
    elif(num==3):
        exitAcc()
        exit
    else:
        print("Please enter the numbers from the given options!")
        menu1()
        return

menu1()
