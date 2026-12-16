from data import data
import os
score=0
for i in range(len(data)-1):
    print("Score = ",score)
    print("choose A:",data[i]["name"],"is",data[i]["description"],"of",data[i]["country"])
    print("V/S")
    print("choose B:",data[i+1]["name"],"is",data[i+1]["description"],"of",data[i+1]["country"])
    choice=input("which u think is higher: ")
    if choice=="A":
        if data[i]["followers"]<data[i+1]["followers"]:
            print("wrong")
        else:
            score+=1
    elif choice=="B":
        if data[i]["followers"]>data[i+1]["followers"]:
            print("wrong")
        else:
            score+=1
    os.system('cls')
print("FINAL SCORE :",score)