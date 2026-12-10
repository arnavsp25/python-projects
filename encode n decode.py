alpha=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
def encrypt():
    msg=input("enter message: ")
    shift=int(input("index shift: "))
    arc=""
    for i in msg:
        x=alpha.index(i)
        r=(x+shift)%len(alpha)
        arc +=alpha[r]
    print(arc)
def decrypt():
    msg=input("enter the message: ")
    shift=int(input("index shift: "))
    ar=""
    for i in msg:
        x=alpha.index(i)
        r=x-shift
        ar +=alpha[r]
    print(ar)
t=True
while t is True:
    q=input("******type [encode] or [decode] to process the message******\n")
    if q=="encode":
        encrypt()
    elif q=="end":
        t=False
        break
    else:
        decrypt()


