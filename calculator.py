def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    if b==0:
     return " Division not possible"
    else:
        return a/b
while True:
    print("DO YOUR CALCULATIONS HERE")
    print("\n1.ADDITION")
    print("\n2.SUBTRACTION")
    print("\n3.MULTIPLICATION")
    print("\n4.DIVISION")
    print("\n5.EXIT")
    choice=int(input("Enter your choice to calculate:"))
    if choice==5:
        print("Sorry Calculator is closed!")
        break
    elif choice in[1,2,3,4]:
        a=float(input("Enter first number"))
        b=float(input("Enter second number"))
        if choice==1:
             print("ADDITION:",add(a,b))
        elif choice==2:
             print("SUBRACTION:",sub(a,b))
        elif choice==3:
             print("MULTIPLICATION:",mul(a,b))
        elif choice==4:
             print("DIVISION:",div(a,b))
        
    else:
        print("Invalid Choice!")