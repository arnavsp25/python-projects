import os
print("****welcome to the auction****")
biders={}
t=True
while t is True:
    name=input("enter ur name: ")
    bid=int(input("enter ur bid: $"))
    biders[name]=bid
    yn=input("are more biders left? yes/no: ")
    if yn=="yes":
        os.system("cls")
    else:
        t=False
        highest=max(biders.values())
        winner=max(biders,key=biders.get)
        print("The WINNER IS",winner,"with the bid $",highest)