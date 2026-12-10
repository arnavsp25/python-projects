import random
print("welcome to the game")
print("choose 0 for rock, 1 for paper, 2 for scissors nd 3 to end game")
user=int(input("enter ur choice: "))
if(user>=3):{
    exit()}
print("your choice:")
symbols=["""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""","""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""","""
    _______
---'   ____)____
          ______) 
       __________)
      (____)
---.__(___)
"""]
print(symbols[user])
print("computers choice:")
comp=random.randint( 0, 2)
print(symbols[comp])
if(user == comp):
    print("null") 
elif(comp==0):
    if(user==1):
        print("you winnnn !!")
    else:
        print("computer winnn !!")
elif(comp==1):
    if(user==0):
        print("computer winnn !!")
    else:
        print("you winnn !!")
else:
    if(user==0):
        print("you winnn !!")
    else:
        print("computer winnn !!")      
