#'''anonymus functions are namesless functions and we use keyword called as "LAMBDA" to create anonymous function'''
'''x=5
def sum():
    b=2*x+5
    print(b)
sum()'''
#SYNTAX
#A=LAMBDA ARG:EXPR
'''a=lambda x:2*x+5
print(a(5))
a=int(input())
b=lambda x:2*x+5
print(b(a))'''
'''a="codegnan"
b=lambda a:a.upper()
print(b(a))

a="python course"
b=lambda a:a.title()
print(b(a))
'''
'''a=int(input())
for i in range(1,21):
    print(a,"x",i,"=",i*a)'''
'''a=int(input())
b=int(input())
c=lambda a,b:a*b
print(c(a,b))

a=input()
b=input()
c=lambda a,b:a+b
print(c(a,b))
a=input()
b=input()
c=lambda a,b:a+b.title()
print(c(a,b))'''
'''a,b=[i for i in input("enyter names:") .split(",")]
c=lambda a,b:a+b
print(c(a,b))'''

'''a,b=input("enyter names:") .split(",")
c=lambda a,b:a+b
print(c(a,b))'''

'''a=[2,8,10,13,15,20]
for i in a:
    if i%2==0:
        print(i)'''
'''a=[2,8,10,13,15,20]
b=list(filter(lambda a:a%2==0,a))
print(b)'''
'''a=[2,8,10,13,15,20]
b=set(filter(lambda a:a%2==0,a))
print(b)'''
'''a={}
print(type(a))'''
'''a=[[],(),set(),{},"",None,4,5.6,"hy",2+3j,True,False]
b=list(filter(None,a))
print(b)'''

#'''MAP()-> EACH OBJECT FROM A COLLECTION AND FORMS A NEW COLLECTION
'''a=[1,2,3,4,10,20,30]
b=[2,1,3,7,4,80,90]
c=list(map(max,a,b))
d=list(map(min,a,b))
print(c,d)'''
'''a,b=input().split(",")
print(a+b)
a,b=[x for x in input('data').split(",")]
print(a+b)
a,b=map(input().split(","))
print(a+b)#error'''

'''a,b=map(str(input().split(",")))
print(a+b)
a=int(input("a value"))
b=int(input("b value"))
print(a+b)'''


#""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""#
'''a,b=map(int,input("values").split(","))
print(a+b)
a=list(map(int,input("values").split(",")))
print(a)
a=tuple(map(int,input("values").split(",")))
print(a)

a=set(map(int,input("values").split(",")))
print(a)

a=tuple(map(int,input("values").split(",")))
print(a)

a=set(map(int,input("values").split(",")))
print(a)

a=list(map(str,input("values").split(",")))
print(a)
a=list(map(,input("values").split(",")))
print(a)
a=input("enter the key and value pairs")
b=dict(i.split(":")for i in a.split(","))
print(b)'''
'''


d = {}
key = input("Enter key: ")
value = input("Enter value: ")
d[key] = value
print(d)'''

#ascii
#chr
'''print(chr(97))
#ord()
print(ord("a"))

print(ord("z"))'''
u'''for i in range(65,91):
    print(chr(i),end=" ")
for i in range(97,122):
    print(chr(i),end=" ")'''


'''a="pooja"
for i in a:
    print(i,":",ord(i))'''
# Multiple User ATM System

users = {
    "madhu": {"pin": "1234", "balance": 10000},
    "ram": {"pin": "5678", "balance": 5000},
    "sita": {"pin": "9012", "balance": 8000}
}

username = input("Enter Username: ")
pin = input("Enter PIN: ")

if username in users and users[username]["pin"] == pin:
    print("\nLogin Successful!")

    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current Balance:", users[username]["balance"])

        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            users[username]["balance"] += amount
            print("Deposit Successful!")
            print("Updated Balance:", users[username]["balance"])

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= users[username]["balance"]:
                users[username]["balance"] -= amount
                print("Withdrawal Successful!")
                print("Remaining Balance:", users[username]["balance"])
            else:
                print("Insufficient Balance!")

        elif choice == "4":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid Choice!")
else:
    print("Invalid Username or PIN!")


























