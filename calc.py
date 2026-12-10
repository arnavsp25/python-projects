def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
while True:
    a=int(input("enter first number: "))
    t=True
    while t is True:
        b=int(input("enter second number: "))
        print("*****choose the operation*****")
        print("+\n-\n*\n/")
        o=input("operation: ")
        if o=="+":
            print(add(a,b))
            a=add(a,b)
        elif o=="-":
            print(sub(a,b))
            a=sub(a,b)
        elif o=="*":
            print(mul(a,b))
            a=mul(a,b)
        else:
            print(div(a,b))
            a=div(a,b)
        r=input("press y to continue nd n to start new calculation: ")
        if r=="n":
            t=False
            a=0
            break