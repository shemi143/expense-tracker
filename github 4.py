def add_expense():
   a=input("enter expense category:")
   b=int(input("enter expense amount:"))
   c=(input("enter expense date:"))

   f = open("user.txt", "a")
   f.write(f"{a} {b} {c}")
   f.write("\n")
   f.close()
def view_expense():
    f=open("user.txt","r")
    for i in f:
        print(i)
    f.close()
def total_expense():
    f=open("user.txt","r")
    total=0
    for i in f:
        y = i.split()
        print(y[1])
        total=total+int(y[1])
    print("total expense:",total)
    f.close()

while True:
    print(" 1 = add_expense \n","2 = view_expense \n","3 = total_expense \n","4 = exit\n")
    choice=int(input("Enter your choice:"))
    if choice==1:
        print("you choose add a new expense")
        add_expense()
    elif choice==2:
        print("you choose view expense")
        view_expense()
    elif choice==3:
        print("you choose total expense")
        total_expense()
    else:
        print("thank you for using expense tracker")
        break

